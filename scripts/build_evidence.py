#!/usr/bin/env python3
"""Rebuild the lab record from simulation (no third-party Python packages)."""
from datetime import date
import gzip
import hashlib
import json
from pathlib import Path
import platform
import re
import subprocess
import sys
import zipfile

from run_wave import ROOT, capture, tool
from vcd import VCD
from wave_views import VIEWS, CURATED, layout, render
from windows_path import repository_path

sys.path.insert(0,str(ROOT))
from tools import dsd8asm as assembler, dsd8sim as golden

DATA = ROOT/'docs/evidence'
WAVES = ROOT/'docs/assets/waveforms'
PROFILES = {'walkthrough':'tb_dsd8_top','multiply':'tb_dsd8_top_multiply',
            'popcount':'tb_dsd8_top_popcount','bubblesort':'tb_dsd8_top_bubblesort',
            'tests/T34':'tb_dsd8_top_T34','interrupt_smoke':'tb_dsd8_interrupt_top'}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def put(path, text):
    path.write_text(text, encoding='utf-8', newline='\n')


def dump(path, obj):
    put(path, json.dumps(obj,indent=2,ensure_ascii=False)+'\n')


def checked(args, cwd=ROOT):
    p = subprocess.run(args, cwd=cwd, text=True, capture_output=True)
    if p.returncode:
        sys.exit(p.stdout+p.stderr or str(args))
    return p.stdout+p.stderr


def program(name):
    asm = ROOT/'sim'/(name+'.asm'); image = asm.with_suffix('.hex')
    # Some original Windows fixtures have CP1252 punctuation in comments.
    source = asm.read_bytes()
    try:
        text = source.decode('utf-8')
    except UnicodeDecodeError:
        text = source.decode('cp1252')
    words,_,listing = assembler.assemble(text)
    require(words+[0]*(512-len(words)) == golden.load_hex(image), f'ASM/HEX divergence: {name}')
    return listing, image


def profile(v, name, listing):
    ext = name == 'interrupt_smoke'; top = 'tb_dsd8_interrupt_top.' if ext else 'tb_dsd8_top.'
    cpu = top+'dut.u_cpu.'; edges = v.rises(top+'clk')
    reset = cycles = stalls = 0
    rows, trace, reads, writes, mem = [], [], set(), set(), {}
    io = None; fetch = None
    for t in edges:
        setup = lambda p: v.number(p,t,before=True)
        if not setup(top+'rst_n'):
            reset += 1; continue
        if setup(cpu+'halted'): break
        cycles += 1
        if setup(cpu+'u_ctrl.state') == 0:
            fetch = (v.ns(t), setup(cpu+'imem_addr'), setup(cpu+'imem_data'))
            io = None
        rd,wr = setup(cpu+'io_rd'),setup(cpu+'io_wr')
        if rd or wr:
            if not setup(cpu+'io_ready'): stalls += 1
            else:
                require(io is None,'duplicated bus acceptance')
                io = dict(ns=v.ns(t),direction='IN' if rd else 'OUT',port=setup(cpu+'io_port'),
                          data=setup(cpu+('io_rdata' if rd else 'io_wdata')))
        if setup(cpu+'retire'):
            pc,ir,rw,ra,rval,mw,ma,mval,flags = [setup(cpu+'retire_'+s) for s in
                ('pc','ir','rf_we','rf_addr','rf_data','mem_we','mem_addr','mem_data','flags')]
            require(fetch[1:] == (pc,ir) and listing[pc][1] == ir and setup(cpu+'dec_opcode') == ir>>12,
                    f'fetch/ROM/decode/retire disagreement {name} PC={pc}')
            require((io is not None) == (ir>>12 == 14),'missing/spurious I/O')
            if ir>>12 == 2: reads.add(setup(cpu+'rf_rd1'))
            if mw: writes.add(ma); mem[ma] = mval
            rows.append(dict(asm=listing[pc][2],pc=pc,ir=ir,fetch_ns=fetch[0],retire_ns=v.ns(t),
                next_pc=v.number(cpu+'imem_addr',t), wb=setup(cpu+'wb_sel'), rf_we=rw,rf_addr=ra,rf_data=rval,
                mem_we=mw,mem_addr=ma,mem_data=mval, a=setup(cpu+'rf_rd1'),b=setup(cpu+'rf_rd2'),
                alu=setup(cpu+'alu_result'),flags_we=setup(cpu+'flags_we_w'),flags=flags,
                pc_load=setup(cpu+'pc_load_w'), io=io))
            trace.append(f'{len(rows):04d} {pc:03X} {ir:04X} {rw} {ra} {rval:02X} {mw} {ma:02X} {mval:02X} {flags:04b}')
    require(rows and rows[-1]['ir']==0xF000 and v.number(cpu+'halted',v.end)==1, f'{name} did not halt')
    return dict(program=name, capture=PROFILES[name], reset_edges=reset, execution=cycles,total_to_halt=reset+cycles,
                retired=len(rows),stalls=stalls,cpi=round(cycles/len(rows),6), imem_words=len(listing),
                executed_words=len({r['pc'] for r in rows}), dmem_read=len(reads),dmem_written=len(writes),
                dmem_bytes=len(reads|writes),last_store={f'{a:02X}':f'{mem[a]:02X}' for a in sorted(mem)},
                leds=v.number(top+'leds',v.end),halt_ns=rows[-1]['retire_ns']),rows,trace


