#!/usr/bin/env python3
"""Build source-checked measurement charts and controller diagrams."""
import argparse
from html import escape
import json
from pathlib import Path
import hashlib

from build_evidence import ROOT, DATA, PROFILES, program, profile, pwm_duty_sweep_counts, pwm_period_counts, require
from vcd import VCD


MANIFEST = ROOT/'docs/evidence/visual-evidence.json'
MEASUREMENTS = DATA/'final-session/measurements.json'
SYNTHESIS = ROOT/'docs/evidence/synthesis/summary.json'
TEXT_SUFFIXES = {'.asm','.hex','.json','.md','.py','.v','.ys'}


def sha(path):
    raw = path.read_bytes()
    if path.suffix.lower() in TEXT_SUFFIXES:
        raw = raw.replace(b'\r\n',b'\n')
    return hashlib.sha256(raw).hexdigest()


def text(path):
    return path.read_text(encoding='utf-8')


def relative(path):
    return Path(path).relative_to(ROOT).as_posix()


def source_hashes(paths):
    return {relative(path):sha(path) for path in sorted({ROOT/p for p in paths},key=str)}


def svg_start(title, description, width, height):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'role="img" aria-label="{escape(title)}">'
        f'<title>{escape(title)}</title><desc>{escape(description)}</desc>'
        '<defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10" '
        'fill="#315b68"/></marker></defs>'
        '<style>text{font-family:Arial,sans-serif;fill:#173746}.title{font-size:25px;font-weight:700}'
        '.label{font-size:17px}.small{font-size:14px}.tiny{font-size:12px}'
        '.grid{stroke:#d7e1e4;stroke-width:1}.axis{stroke:#315b68;stroke-width:2}'
        '.edge{stroke:#315b68;stroke-width:2;fill:none;marker-end:url(#arrow)}'
        '.state{fill:#e2f0ec;stroke:#397969;stroke-width:2}.alt{fill:#fff0d3;stroke:#9b6b18;stroke-width:2}'
        '.note{fill:#f4f8fa;stroke:#9bb2bb;stroke-width:1.5}</style>'
        f'<rect width="{width}" height="{height}" rx="14" fill="#f7fafb"/>'
        f'<text class="title" x="30" y="38">{escape(title)}</text>'
    )


def chart_duty(cases):
    width,height=1080,470
    left,top,plot_w,plot_h=115,85,900,260
    base=top+plot_h
    maximum=255
    out=[svg_start('Measured PWM duty sweep','Five settled period-255 RTL VCD measurements; bars show high clocks and labels show measured high fraction.',width,height)]
    for tick in (0,64,128,191,255):
        y=base-tick/maximum*plot_h
        out.append(f'<line class="grid" x1="{left}" y1="{y:.1f}" x2="{left+plot_w}" y2="{y:.1f}"/>')
        out.append(f'<text class="small" x="{left-12}" y="{y+5:.1f}" text-anchor="end">{tick}</text>')
    out.append(f'<line class="axis" x1="{left}" y1="{top}" x2="{left}" y2="{base}"/>')
    out.append(f'<line class="axis" x1="{left}" y1="{base}" x2="{left+plot_w}" y2="{base}"/>')
    out.append(f'<text class="label" transform="translate(30 {top+plot_h/2}) rotate(-90)" text-anchor="middle">Measured high time (clock cycles / period)</text>')
    out.append(f'<text class="label" x="{left+plot_w/2}" y="405" text-anchor="middle">Requested duty D (clock cycles), P = 255</text>')
    step=plot_w/len(cases)
    for i,row in enumerate(cases):
        x=left+step*(i+.5); height_px=row['high']/maximum*plot_h
        y=base-height_px
        out.append(f'<rect x="{x-48:.1f}" y="{y:.1f}" width="96" height="{height_px:.1f}" rx="4" fill="#2b8a78"/>')
        out.append(f'<text class="small" x="{x:.1f}" y="{max(top+17,y-8):.1f}" text-anchor="middle">{row["high"]} clocks · {100*row["high"]/255:.2f}%</text>')
        out.append(f'<text class="label" x="{x:.1f}" y="{base+24}" text-anchor="middle">D={row["duty"]}</text>')
    out.append('<rect x="375" y="430" width="17" height="17" rx="3" fill="#2b8a78"/>')
    out.append('<text class="small" x="400" y="444">VCD-measured high output; constant-low/high edge cases follow the RTL reset/enable contract.</text>')
    out.append('<text class="tiny" x="30" y="463">Source: tb_pwm_duty_sweep.vcd.gz; 255-clock settled windows; T=0. Values are digital simulation, not physical measurements.</text></svg>')
    return ''.join(out)


