#!/usr/bin/env python3
"""Inventory repository artifacts and render/capture actual recorded VCDs.

No simulator runs or existing evidence files are overwritten. PNG capture requires
Windows, an interactive GTKWave desktop and Pillow >=11.2.1.
"""
import argparse
import ctypes as ct
from ctypes import wintypes as wt
import gzip
import hashlib
from html import escape
import json
from pathlib import Path
import subprocess
import time
import zipfile
from xml.etree import ElementTree as ET

from run_wave import tool
from vcd import VCD
from wave_views import render, view

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'docs/assets/engineering'
DATA = ROOT / 'docs/evidence/documentation'
SPEC = ROOT / 'docs/evidence/spec'
TEXT_SUFFIXES = {
    '.asm', '.css', '.gtkw', '.hex', '.html', '.js', '.json', '.log', '.md',
    '.mjs', '.ps1', '.py', '.sh', '.svg', '.tcl', '.trace', '.tsv', '.txt',
    '.v', '.ys',
}

CPU = 'clk rst_n dut.imem_addr dut.u_cpu.instr_reg dut.u_cpu.u_ctrl.state'
VIEWS = {
    'ldi': ('tb_dsd8_top_ldi_add', view('tb_dsd8_top', 'LDI R1,5: fetch, execute, commit', 25, 65,
        CPU+' dut.u_cpu.wb_sel dut.cpu_retire_rf_we dut.cpu_retire_rf_addr dut.cpu_retire_rf_data dut.cpu_retire')),
    'add': ('tb_dsd8_top_ldi_add', view('tb_dsd8_top', 'ADD R3,R1,R2: 05 + 03 = 08', 85, 125,
        CPU+' dut.u_cpu.rf_rd1 dut.u_cpu.rf_rd2 dut.u_cpu.alu_result dut.cpu_retire_rf_we dut.cpu_retire_rf_data dut.cpu_retire_flags dut.cpu_retire')),
    'branch': ('tb_dsd8_top_compare_loop', view('tb_dsd8_top', 'CMP and BNE: final taken branch and loop exit', 245, 515,
        CPU+' dut.u_cpu.flags_out dut.u_cpu.pc_load_w dut.cpu_retire dut.cpu_retire_pc dut.cpu_retire_ir dut.cpu_retire_flags')),
    'ram': ('tb_dsd8_top_walkthrough', view('tb_dsd8_top', 'RAM store and load: address 2A, byte 05', 175, 245,
        CPU+' dut.u_cpu.rf_rd1 dut.u_cpu.rf_rd2 dut.u_cpu.dmem_rdata dut.cpu_retire_mem_we dut.cpu_retire_mem_addr dut.cpu_retire_mem_data dut.cpu_retire_rf_we dut.cpu_retire_rf_data')),
    'handshake': ('tb_dsd8_top_walkthrough', view('tb_dsd8_top', 'SLOW_ECHO: pre-ack waits, accepted input, later writeback', 280, 480,
        CPU+' dut.io_port dut.io_wr dut.io_rd dut.io_ready dut.io_rdata dut.u_cpu.io_sample dut.cpu_retire_rf_data dut.cpu_retire leds')),
    'uart': ('tb_uart_echo', view('tb_uart_echo', 'Serial H: RX valid, accepting read-to-clear, TX busy', 400, 2300,
        'clk rst_n rx tx dut.io_rd dut.io_wr dut.io_port dut.io_rdata dut.io_ready dut.u_io.rx_valid dut.u_io.tx_busy dut.u_cpu.io_sample dut.u_cpu.retire')),
    # Timer window is located from the real control write, not a guessed timestamp.
    'timer': ('tb_standard_io', view('tb_standard_io', 'Standard timer: clear+enable, count, then disable', 0, 1,
        'clk rst_n port data rd wr ready rdata dut.timer_enable dut.timer_count')),
    'pwm': ('tb_pwm_demo', view('tb_pwm_demo', 'Complementary PWM: independent channels and real dead-time', 125, 385,
        'clk rst_n dut.period_a dut.duty_a dut.u_pwm_a.phase_count pwm_a_high pwm_a_low dut.period_b dut.duty_b dut.deadtime_b dut.u_pwm_b.deadtime_count pwm_b_high pwm_b_low')),
}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def canonical_bytes(path):
    raw = path.read_bytes()
    if path.suffix.lower() in TEXT_SUFFIXES:
        return raw.replace(b'\r\n', b'\n')
    return raw