def pwm_counts(v, top, ctrl):
    edges = v.rises(top+'.clk'); measurements = []
    for side in 'ab':
        prefix = top+'.'+ctrl+'.'; hi = top+f'.pwm_{side}_high'; lo=top+f'.pwm_{side}_low'
        peaks = v.rises(hi)
        # A complete steady-state period, bounded by successive observed output rises.
        t0,t1 = peaks[1:3]; samples = [t for t in edges if t0 <= t < t1]
        h,l = [sum(v.number(p,t) for t in samples) for p in (hi,lo)]
        p,d,dt = [v.number(prefix+k+'_'+side,t0) for k in ('period','duty','deadtime')]
        require((len(samples),h,l)==(p,d-dt,p-d-dt),f'{side} programmed/actual width mismatch')
        for t in edges:
            if v.number(top+'.rst_n',t):
                require(v.number(hi,t)+v.number(lo,t)<=1,'overlap on PWM output pair')
        measurements.append(dict(channel=side.upper(),period=p,duty=d,deadtime=dt,start_ns=v.ns(t0),
            end_ns=v.ns(t1),clock_ns=v.ns(edges[1]-edges[0]),high=h,low=l,blank=p-h-l,
            frequency_MHz=round(1000/v.ns(t1-t0),6)))
    return measurements


def pwm_period_counts(v, top, channel, start_ns):
    prefix = top+'.'
    high_path = prefix+f'pwm_{channel}_high'
    low_path = prefix+f'pwm_{channel}_low'
    edges = v.rises(prefix+'clk')
    periods = {b-a for a,b in zip(edges,edges[1:])}
    require(len(periods)==1,'PWM source clock is not periodic')
    clock_period = periods.pop()
    start = round(start_ns*1000/v.tick_ps)
    rises = [t for t in v.rises(high_path) if t>=start]
    require(len(rises)>=2,f'{channel}: fewer than two settled high-side rises')
    first,last = rises[:2]
    points = {first,last}
    for path in (high_path,low_path):
        points.update(t for t,value in zip(*v.events(path)) if first<t<last)
    counts = {'high':0,'low':0,'both_off':0}
    points = sorted(points)
    for left,right in zip(points,points[1:]):
        duration = right-left
        require(duration%clock_period==0,f'{channel}: output transition is not clock-aligned')
        high,low = v.number(high_path,left),v.number(low_path,left)
        require(not (high and low),f'{channel}: complementary outputs overlap')
        counts['high' if high else 'low' if low else 'both_off'] += duration//clock_period
    require((last-first)%clock_period==0,f'{channel}: period is not clock-aligned')
    counts['period'] = (last-first)//clock_period
    require(sum(counts[key] for key in ('high','low','both_off'))==counts['period'],
            f'{channel}: measured intervals do not cover one complete period')
    return counts