def chart_integrated(measured):
    width,height=1080,470
    left,top,plot_w,plot_h=125,90,850,265
    base=top+plot_h; maximum=24
    out=[svg_start('Integrated PWM period intervals','Measured high, low and both-off cycle counts for both independently programmed channels in the integrated RTL VCD.',width,height)]
    for tick in (0,4,8,12,16,20,24):
        y=base-tick/maximum*plot_h
        out.append(f'<line class="grid" x1="{left}" y1="{y:.1f}" x2="{left+plot_w}" y2="{y:.1f}"/>')
        out.append(f'<text class="small" x="{left-12}" y="{y+5:.1f}" text-anchor="end">{tick}</text>')
    out.append(f'<line class="axis" x1="{left}" y1="{top}" x2="{left}" y2="{base}"/>')
    out.append(f'<line class="axis" x1="{left}" y1="{base}" x2="{left+plot_w}" y2="{base}"/>')
    out.append(f'<text class="label" transform="translate(32 {top+plot_h/2}) rotate(-90)" text-anchor="middle">Measured interval (clock cycles / PWM period)</text>')
    out.append(f'<text class="label" x="{left+plot_w/2}" y="400" text-anchor="middle">Independent output channel (integrated CPU-to-PWM capture)</text>')
    colors={'high':'#2b8a78','low':'#49799a','both_off':'#e0a33b'}
    names={'high':'High output','low':'Low output','both_off':'Both outputs off'}
    group_step=plot_w/2
    bar_w=72
    for i,channel in enumerate(('A','B')):
        row=measured[channel.lower()]; center=left+group_step*(i+.5)
        for j,key in enumerate(('high','low','both_off')):
            x=center+(j-1)*(bar_w+10); h=row[key]/maximum*plot_h; y=base-h
            out.append(f'<rect x="{x-bar_w/2:.1f}" y="{y:.1f}" width="{bar_w}" height="{h:.1f}" rx="4" fill="{colors[key]}"/>')
            out.append(f'<text class="small" x="{x:.1f}" y="{max(top+16,y-7):.1f}" text-anchor="middle">{row[key]}</text>')
        out.append(f'<text class="label" x="{center:.1f}" y="{base+24}" text-anchor="middle">Channel {channel} · P={row["period"]}</text>')
    for i,key in enumerate(('high','low','both_off')):
        x=285+i*235
        out.append(f'<rect x="{x}" y="430" width="16" height="16" rx="3" fill="{colors[key]}"/>')
        out.append(f'<text class="small" x="{x+23}" y="443">{names[key]}</text>')
    out.append('<text class="tiny" x="30" y="465">Source: tb_dsd8_interrupt_top.vcd.gz; 10 ns simulated clock. A=5/9/2 of 16; B=7/13/4 of 24. Digital RTL evidence only.</text></svg>')
    return ''.join(out)