def digest_file(path):
    return digest(canonical_bytes(path))


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8', newline='\n')


def inventory():
    tracked = set(subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT).decode().split('\0'))
    allowed = {'.md', '.html', '.pdf', '.png', '.svg', '.jpg', '.jpeg', '.log', '.txt', '.json', '.vcd', '.gz', '.zip', '.pptx', '.py', '.mjs', '.sh', '.ps1', '.tcl', '.gtkw', '.ys', '.v', '.asm', '.hex', '.trace', '.tsv', '.css'}
    rows = []; folders = {}
    for p in sorted(ROOT.rglob('*')):
        rel = p.relative_to(ROOT)
        if any(x in {'.git', '__pycache__', 'node_modules', 'doc-venv'} for x in rel.parts): continue
        if rel.parts[:2] == ('tools', 'iverilog') or rel.parts[:2] == ('tools', 'lib'): continue
        if not p.is_file(): continue
        folders[rel.parts[0]] = folders.get(rel.parts[0], 0)+1
        if p.suffix.lower() not in allowed or p == DATA/'asset-inventory.json' or p == ROOT/'docs/ASSET_INVENTORY.md': continue
        raw = p.read_bytes(); normalized = canonical_bytes(p)
        item = dict(path=rel.as_posix(), bytes=len(normalized), sha256=digest(normalized),
            publication='tracked' if rel.as_posix() in tracked else 'local or newly generated')
        try:
            if p.name.endswith('.vcd.gz') or p.suffix == '.vcd':
                v = VCD(p, header_only=True)
                item.update(signal_aliases=len(v.signals), timescale_ps=v.tick_ps)
            elif p.suffix == '.svg': item['viewBox'] = ET.fromstring(raw).get('viewBox')
            elif p.suffix == '.png':
                from PIL import Image
                with Image.open(p) as image: item['pixels'] = list(image.size)
            elif p.suffix == '.pptx':
                with zipfile.ZipFile(p) as z:
                    slides = [n for n in z.namelist() if n.startswith('ppt/slides/slide') and n.endswith('.xml')]
                    notes = [n for n in z.namelist() if n.startswith('ppt/notesSlides/notesSlide') and n.endswith('.xml')]
                    item.update(slides=len(slides), notes=len(notes))
                    ns = {'a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
                    texts = ['## '+n+'\n'+'\n'.join(t.text or '' for t in ET.fromstring(z.read(n)).findall('.//a:t', ns))
                             for n in sorted(slides, key=lambda n:int(n.split('slide')[-1].split('.')[0]))]
                    extract = '-'.join(rel.with_suffix('').parts)+'.md'
                    write(DATA/extract, '# Actual PowerPoint text extraction\n\nSource: `'+rel.as_posix()+'`\n\n'+'\n\n'.join(texts)+'\n')
            elif p.suffix == '.pdf':
                try:
                    import fitz
                    with fitz.open(p) as pdf:
                        item.update(pages=len(pdf), title=pdf.metadata.get('title', ''),
                                    first_page_excerpt=pdf[0].get_text()[:300])
                except ImportError: item['inspection'] = 'PDF page inspection requires optional PyMuPDF'
        except Exception as exc:
            item['inspection_error'] = str(exc)
        rows.append(item)
    record = dict(scope='Complete project tree except Git internals, caches and bundled third-party tool distribution. Local build/sim assets are listed but are not assumed published.', directories=folders, artifacts=rows)
    write(DATA/'asset-inventory.json', json.dumps(record, indent=2)+'\n')
    counts = {}
    for r in rows:
        ext = ''.join(Path(r['path']).suffixes[-2:]) if r['path'].endswith('.gz') else Path(r['path']).suffix
        counts[ext] = counts.get(ext, 0)+1
    md = ['# Repository asset inventory', '', 'Generated from the actual checkout by `python scripts/build_documentation_assets.py --inventory`. SHA-256, sizes, VCD signal counts, image dimensions, PDF page counts and PowerPoint slide/note counts are in the [JSON inventory](evidence/documentation/asset-inventory.json).', '', record['scope'], '', '## Artifact counts', '', '| Type | Files |', '| --- | ---: |']
    md += [f'| `{k}` | {v} |' for k,v in sorted(counts.items())]
    md += ['', '## Usability and provenance', '', 'Use `evidence/spec/` for current standard-I/O/echo timing, `evidence/synthesis/` for generic netlists, and `assets/waveforms/` for dated original captures. A log figure is a verbatim rendering, not a terminal screenshot. Architecture/register diagrams explain actual source; they are not measurement evidence. Paths under ignored `build/` and untracked `sim/waves/` are plain text, not links; regenerate build outputs with the commands in [DOCUMENTATION_BUILD.md](DOCUMENTATION_BUILD.md), and GTKWave working files with the documented `scripts/run_wave.py` command. Local build outputs may be absent in a clone. See the [gap assessment](DOCUMENTATION_PLAN.md) and [figure manifest](assets/engineering/manifest.json).', '', '## Complete artifact list', '', '| Artifact | Bytes | Publication state |', '| --- | ---: | --- |']
    def artifact_reference(row):
        path = row['path']
        is_local_work = path.startswith('build/') or path.startswith('sim/waves/')
        if row['publication'] != 'tracked' or is_local_work:
            return f'`{path}`'
        return f'[{path}](../{path.replace(" ", "%20")})'
    md += [f'| {artifact_reference(r)} | {r["bytes"]} | {r["publication"]} |' for r in rows]
    write(ROOT/'docs/ASSET_INVENTORY.md', '\n'.join(md)+'\n')
    print(f'Inventory: {len(rows)} artifacts; {counts}')


def diagram(title, subtitle, boxes, edges, footer, height=500):
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 {height}" role="img"><title>{escape(title)}</title>',
         '<defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8" fill="#286775"/></marker></defs>',
         '<rect width="1200" height="100%" fill="#f4f8fa"/><g font-family="sans-serif" fill="#173646">',
         f'<text x="30" y="36" font-size="25" font-weight="bold">{escape(title)}</text><text x="30" y="65" font-size="16">{escape(subtitle)}</text>']
    for x,y,w,h,lines in boxes:
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="white" stroke="#286775" stroke-width="2"/>')
        for i,line in enumerate(lines): s.append(f'<text x="{x+15}" y="{y+27+i*24}" font-size="{18 if i==0 else 16}">{escape(line)}</text>')
    for d in edges: s.append(f'<path d="{d}" stroke="#286775" fill="none" stroke-width="2" marker-end="url(#arrow)"/>')
    s.append(f'<text x="30" y="{height-20}" font-size="15">{escape(footer)}</text></g></svg>\n')
    return '\n'.join(s)