def pwm_duty_sweep_counts(v):
    top = 'tb_pwm_duty_sweep'
    edges = v.rises(top+'.clk')
    cases = []
    for duty in (0, 64, 128, 191, 255):
        spec = VIEWS[f'pwm-duty-{duty}']
        start = round(spec['start_ns']*1000/v.tick_ps)
        end = round(spec['end_ns']*1000/v.tick_ps)
        samples = [t+round(1000/v.tick_ps) for t in edges
                   if start <= t+round(1000/v.tick_ps) <= end]
        require(len(samples) == 255, f'duty {duty}: expected 255 VCD samples, got {len(samples)}')
        high = sum(v.number(top+'.pwm_a_high', t) for t in samples)
        low = sum(v.number(top+'.pwm_a_low', t) for t in samples)
        blank = sum(not v.number(top+'.pwm_a_high', t) and
                    not v.number(top+'.pwm_a_low', t) for t in samples)
        require((high, low, blank) == (duty, 0 if duty == 0 else 255-duty,
                                       255 if duty == 0 else 0),
                f'duty {duty}: VCD output count mismatch')
        cases.append(dict(duty=duty, high=high, low=low, both_off=blank,
                          duty_percent=round(100*duty/255, 1),
                          start_ns=spec['start_ns'], end_ns=spec['end_ns']))
    return dict(period=255, deadtime=0, clock_ns=v.ns(edges[1]-edges[0]), cases=cases)


def regression():
    log = checked([sys.executable,'scripts/run_all.py']); put(DATA/'regression.log', log.rstrip()+'\n')
    lint = checked([sys.executable,'scripts/run_all.py','--lint-only']); require('LINT: PASS' in lint,'lint')
    units = json.loads((ROOT/'build/unit/results.json').read_text())
    conf = json.loads((ROOT/'build/conformance/results.json').read_text())
    n = len(units)+len(conf['baseline'])+sum(p['duplicate_of'] is None for p in conf['pipelines'])
    require(f'SUMMARY: PASS={n} FAIL=0 BLOCKED=0 TOTAL={n}' in log,'count disagreement')
    with zipfile.ZipFile(DATA/'baseline-traces.zip','w') as archive:
        for row in conf['baseline']:
            tid=row['name']; _,image=program('tests/'+tid)
            generated,state=golden.run(image)
            require(state['halted'],tid)
            stored=(image.parent/(tid+'_gold.trace')).read_text().upper().splitlines()
            actual=(ROOT/f'build/conformance/{tid}/{tid}.dut.trace').read_text().upper().splitlines()
            require(actual == stored == [golden.format_trace_line(r).upper() for r in generated],tid+' trace mismatch')
            row.update(retired=len(actual), first=actual[0],last=actual[-1])
            archive.writestr(zipfile.ZipInfo(tid+'.dut.trace'), '\n'.join(actual)+'\n',zipfile.ZIP_DEFLATED)
    alu = (ROOT/'build/unit/tb_alu_random.log').read_text().splitlines()
    put(DATA/'alu-coverage.txt','\n'.join(s.rstrip() for s in alu if '$finish called' not in s)+'\n')
    return dict(unit=units,**conf,unique=n,lint='PASS',lint_command='iverilog -g2012 -t null rtl/*.v')