def chart_synthesis(tops):
    width,height=1160,560
    out=[svg_start('Yosys generic synthesis resources','Seven source-verified Yosys generic targets; paired horizontal bars show generic cells and flip-flop bits, with zero inferred latches for every target.',width,height)]
    out.append('<text class="label" x="280" y="78">Generic mapped cells (count; scale 0–10,000)</text>')
    out.append('<text class="label" x="770" y="78">Flip-flop state bits (count; scale 0–2,500)</text>')
    names=list(tops)
    cell_x,cell_w,ff_x,ff_w=280,360,770,250
    max_cells,max_ff=10000,2500
    row_y=120; row_h=48
    for tick in (0,2500,5000,7500,10000):
        x=cell_x+tick/max_cells*cell_w
        out.append(f'<line class="grid" x1="{x:.1f}" y1="100" x2="{x:.1f}" y2="{row_y+row_h*len(names)-5}"/>')
        out.append(f'<text class="tiny" x="{x:.1f}" y="103" text-anchor="middle">{tick:,}</text>')
    for tick in (0,500,1000,1500,2000,2500):
        x=ff_x+tick/max_ff*ff_w
        out.append(f'<line class="grid" x1="{x:.1f}" y1="100" x2="{x:.1f}" y2="{row_y+row_h*len(names)-5}"/>')
        out.append(f'<text class="tiny" x="{x:.1f}" y="103" text-anchor="middle">{tick:,}</text>')
    for i,(name,row) in enumerate(tops.items()):
        y=row_y+i*row_h
        cells=row['counts']['total_cells']; ffs=row['counts']['flip_flop_bits']; latches=row['counts']['latch_cells']
        out.append(f'<text class="small" x="25" y="{y+20}">{escape(name)}</text>')
        out.append(f'<rect x="{cell_x}" y="{y}" width="{cells/max_cells*cell_w:.1f}" height="22" rx="3" fill="#49799a"/>')
        out.append(f'<text class="small" x="{cell_x+cells/max_cells*cell_w+7:.1f}" y="{y+17}">{cells:,}</text>')
        out.append(f'<rect x="{ff_x}" y="{y}" width="{ffs/max_ff*ff_w:.1f}" height="22" rx="3" fill="#2b8a78"/>')
        out.append(f'<text class="small" x="{ff_x+ffs/max_ff*ff_w+7:.1f}" y="{y+17}">{ffs:,}</text>')
        out.append(f'<text class="tiny" x="1040" y="{y+17}">latches {latches}</text>')
    out.append('<text class="small" x="30" y="475">Cell definitions are generic Yosys primitives; child instances are included in each top-level total.</text>')
    out.append('<text class="small" x="30" y="499">All seven targets have zero inferred latches. Counts do not represent FPGA LUT/BRAM usage, placement, timing or power.</text>')
    out.append('<text class="tiny" x="30" y="530">Source: docs/evidence/synthesis/summary.json and its seven per-target stat records; Yosys 0.71, synth -noabc.</text></svg>')
    return ''.join(out)


def chart_performance(rows):
    width,height=1080,470
    left,top,plot_w,plot_h=120,90,840,250
    base=top+plot_h; maximum=160
    out=[svg_start('Measured multiply and popcount performance','Actual VCD-derived retired instruction counts and active clock cycles; CPI and LED bytes are annotated for each workload.',width,height)]
    for tick in (0,40,80,120,160):
        y=base-tick/maximum*plot_h
        out.append(f'<line class="grid" x1="{left}" y1="{y:.1f}" x2="{left+plot_w}" y2="{y:.1f}"/>')
        out.append(f'<text class="small" x="{left-12}" y="{y+5:.1f}" text-anchor="end">{tick}</text>')
    out.append(f'<line class="axis" x1="{left}" y1="{top}" x2="{left}" y2="{base}"/>')
    out.append(f'<line class="axis" x1="{left}" y1="{base}" x2="{left+plot_w}" y2="{base}"/>')
    out.append(f'<text class="label" transform="translate(32 {top+plot_h/2}) rotate(-90)" text-anchor="middle">Measured instructions / active clock cycles (count)</text>')
    out.append(f'<text class="label" x="{left+plot_w/2}" y="390" text-anchor="middle">Workload (reset and drain excluded)</text>')
    colors={'retired':'#e0a33b','execution':'#49799a'}
    for i,name in enumerate(('multiply','popcount')):
        row=rows[name]; center=left+plot_w*(i+.5)/2
        for j,key in enumerate(('retired','execution')):
            value=row[key]; x=center+(j-.5)*95; h=value/maximum*plot_h; y=base-h
            out.append(f'<rect x="{x-34:.1f}" y="{y:.1f}" width="68" height="{h:.1f}" rx="4" fill="{colors[key]}"/>')
            out.append(f'<text class="small" x="{x:.1f}" y="{y-7:.1f}" text-anchor="middle">{value}</text>')
        out.append(f'<text class="label" x="{center:.1f}" y="{base+23}" text-anchor="middle">{escape(name)}</text>')
        out.append(f'<text class="small" x="{center:.1f}" y="425" text-anchor="middle">CPI {row["cpi"]:.2f} · LED 0x{row["leds"]:02X}</text>')
    out.append('<rect x="365" y="445" width="16" height="16" rx="3" fill="#e0a33b"/><text class="small" x="389" y="458">Retired instructions</text>')
    out.append('<rect x="590" y="445" width="16" height="16" rx="3" fill="#49799a"/><text class="small" x="614" y="458">Active clock cycles</text>')
    out.append('<text class="tiny" x="30" y="467">Source: multiply/popcount VCDs and checked-in program images; LED results are architectural RTL outputs, not board measurements.</text></svg>')
    return ''.join(out)