def architecture_comparison():
    s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 985" role="img" aria-labelledby="title description">',
         '<title id="title">Baseline and extended DSD-8 architecture</title>',
         '<desc id="description">Comparison of the original DSD-8 processor and standard I/O with the extended wrapper adding the event timer controller and two-channel complementary PWM. The CPU and ISA are unchanged.</desc>',
         '<defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0L8 4L0 8" fill="#286775"/></marker></defs>',
         '<rect width="1200" height="100%" fill="#f4f8fa"/><g font-family="sans-serif" fill="#173646">',
         '<text x="30" y="36" font-size="25" font-weight="bold">Baseline vs implemented DSD-8 architecture</text>',
         '<text x="30" y="65" font-size="16">The original processor and standard I/O remain; optional blocks attach through decoded I/O ports.</text>',
         '<rect x="20" y="90" width="1160" height="365" rx="12" fill="#eaf4f1" stroke="#91b8ae"/>',
         '<text x="40" y="125" font-size="21" font-weight="bold">BASELINE | dsd8_top</text>',
         '<rect x="20" y="470" width="1160" height="490" rx="12" fill="#edf2f8" stroke="#9eafc5"/>',
         '<text x="40" y="505" font-size="21" font-weight="bold">EXTENDED | dsd8_interrupt_top</text>']

    def box(x, y, w, h, title, *lines):
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="white" stroke="#286775" stroke-width="2"/>')
        s.append(f'<text x="{x+14}" y="{y+27}" font-size="17" font-weight="bold">{escape(title)}</text>')
        for i, line in enumerate(lines):
            s.append(f'<text x="{x+14}" y="{y+50+i*21}" font-size="15">{escape(line)}</text>')

    def arrow(path):
        s.append(f'<path d="{path}" stroke="#286775" fill="none" stroke-width="2" marker-end="url(#arrow)"/>')

    box(60, 180, 200, 90, 'Instruction ROM', '512 x 16 words')
    box(355, 165, 410, 115, 'Original dsd8_cpu', 'PC / IR / FSM / decoder / 8 x 8 register file',
        'ALU / flags / 256 x 8 data RAM')
    box(320, 315, 460, 110, 'Existing standard io_bus', '00/01 inputs; 02 LEDs; 10/11 display',
        '20-22 UART registers; 30/31 byte timer/counter', '40 delayed echo')
    box(850, 315, 300, 110, 'Board I/O', 'switches / buttons', 'LEDs / seven-segment display',
        'No PWM pins on this top')
    arrow('M260 225H355')
    arrow('M560 280V315')
    arrow('M780 370H850')
    s.append('<text x="40" y="445" font-size="14">The original top has no physical UART pins; serial I/O is exposed by the separate dsd8_uart_top wrapper.</text>')

    box(60, 555, 200, 90, 'Instruction ROM', 'Same 512 x 16')
    box(355, 540, 410, 115, 'Unchanged dsd8_cpu', 'Same processor core and instruction set',
        'No PWM-specific CPU logic or instructions')
    box(320, 690, 460, 70, 'I/O request + address decode', 'Base 00-40 and optional 50-6A ranges')
    box(45, 815, 280, 105, 'Baseline io_bus', 'Original inputs / LEDs / display',
        'UART registers and byte timer/counter')
    box(355, 815, 310, 105, 'Event/timer controller', '50-5F: two 16-bit timers',
        'Sticky flags, mask, W1C, priority', 'Software polling; no CPU IRQ/ISR')
    box(700, 815, 290, 105, 'Two-channel PWM', '60-6A: independent A and B',
        'Period / duty / per-channel dead-time', 'Complementary high/low outputs')
    box(1015, 815, 145, 105, 'PWM pins', 'A high / low', 'B high / low')
    arrow('M260 600H355')
    arrow('M560 655V690')
    arrow('M420 760V785H185V815')
    arrow('M550 760V815')
    arrow('M690 760V785H845V815')
    arrow('M990 867H1015')
    s.append('<text x="40" y="948" font-size="14">Extension ports are additive: the baseline map is preserved; event timers are polled and do not vector the CPU.</text>')
    s.append('</g></svg>\n')
    write(OUT/'architecture-comparison.svg', '\n'.join(s))