def main():
    for d in (WAVES,DATA): d.mkdir(parents=True,exist_ok=True)
    results = regression()
    names = sorted({s['capture'] for s in VIEWS.values()} | set(PROFILES.values()))
    sources, metrics, pwm = {},[],{}
    pwm_sweep = None
    with repository_path(ROOT) as root:
        version=checked([tool(root,'iverilog'),'-V'],root).splitlines()[0]
        for name in names:
            if name == 'tb_dsd8_compare_loop': tb,image='tb_dsd8',Path('sim/compare_loop.hex')
            elif name.startswith('tb_dsd8_T'): tb,image='tb_dsd8',Path('sim/tests')/(name.rsplit('_',1)[1]+'.hex')
            elif name.startswith('tb_dsd8_top_'):
                tb='tb_dsd8_top'; key=next(k for k,v in PROFILES.items() if v==name); image=Path('sim')/(key+'.hex')
            else: tb,image=name,None
            path,_=capture(root,tb,image); raw=(root/path).read_bytes()
            # Preserve a published *original* (including its timestamp) if the
            # new dump differs only by the non-semantic $date header. This keeps
            # provenance for existing screenshots without manufacturing a VCD.
            archive = WAVES/(name+'.vcd.gz')
            old = gzip.decompress(archive.read_bytes()) if archive.exists() else b''
            if old and raw.partition(b'$end')[2] == old.partition(b'$end')[2] and raw.startswith(b'$date') and old.startswith(b'$date'):
                raw = old
            else:
                archive.write_bytes(gzip.compress(raw,mtime=0))
            v=VCD(root/path); sources[name]=dict(bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest(),
                tick_ps=v.tick_ps,end_ns=v.ns(v.end),command='python scripts/run_wave.py '+tb+
                (' --test '+image.stem if image and image.parent.name=='tests' else ' --asm '+image.stem if image else '')+' --no-view')
            if name == 'tb_dsd8_compare_loop':
                listing, loop_image = program('compare_loop')
                actual = (root/path.with_suffix('.trace')).read_text().upper().splitlines()
                expected, state = golden.run(loop_image)
                expected = [golden.format_trace_line(row).upper() for row in expected]
                require(actual == expected and state['halted'], 'CMP/BNE loop trace mismatch')
                put(DATA/'compare_loop.trace', '\n'.join(actual)+'\n')
                put(DATA/'compare_loop.reference.trace', '\n'.join(expected)+'\n')
                dump(DATA/'compare_loop.state.json', state)
            for cut,spec in VIEWS.items():
                if spec['capture']==name: put(WAVES/(cut+'.svg'),render(v,spec))
            for save,cut in CURATED.items():
                if VIEWS[cut]['capture']==name: put(root/'sim/waves'/(save+'.gtkw'),layout(save,v))
            if name in PROFILES.values():
                key=next(k for k,val in PROFILES.items() if val==name); listing,image=program(key)
                m,rows,trace=profile(v,key,listing)
                log=(root/path.with_suffix('.log')).read_text()
                if key!='interrupt_smoke':
                    require(f"PROFILE reset={m['reset_edges']} execution={m['execution']} retired={m['retired']} stalls={m['stalls']} dmem={m['dmem_bytes']}" in log,'posedge monitor/VCD mismatch')
                    gold,state=golden.run(image)
                    require(trace==[golden.format_trace_line(r).upper() for r in gold] and state['leds']==m['leds'],key+' golden mismatch')
                else:
                    require(f"({m['execution']} cycles)" in log,'smoke monitor/VCD mismatch')
                    put(DATA/'smoke-io.tsv','ack_ns\tpc\tir\tdir\tport\tdata\n'+''.join(
                        f"{r['io']['ns']:g}\t{r['pc']:03X}\t{r['ir']:04X}\t{r['io']['direction']}\t{r['io']['port']:02X}\t{r['io']['data']:02X}\n" for r in rows if r['io']))
                m['monitor']=next(s for s in log.splitlines() if s.startswith(('PROFILE','PASS: tb_dsd8_interrupt_top')))
                metrics.append(m)
                if key=='walkthrough':
                    dump(DATA/'execution.json',rows); put(DATA/'walkthrough.trace','\n'.join(trace)+'\n')
                    put(DATA/'walkthrough.lst',''.join(f'{pc:03X}: {word:04X}   {asm}\n' for pc,word,asm in listing))
            if tb in ('tb_pwm_demo','tb_dsd8_interrupt_top'):
                pwm[tb]=pwm_counts(v,tb,'dut' if tb=='tb_pwm_demo' else 'dut.u_pwm_controller')
            if name == 'tb_pwm_duty_sweep':
                pwm_sweep = pwm_duty_sweep_counts(v)
    results.update(date=date.today().isoformat(),rtl_revision=checked(['git','log','-1','--format=%H','--','rtl']).strip(),
                   python=platform.python_version(),system=platform.system(),compiler=version)
    dump(DATA/'results.json', results); dump(DATA/'performance.json',metrics); dump(DATA/'pwm.json',pwm)
    require(pwm_sweep is not None, 'PWM duty sweep capture missing')
    dump(DATA/'pwm-duty-sweep.json',pwm_sweep)
    dump(WAVES/'manifest.json',dict(sources=sources,views=VIEWS))
    print(f"Verified {results['unique']} cases; {len(names)} source dumps, {len(VIEWS)} waveform views, {len(metrics)} profiles.")


if __name__ == '__main__':
    main()