def fsm_document(title, description, body, height=270):
    out=[svg_start(title,description,1080,height)]
    out.append(body)
    out.append('</svg>')
    return ''.join(out)


def node(x,y,w,h,title,subtitle='',kind='state'):
    cls='alt' if kind=='alt' else 'state'
    second=f'<text class="tiny" x="{x+w/2}" y="{y+h-12}" text-anchor="middle">{escape(subtitle)}</text>' if subtitle else ''
    return (f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="11"/>'
            f'<text class="small" x="{x+w/2}" y="{y+25}" text-anchor="middle" font-weight="700">{escape(title)}</text>{second}')


def edge(path,label,x,y):
    return f'<path class="edge" d="{path}"/><text class="tiny" x="{x}" y="{y}" text-anchor="middle">{escape(label)}</text>'


def fsm_svgs():
    files={}
    files['moore-mealy.svg']=fsm_document(
        'Moore and Mealy output timing',
        'Conceptual comparison: a Moore output depends on registered state; a Mealy output depends on state and the current input. This is explanatory, not an RTL module.',
        '<text class="small" x="45" y="82" font-weight="700">Moore</text>'+node(130,100,190,58,'State register','clocked')+
        node(395,100,190,58,'Output decode','state only','alt')+
        edge('M320 129H395','current state',358,116)+
        '<text class="small" x="595" y="82" font-weight="700">Mealy</text>'+node(665,100,160,58,'State','clocked')+
        node(665,190,160,48,'Input','current value','alt')+
        node(900,125,155,60,'Output','state + input','alt')+
        edge('M825 130H900','state',862,118)+edge('M825 214H865V160H900','input',865,202)+
        '<text class="tiny" x="35" y="255">Classify each output from its actual combinational dependencies; synchronous reset and edge timing remain separate questions.</text>',270)
    files['cpu-controller.svg']=fsm_document(
        'DSD-8 CPU explicit controller states',
        'Source-derived five-state control-unit diagram. Synchronous active-low reset returns FETCH; IO_WAIT repeats until io_ready; HLT reaches HALTED.',
        node(28,108,135,58,'FETCH','latch instruction')+node(220,108,145,58,'EXECUTE','issue I/O or advance')+
        node(425,108,150,58,'IO_WAIT','hold request')+node(640,108,150,58,'WRITEBACK','retire once')+
        node(860,108,160,58,'HALTED','hold state')+
        edge('M163 137H220','always',190,124)+
        edge('M365 122H640','not I/O or ready',505,108)+
        edge('M365 154H425','I/O && !ready',394,178)+
        edge('M500 108V72H500V108','!ready',535,69)+
        edge('M575 137H640','ready',607,124)+
        edge('M715 108V72H95V108','not HLT',400,67)+
        edge('M790 137H860','HLT',825,124)+
        edge('M940 108V72H940V108','until reset',978,68)+
        '<text class="tiny" x="30" y="236">rst_n=0 at a rising edge -> FETCH. State encodings 0..4 are declared in rtl/control_unit.v.</text>',265)
    files['uart-rx.svg']=fsm_document(
        'UART receiver explicit four-state sequence',
        'Source-derived UART RX states: idle, start-center validation, eight data-bit samples, and stop-bit validation with a one-byte mailbox.',
        node(30,108,145,58,'IDLE','wait for low')+node(245,108,170,58,'START','half-bit check')+
        node(485,108,170,58,'DATA','sample 8 LSB-first bits')+
        node(725,108,170,58,'STOP','full-bit check')+
        node(940,108,120,58,'MAILBOX','valid byte','alt')+
        edge('M175 137H245','rx_sync=0',210,124)+
        edge('M330 108V72H100V108','false start',225,68)+
        edge('M415 137H485','start remains low',450,124)+
        edge('M655 137H725','bit 7 sampled',690,124)+
        edge('M895 137H940','valid stop',918,124)+
        edge('M1000 166V213H100V166','frame ends / invalid stop',550,209)+
        '<text class="tiny" x="30" y="253">Reset: rx_state=IDLE, synchronizer high, mailbox invalid. Invalid stop is discarded; unread data is retained on overrun.</text>',275)
    files['uart-tx.svg']=fsm_document(
        'UART transmitter timed shift sequence',
        'Source-derived serializer sequence from tx_bits, tx_count and tx_shift. These phases are not a separately encoded TX state register.',
        node(45,108,165,60,'IDLE','tx_bits = 0')+
        node(295,108,185,60,'LOAD FRAME','start + 8 data + stop')+
        node(575,108,205,60,'HOLD BIT','tx_shift[0] for CLKS_PER_BIT')+
        node(865,108,175,60,'SHIFT / COUNT','10 bit-times total','alt')+
        edge('M210 138H295','accepted tx_write',252,124)+
        edge('M480 138H575','tx_bits = 10',528,124)+
        edge('M780 138H865','tx_count reaches 0',823,124)+
        edge('M952 168V216H675V168','bits remain',810,211)+
        edge('M865 108V72H125V108','last bit; tx_bits = 0',480,68)+
        '<text class="tiny" x="30" y="255">Reset: tx=1, tx_bits=0. Busy writes do not replace the active frame; stop/idle remains high.</text>',275)
    files['pwm-phase.svg']=fsm_document(
        'PWM period phase and duty comparison',
        'Source-derived counter behavior: phase_count increments and wraps at period minus one; combinational comparison selects desired_high.',
        node(35,108,170,60,'CONFIGURE','enable, P, D')+
        node(285,108,205,60,'PHASE COUNTER','0 .. P-1')+
        node(570,108,200,60,'COMPARE','D != 0 and (D >= P or phase < D)','alt')+
        node(850,108,185,60,'REQUESTED SIDE','desired_high')+
        edge('M205 138H285','enabled, P>0, D>0',245,124)+
        edge('M490 138H570','phase_count',530,124)+
        edge('M770 138H850','compare result',810,124)+
        edge('M390 168V216H390V168','increment; wrap at P-1',466,211)+
        '<text class="tiny" x="30" y="255">Sequential counter logic, not an enum FSM. Reset/disable/period=0/duty=0 clear phase and hold both outputs low.</text>',275)
    files['pwm-deadtime.svg']=fsm_document(
        'PWM complementary dead-time interlock',
        'Source-derived output sequencing: side changes force both outputs off; pending side is held through dead-time before the registered pin is enabled.',
        node(35,108,190,60,'ACTIVE SIDE','compare remains stable')+
        node(305,108,190,60,'BOTH OFF','latch pending side')+
        node(580,108,200,60,'COUNT DOWN','deadtime_count')+
        node(865,108,175,60,'DRIVE SIDE','high XOR low','alt')+
        edge('M225 138H305','requested side changes',265,124)+
        edge('M495 138H580','T > 0',538,124)+
        edge('M780 138H865','count reaches 1',822,124)+
        edge('M680 168V216H400V168','desired != pending: reload',540,211)+
        edge('M400 108V72H130V108','deadtime = 0: direct',265,68)+
        '<text class="tiny" x="30" y="255">Reset and disable force both pins low. The counted gap is synchronous logic, not a gate-driver or analog safety guarantee.</text>',275)
    files['event-timers.svg']=fsm_document(
        'Polling event timers and sticky flags',
        'Source-derived timer data path with two independent up/down counters, threshold or zero detection, sticky source flags, W1C clearing and mask/priority selection.',
        node(30,108,185,60,'A / B COUNTERS','up or down')+
        node(285,108,185,60,'EVENT DETECT','threshold / zero')+
        node(555,108,185,60,'STICKY FLAGS','set by enabled source')+
        node(825,108,210,60,'MASK / PRIORITY','polled status only','alt')+
        edge('M215 138H285','count edge',250,124)+
        edge('M470 138H555','match',512,124)+
        edge('M740 138H825','read 58 / 5B',782,124)+
        edge('M650 168V216H640V168','W1C write 59 clears',650,211)+
        '<text class="tiny" x="30" y="255">These are counters and sticky registers, not a formal FSM. Reset clears counters, enables, masks and flags; CPU IRQ entry is absent.</text>',275)
    files['slow-echo.svg']=fsm_document(
        'SLOW_ECHO pre-acknowledgment handshake',
        'Source-derived port-40 wait control: a PRNG-selected delay precedes io_ready; acceptance updates the echo byte on writes and advances the PRNG.',
        node(25,108,180,60,'IDLE / REQUEST','port 40 selected')+
        node(275,108,190,60,'WAIT SETUP','latch delay, busy=1')+
        node(540,108,190,60,'COUNT DOWN','slow_delay_counter')+
        node(805,108,235,60,'ACCEPT','io_ready=1, update')+
        edge('M205 138H275','delay 1..7',240,124)+
        edge('M205 122H805','zero delay',500,103)+
        edge('M465 138H540','busy and count>0',502,124)+
        edge('M730 138H805','count=0',767,124)+
        edge('M920 168V216H110V168','transfer ends / next request',515,211)+
        '<text class="tiny" x="30" y="255">Reset: echo=0, busy=0, delay=0, PRNG=1. Other ports are not blocked; this handshake is sequential state, not an enum FSM.</text>',275)
    return files