def diagrams():
    architecture_comparison()
    write(OUT/'system.svg', diagram('DSD-8 complete system and wrapper boundaries', 'Source-derived architecture: separate instruction, data and I/O address spaces', [
        (30,100,245,90,['Instruction ROM','512 x 16 words','9-bit address']),
        (335,100,410,115,['dsd8_cpu (unchanged ISA)','PC / IR / decode / FSM / RF','ALU / ZNCV / 256-byte RAM']),
        (335,280,410,65,['8-bit I/O address and data','io_rd / io_wr / io_ready']),
        (30,400,350,120,['Standard io_bus: baseline top','00/01 inputs; 02 LEDs; 10/11 hex','20-22 UART; 30/31 timer; 40 echo','Serial RX/TX via dsd8_uart_top']),
        (425,400,350,120,['Optional event controller','50-5F: two 16-bit timers','Sticky events, mask, W1C, priority','Software polling; no CPU IRQ']),
        (820,400,350,120,['Optional PWM controller','60-6A: period / duty / dead-time','Two independent channel instances','A high/low and B high/low'])],
        ['M275 145H335','M540 215V280','M540 345V370H205V400','M540 370H600V400','M600 370H995V400'],
        'dsd8_interrupt_top selects standard I/O + event + PWM; serial and extended shells are distinct existing wrappers.', 575))
    write(OUT/'pwm-model.svg', diagram(
        'Conventional PWM: count, compare, blank, drive',
        'Conceptual digital model only; this diagram is not a measured waveform or power-stage design.',
        [
            (25,112,185,112,['Clock + enable','Synchronous clock','Active-low reset']),
            (240,112,220,112,['Phase counter','0 … P−1; wrap at P','One increment per clock']),
            (490,112,220,112,['Duty comparator','phase < D','Single-ended request']),
            (740,112,205,112,['Dead-time interlock','Both outputs off','For T clock counts']),
            (975,112,200,112,['Complementary pins','PWM_H / PWM_L','Digital levels']),
            (35,295,340,100,['Programmed values','Period P · duty D','Dead-time T']),
            (430,295,340,100,['Ideal single-ended model','fPWM = fclk / P','Duty ratio = D / P']),
            (825,295,340,100,['Scope','Synchronous logic only','No analog load or power stage'])
        ],
        ['M210 168H240','M460 168H490','M710 168H740','M945 168H975',
         'M205 295V250H350V224','M600 295V250H600V224','M995 295V250H842V224'],
        'Compare this explanatory model with the implemented RTL and measured outputs in Chapter 8.', 455))
    for key,title,subtitle,rows,refs in [
        ('io-map','Standard I/O contract','Hexadecimal port addresses; access direction is part of the contract',[
            ['00 R switches / 01 R buttons','02 W LED latch','10 W hex byte / 11 W digit enables'],
            ['20 W UART TX','21 R UART RX (read-to-clear)','22 R status: bit0 busy, bit1 valid'],
            ['30 R enabled byte timer','31 W: bit0 enable, bit1 clear','40 R/W echo: 0-7 wait edges']], 'rtl/io_bus.v; docs/STANDARD_IO.md'),
        ('pwm-map','PWM register map','All listed registers R/W; 16-bit fields use separate low/high byte accesses',[
            ['60 enables: bit0 A / bit1 B','61/62 A period low/high','63/64 A duty low/high'],
            ['65 A dead-time (8 bits)','66/67 B period low/high','68/69 B duty low/high'],
            ['6A B dead-time (8 bits)','Configure while disabled','No atomic multi-byte commit']], 'rtl/pwm_controller.v; doc/interrupt_addon.md'),
        ('uart-map','UART software and serial path','Synthesizable 8N1; LSB first; configurable clocks per bit',[
            ['20 W TX data','Idle: start one 10-bit frame','Busy write: acknowledge, ignore'],
            ['21 R RX mailbox','Read on accepting edge clears valid','Empty read returns 00'],
            ['22 R status','bit0 TX busy / bit1 RX valid','RX -> 2 FF sync -> sampler -> mailbox']], 'rtl/uart.v; rtl/io_bus.v; serial shell rtl/dsd8_uart_top.v')]:
        boxes = [(30+i*390,100,360,120,row) for i,row in enumerate(rows)]
        write(OUT/(key+'.svg'), diagram(title,subtitle,boxes,[],refs,275))
    milestones = [('20 Oct','86b8c02','Starter interfaces and tools'),('27 Oct','a684414','CPU and event add-on'),('03 Nov','66f8789','Runner / ALU correction'),('19 Nov','c14e089','Unique-case accounting'),('01 Dec','6328113','Accepted-input fix'),('03 Dec','5978aad','ROM/netlist correction'),('04 Dec','f17de7a','Standard I/O completion')]
    boxes = [(35,95+i*55,1130,46,[f'{d} 2026   |   {sha}   |   {text}']) for i,(d,sha,text) in enumerate(milestones)]
    write(OUT/'timeline.svg', diagram('Recorded delivery timeline', 'Milestone chart from TEAM.md and Git; these points do not establish task durations or individual ownership.',boxes,[], 'No retrospective Gantt work intervals are invented. See TEAM.md for sign-off prompts.', 540))
    log = SPEC/'tb_uart_echo.log'; lines = log.read_text().splitlines()
    boxes = [(30,95,1140,280,lines)]
    write(OUT/'integration-log.svg', diagram('Integration evidence: actual serial echo log', 'Verbatim archived console content; this is a log rendering, not a terminal screenshot.',boxes,[], 'Source: docs/evidence/spec/tb_uart_echo.log | SHA-256: '+digest_file(log),420))


def capture_window(raw, v, spec, key):
    from PIL import ImageGrab
    work = ROOT/'build/documentation-viewer'; work.mkdir(parents=True, exist_ok=True)
    source = work/(key+'.vcd'); source.write_bytes(raw)
    paths = [spec['capture']+'.'+s+v.signals[spec['capture']+'.'+s][2] for s in spec['signals']]
    layout = work/(key+'.gtkw'); layout.write_text('\n'.join(['[size] 1440 800','[sst_width] 230','[sst_expanded] 0','@22',*paths])+'\n')
    start,end = [round(spec[k]*1000/v.tick_ps) for k in ('start_ns','end_ns')]
    tcl = work/(key+'.tcl'); tcl.write_text(f'gtkwave::setZoomRangeTimes {start} {end}\n')
    process = subprocess.Popen([tool(ROOT,'gtkwave'), str(source), str(layout), '-S', str(tcl)], cwd=work, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    user = ct.windll.user32; found = []
    @ct.WINFUNCTYPE(wt.BOOL,wt.HWND,wt.LPARAM)
    def callback(hwnd, unused):
        pid=wt.DWORD(); user.GetWindowThreadProcessId(hwnd,ct.byref(pid))
        title=ct.create_unicode_buffer(512); user.GetWindowTextW(hwnd,title,len(title))
        if pid.value==process.pid and user.IsWindowVisible(hwnd) and key+'.vcd' in title.value: found.append(hwnd)
        return True
    try:
        for _ in range(70):
            if process.poll() is not None: raise RuntimeError('GTKWave exited before capture')
            user.EnumWindows(callback,0)
            if found: break
            time.sleep(.12)
        if not found: raise RuntimeError('No interactive GTKWave window available')
        hwnd=found[0]; user.ShowWindow(hwnd,9); user.SetWindowPos(hwnd,0,8,8,1450,800,0x0040)
        time.sleep(1.2); image=ImageGrab.grab(window=hwnd)
        if image.convert('L').getextrema()[1]-image.convert('L').getextrema()[0]<100: raise RuntimeError('Blank capture')
        png=OUT/(key+'-gtkw.png'); image.save(png)
        # Preserve the full authentic capture; a documented crop removes empty
        # workspace below the last signal for readable print reproduction.
        crop=(0,0,image.width,min(image.height,135+20*len(paths)))
        detail=OUT/(key+'-detail.png'); image.crop(crop).save(detail)
        return dict(file=png.relative_to(ROOT).as_posix(), sha256=digest(png.read_bytes()), pixels=list(image.size), signals=paths,
                    detail_file=detail.relative_to(ROOT).as_posix(), detail_sha256=digest(detail.read_bytes()), crop_box=list(crop))
    finally:
        process.terminate(); process.wait(timeout=5)


def figures(capture=False):
    OUT.mkdir(parents=True, exist_ok=True); diagrams(); records={}
    for key,(name,original) in VIEWS.items():
        source=SPEC/(name+'.vcd.gz'); raw=gzip.decompress(source.read_bytes()); v=VCD(source); spec=dict(original)
        if key=='timer':
            edges=[t for t in v.rises('tb_standard_io.clk') if v.number('tb_standard_io.wr',t,True) and v.number('tb_standard_io.port',t,True)==0x31 and v.number('tb_standard_io.data',t,True)==3]
            spec.update(start_ns=v.ns(edges[0])-20, end_ns=v.ns(edges[0])+135)
        spec['display_source']=source.name.removesuffix('.gz')
        write(OUT/(key+'.svg'), render(v,spec))
        record=dict(source=source.relative_to(ROOT).as_posix(), archive_sha256=digest(source.read_bytes()), vcd_sha256=digest(raw), view=spec, svg_sha256=digest_file(OUT/(key+'.svg')))
        if capture: record['screenshot']=capture_window(raw,v,spec,key)
        else:
            old=OUT/'manifest.json'
            if old.exists():
                prev=json.loads(old.read_text()).get('waveforms',{}).get(key,{})
                same_vcd=prev.get('vcd_sha256')==record['vcd_sha256']
                same_figure=prev.get('svg_sha256')==record['svg_sha256'] and prev.get('view')==spec
                if (same_vcd or same_figure) and 'screenshot' in prev:
                    record['screenshot']=prev['screenshot']
        records[key]=record
        print(('Captured GTKWave + rendered ' if capture else 'Rendered ')+key)
    extra={p.name:digest_file(p) for p in OUT.glob('*.svg') if p.stem not in records}
    sources={p.relative_to(ROOT).as_posix():digest_file(p) for p in [ROOT/'rtl/dsd8_cpu.v',ROOT/'rtl/instr_memory.v',ROOT/'rtl/dsd8_top.v',ROOT/'rtl/dsd8_interrupt_top.v',ROOT/'rtl/dsd8_uart_top.v',ROOT/'rtl/io_bus.v',ROOT/'rtl/interrupt_controller.v',ROOT/'rtl/uart.v',ROOT/'rtl/pwm_controller.v',ROOT/'doc/interrupt_addon.md',SPEC/'tb_uart_echo.log',ROOT/'docs/TEAM.md']}
    write(OUT/'manifest.json',json.dumps(dict(waveforms=records, explanatory_diagrams=extra, diagram_sources=sources, generator='scripts/build_documentation_assets.py'),indent=2)+'\n')


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--inventory',action='store_true'); ap.add_argument('--figures',action='store_true'); ap.add_argument('--capture',action='store_true')
    args=ap.parse_args()
    if not any(vars(args).values()): ap.error('choose --inventory, --figures and/or --capture')
    if args.figures or args.capture: figures(args.capture)
    if args.inventory: inventory()