def build():
    measurements=json.loads(text(MEASUREMENTS))
    sweep_vcd=ROOT/'docs/evidence/final-session/waves/tb_pwm_duty_sweep.vcd.gz'
    sweep=pwm_duty_sweep_counts(VCD(sweep_vcd))
    expected=measurements['pwm_sweep']
    require(sweep['period']==expected['period']==255 and sweep['deadtime']==expected['deadtime']==0,
            'duty-sweep metadata disagrees with the source VCD')
    for actual,record in zip(sweep['cases'],expected['cases']):
        require(tuple(actual[k] for k in ('duty','high','low','both_off'))==
                tuple(record[k] for k in ('duty','high','low','both_off')),
                f'duty {record["duty"]}: measured VCD and recorded evidence differ')

    integrated_path=ROOT/'docs/evidence/final-session/waves/tb_dsd8_interrupt_top.vcd.gz'
    integrated_vcd=VCD(integrated_path)
    integrated={channel:pwm_period_counts(integrated_vcd,'tb_dsd8_interrupt_top',channel,1500)
                for channel in ('a','b')}
    require(integrated=={'a':{'high':5,'low':9,'both_off':2,'period':16},
                         'b':{'high':7,'low':13,'both_off':4,'period':24}},
            'integrated PWM measurements differ from the checked VCD contract')

    synthesis=json.loads(text(SYNTHESIS))['tops']
    require(len(synthesis)==7 and all(row['counts']['latch_cells']==0 for row in synthesis.values()),
            'synthesis evidence must contain seven latch-free targets')
    performance={}
    vcd_paths={}
    for name in ('multiply','popcount'):
        capture=PROFILES[name]
        vcd_path=ROOT/f'docs/evidence/final-session/waves/{capture}.vcd.gz'
        vcd_paths[name]=vcd_path
        listing,_=program(name)
        observed,_,_=profile(VCD(vcd_path),name,listing)
        recorded=measurements['performance'][name]
        for key in ('execution','retired','stalls','cpi','leds'):
            require(observed[key]==recorded[key],f'{name}: {key} VCD result differs from measurements.json')
        performance[name]=observed

    base_sources=['scripts/build_visual_evidence.py','scripts/build_evidence.py']
    graphs={
        'pwm-duty-sweep.svg':{
            'svg':chart_duty(sweep['cases']),
            'sources':source_hashes(base_sources+[
                'rtl/pwm_controller.v','tb/tb_pwm_duty_sweep.v',relative(sweep_vcd),
                'docs/evidence/final-session/measurements.json']),
            'measurements':sweep,
        },
        'integrated-pwm-periods.svg':{
            'svg':chart_integrated(integrated),
            'sources':source_hashes(base_sources+[
                'rtl/pwm_controller.v','tb/tb_dsd8_interrupt_top.v',relative(integrated_path)]),
            'measurements':integrated,
        },
        'yosys-generic-resources.svg':{
            'svg':chart_synthesis(synthesis),
            'sources':source_hashes(['scripts/build_visual_evidence.py','scripts/run_synthesis.py',
                'docs/SYNTHESIS.md','docs/evidence/synthesis/summary.json']+
                [f'docs/evidence/synthesis/{name}-stat.json' for name in synthesis]),
            'measurements':{name:row['counts'] for name,row in synthesis.items()},
        },
        'processor-performance.svg':{
            'svg':chart_performance(performance),
            'sources':source_hashes(base_sources+[
                'rtl/dsd8_cpu.v','tb/tb_dsd8_top.v','sim/multiply.asm','sim/multiply.hex',
                'sim/popcount.asm','sim/popcount.hex','docs/evidence/final-session/measurements.json',
                relative(vcd_paths['multiply']),relative(vcd_paths['popcount'])]),
            'measurements':performance,
        },
    }

    fsm_sources={
        'moore-mealy.svg':['rtl/control_unit.v','rtl/uart.v'],
        'cpu-controller.svg':['rtl/control_unit.v'],
        'uart-rx.svg':['rtl/uart.v'],
        'uart-tx.svg':['rtl/uart.v'],
        'pwm-phase.svg':['rtl/pwm_controller.v'],
        'pwm-deadtime.svg':['rtl/pwm_controller.v'],
        'event-timers.svg':['rtl/interrupt_controller.v'],
        'slow-echo.svg':['rtl/io_bus.v'],
    }
    diagrams=fsm_svgs()
    fsms={name:{'svg':diagrams[name],
                'sources':source_hashes(['scripts/build_visual_evidence.py']+paths)}
          for name,paths in fsm_sources.items()}
    return graphs,fsms


def expected_manifest(graphs,fsms):
    return {
        'generator':'scripts/build_visual_evidence.py',
        'scope':'VCD-derived RTL measurements and source-derived control diagrams; no physical measurements',
        'graphs':{
            name:{
                'file':f'docs/assets/results/{name}',
                'sha256':hashlib.sha256(row['svg'].encode('utf-8')).hexdigest(),
                'sources':row['sources'],
                'measurements':row['measurements'],
            } for name,row in graphs.items()
        },
        'fsm_diagrams':{
            name:{
                'file':f'docs/assets/fsm/{name}',
                'sha256':hashlib.sha256(row['svg'].encode('utf-8')).hexdigest(),
                'sources':row['sources'],
            } for name,row in fsms.items()
        },
    }


def validate():
    graphs,fsms=build()
    for group,rows in (('graphs',graphs),('fsm_diagrams',fsms)):
        for name,row in rows.items():
            path=ROOT/f'docs/assets/{"results" if group=="graphs" else "fsm"}/{name}'
            require(path.is_file() and text(path)==row['svg'],f'{relative(path)} is missing or stale')
            from xml.etree import ElementTree as ET
            ET.parse(path)
    manifest=expected_manifest(graphs,fsms)
    require(json.loads(text(MANIFEST))==manifest,'visual evidence manifest is stale')
    print('PASS: four VCD/Yosys measurement graphs and eight source-derived FSM/sequential-control diagrams.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true',help='verify generated assets without writing')
    args=parser.parse_args()
    graphs,fsms=build()
    manifest=expected_manifest(graphs,fsms)
    if args.check:
        validate()
        return
    for directory in ('docs/assets/results','docs/assets/fsm'):
        (ROOT/directory).mkdir(parents=True,exist_ok=True)
    for name,row in graphs.items():
        (ROOT/'docs/assets/results'/name).write_text(row['svg'],encoding='utf-8',newline='\n')
    for name,row in fsms.items():
        (ROOT/'docs/assets/fsm'/name).write_text(row['svg'],encoding='utf-8',newline='\n')
    MANIFEST.write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n',encoding='utf-8',newline='\n')
    validate()


if __name__=='__main__':
    main()
