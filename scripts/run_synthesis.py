#!/usr/bin/env python3
"""Optional generic Yosys synthesis, netlist smoke checks and portable evidence.

No FPGA mapping, timing, placement or physical measurements are implied.
"""
import argparse
from collections import Counter
import gzip
import hashlib
from html import escape
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import zipfile

from run_wave import ROOT, tool
from windows_path import repository_path
from vcd import VCD
from wave_views import view, render

DEST = ROOT/'docs/evidence/synthesis'
TOPS = ('dsd8_cpu', 'pwm_controller', 'interrupt_controller', 'dsd8_interrupt_top',
        'io_bus', 'uart', 'dsd8_uart_top')
GATE_VIEW = view('tb_synth_system','Generic netlist simulation: CPU PC and complementary PWM',1750,2280,
                 'clk rst_n dut.imem_addr leds halted pwm_a_high pwm_a_low pwm_b_high pwm_b_low')
GATE_VIEW['display_source'] = 'system-gate.vcd'


def put(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8', newline='\n')


def dump(path, value):
    put(path, json.dumps(value, indent=2, sort_keys=True)+'\n')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def artifact_bytes(file):
    raw=file.read_bytes()
    if file.suffix=='.gz':
        return gzip.decompress(raw)
    return raw if file.suffix=='.zip' else raw.replace(b'\r\n',b'\n')


def invoke(args, root, log=None, timeout=300):
    p = subprocess.run([str(a) for a in args], cwd=root, text=True, capture_output=True, timeout=timeout)
    text = p.stdout+p.stderr
    if log:
        put(log, text)
    require(p.returncode == 0, f'Command failed ({p.returncode}); inspect {log}: {text[-1800:]}')
    return text


def totals(net, top):
    modules=net['modules']
    def visit(name):
        result=Counter()
        for cell in modules[name]['cells'].values():
            typ=cell['type']
            if typ in modules:
                result.update(visit(typ))
            else:
                result[typ]+=1
        return result
    cells=visit(top)
    latches=sum(n for t,n in cells.items() if 'LATCH' in t.upper())
    flops=sum(n for t,n in cells.items() if t.startswith(('$_DFF','$_SDFF')))
    require(not latches, top+' contains inferred latch cells')
    require(all(t.startswith('$_') for t in cells),top+' has unmapped generic cells')
    return dict(cells=dict(sorted(cells.items())), total_cells=sum(cells.values()),
                flip_flop_bits=flops, combinational_cells=sum(cells.values())-flops,
                latch_cells=latches, module_definitions=len(modules))


def hierarchy_svg(net, top):
    """Render actual module instances; edges denote containment, not signal nets."""
    modules=net['modules']; nodes=[]; edges=[]; leaf=0
    def walk(typ, name, depth):
        nonlocal leaf
        index=len(nodes); nodes.append(None)
        children=[(n,c['type']) for n,c in sorted(modules[typ]['cells'].items()) if c['type'] in modules]
        positions=[]
        for child,kind in children:
            at,y=walk(kind,child,depth+1); edges.append((index,at)); positions.append(y)
        y=sum(positions)/len(positions) if positions else 130+leaf*82
        if not positions:
            leaf+=1
        label=typ if not typ.startswith('$paramod') else 'instr_memory (bound IMAGE)'
        nodes[index]=(depth,y,name,label,totals(net,typ))
        return index,y
    walk(top,top,0)
    width=1200; height=max(310,leaf*82+180)
    svg=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img">',
         f'<title>{escape(top)}: hierarchy from actual Yosys synthesized netlist</title>',
         '<style>text{font:14px monospace;fill:#e7f6f2}.small{font-size:11px;fill:#9fc5cc}</style>',
         f'<rect width="{width}" height="{height}" rx="12" fill="#102732"/>',
         f'<text x="24" y="30">{escape(top)} / actual generic netlist hierarchy</text>',
         '<text x="24" y="54" class="small">Edges mean module containment, not signal routing. Counts include each instantiated child.</text>']
    x=lambda d:24+d*390
    for a,b in edges:
        d,y,*_=nodes[a]; d1,y1,*_=nodes[b]
        svg.append(f'<path d="M{x(d)+345} {y}H{x(d)+367}V{y1}H{x(d1)}" fill="none" stroke="#5cbfa7"/>')
    for d,y,name,typ,stats in nodes:
        svg += [f'<rect x="{x(d)}" y="{y-32}" width="345" height="64" rx="6" fill="#193c49" stroke="#5cbfa7"/>',
                f'<text x="{x(d)+10}" y="{y-12}">{escape(name)}</text>',
                f'<text x="{x(d)+10}" y="{y+7}" class="small">{escape(typ)}</text>',
                f'<text x="{x(d)+10}" y="{y+24}" class="small">{stats["total_cells"]} cells; {stats["flip_flop_bits"]} FF bits; 0 latches</text>']
    svg.append(f'<text x="24" y="{height-25}" class="small">Yosys synth -noabc: generic bit cells, not FPGA LUT/BRAM/timing utilization.</text>')
    return '\n'.join(svg+['</svg>',''])


def gate_tests(root):
    work=root/'build/synthesis'; cases=[]
    binary=work/'cpu-gate.vvp'
    invoke([tool(root,'iverilog'),'-g2012','-s','tb_dsd8','-o',binary,
            'tb/tb_dsd8.v','rtl/io_bus.v','rtl/uart.v','build/synthesis/dsd8_cpu/mapped.v'],root,work/'cpu-compile.log')
    for image in sorted((root/'sim/tests').glob('T*.hex')):
        trace=work/(image.stem+'.trace')
        log=invoke([tool(root,'vvp'),binary,'+IMAGE=sim/tests/'+image.name,'+TRACE='+trace.relative_to(root).as_posix()],root)
        expected=(image.parent/(image.stem+'_gold.trace')).read_text().upper().splitlines()
        actual=trace.read_text().upper().splitlines()
        require('Halted=1' in log and actual==expected,'generic netlist trace mismatch: '+image.stem)
        cases.append(dict(name=image.stem,status='PASS',retired=len(actual),trace_sha256=sha(trace.read_bytes()),log=log))
    with zipfile.ZipFile(DEST/'gate-traces.zip','w',compression=zipfile.ZIP_DEFLATED) as archive:
        for case in cases:
            archive.write(work/(case['name']+'.trace'),case['name']+'.trace')
    for bench,top in [('tb_cpu_handshake','dsd8_cpu'),('tb_pwm_demo','pwm_controller'),
                      ('tb_pwm_duty_sweep','pwm_controller'),('tb_interrupt_controller','interrupt_controller'),
                       ('tb_synth_system','dsd8_interrupt_top'),('tb_uart_gate','dsd8_uart_top')]:
        source=('sim/' if bench in ('tb_synth_system','tb_uart_gate') else 'tb/')+bench+'.v'
        binary=work/(bench+'.vvp'); compile_log=work/(bench+'-compile.log')
        invoke([tool(root,'iverilog'),'-g2012','-s',bench,'-o',binary,source,
                f'build/synthesis/{top}/mapped.v'],root,compile_log)
        args=[tool(root,'vvp'),binary]
        if bench=='tb_synth_system':
            args+=['+VCD=build/synthesis/system-gate.vcd']
        log=invoke(args,root,work/(bench+'.log'))
        require('PASS: '+bench in log and 'FAIL' not in log,bench+' generic netlist failure')
        cases.append(dict(name=bench,status='PASS',log=log,compile_log=compile_log.read_text(encoding='utf-8')))
    return cases


def check():
    manifest=json.loads((DEST/'summary.json').read_text(encoding='utf-8'))
    for path,digest in manifest['sources'].items():
        require(sha((ROOT/path).read_bytes().replace(b'\r\n',b'\n'))==digest,'stale synthesis input: '+path)
    for path,digest in manifest['artifacts'].items():
        file=ROOT/path
        require(sha(artifact_bytes(file))==digest,'synthesis artifact hash mismatch: '+path)
    for top,expected in manifest['tops'].items():
        net=json.loads(gzip.decompress((DEST/(top+'.json.gz')).read_bytes()))
        require(totals(net,top)==expected['counts'],top+' netlist/stat count disagreement')
        stats=json.loads((DEST/(top+'-stat.json')).read_text(encoding='utf-8'))
        require(stats['design']['num_cells']==expected['counts']['total_cells'],top+' Yosys stat disagreement')
        primitive_stats={t:n for t,n in stats['design']['num_cells_by_type'].items() if t.startswith('$_')}
        require(primitive_stats==expected['counts']['cells'],top+' Yosys cell-type disagreement')
        require(hierarchy_svg(net,top)==(ROOT/f'docs/assets/synthesis/{top}.svg').read_text(encoding='utf-8'),'stale synthesized hierarchy')
    tests=manifest['gate_tests']
    require(len(tests)==46 and all(t['status']=='PASS' for t in tests),'gate-level case ledger')
    with zipfile.ZipFile(DEST/'gate-traces.zip') as archive:
        for case in tests[:40]:
            raw=archive.read(case['name']+'.trace')
            gold=(ROOT/'sim/tests'/(case['name']+'_gold.trace')).read_text().upper().splitlines()
            require(sha(raw)==case['trace_sha256'] and raw.decode().upper().splitlines()==gold,
                    'archived gate trace mismatch: '+case['name'])
    v=VCD(DEST/'system-gate.vcd.gz'); top='tb_synth_system.'
    require(render(v,GATE_VIEW)==(ROOT/'docs/assets/synthesis/system-gate.svg').read_text(encoding='utf-8'),
            'stale post-synthesis waveform')
    ticks=[t for t in v.rises(top+'clk') if v.number(top+'rst_n',t,before=True)
           and not v.number(top+'halted',t,before=True)]
    require(len(ticks)==225 and v.number(top+'leds',v.end)==0xA5 and v.number(top+'halted',v.end)==1,
            'synthesized system VCD postcondition')
    for side in 'ab':
        hi,lo=[top+f'pwm_{side}_{s}' for s in ('high','low')]
        changes=set(v.events(hi)[0])|set(v.events(lo)[0])
        require(all(v.number(hi,t)+v.number(lo,t)<=1 for t in changes if t>=v.rises(top+'clk')[0]),
                'synthesized system overlap after reset')
    print('Generic synthesis: seven tops, netlist/stat recount, zero latches, 40 trace matches + six netlist benches including serial Hi!.')


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--yosys',default=os.environ.get('YOSYS'))
    ap.add_argument('--probe-rom',action='store_true',help='archive the pre-fix ROM frontend diagnostic')
    ap.add_argument('--check',action='store_true',help='offline hash/count validation; no Yosys dependency')
    args=ap.parse_args()
    if args.check:
        check(); return
    executable=args.yosys or shutil.which('yosys') or shutil.which('yowasp-yosys')
    require(executable,'No Yosys executable: supply --yosys or YOSYS, or install yosys/yowasp-yosys')
    DEST.mkdir(parents=True,exist_ok=True)
    with repository_path(ROOT) as root:
        if args.probe_rom:
            cmd='read_verilog -sv -defer rtl/*.v; hierarchy -check -top dsd8_interrupt_top'
            p=subprocess.run([executable,'-Q','-T','-p',cmd],cwd=root,text=True,capture_output=True,timeout=120)
            put(DEST/'rom-before.log',p.stdout+p.stderr)
            dump(DEST/'rom-before.json',dict(returncode=p.returncode,command=cmd,
                source_sha256=sha((ROOT/'rtl/instr_memory.v').read_bytes().replace(b'\r\n',b'\n')),
                source_revision=subprocess.check_output(['git','rev-parse','HEAD'],cwd=root,text=True).strip()))
            print('ROM frontend probe exit:',p.returncode,'; docs/evidence/synthesis/rom-before.log')
            return
        version=invoke([executable,'-V'],root).strip()
        record=dict(tool=version,flow='synth -noabc; generic bit cells; no target mapping or timing',
                    image='sim/interrupt_smoke.hex',tops={},sources={},artifacts={})
        inputs=[*sorted((ROOT/'rtl').glob('*.v')),ROOT/'sim/interrupt_smoke.hex',
                 ROOT/'scripts/run_synthesis.py',ROOT/'sim/tb_synth_system.v',ROOT/'sim/tb_uart_gate.v',ROOT/'sim/uart_echo.hex',ROOT/'tb/tb_dsd8.v',
                *[ROOT/'tb'/(n+'.v') for n in ('tb_cpu_handshake','tb_pwm_demo','tb_pwm_duty_sweep','tb_interrupt_controller')]]
        require(len((ROOT/'sim/interrupt_smoke.hex').read_text().split())==512,'synthesis ROM requires 512 padded words')
        for file in inputs:
            record['sources'][file.relative_to(ROOT).as_posix()]=sha(file.read_bytes().replace(b'\r\n',b'\n'))
        for top in TOPS:
            work=root/'build/synthesis'/top; work.mkdir(parents=True,exist_ok=True)
            prefix=work.relative_to(root).as_posix()
            commands=['read_verilog -sv -defer rtl/*.v']
            if top=='dsd8_interrupt_top':
                commands+=['chparam -set IMAGE "sim/interrupt_smoke.hex" dsd8_interrupt_top']
            if top=='dsd8_uart_top':
                commands+=['chparam -set IMAGE "sim/uart_echo.hex" dsd8_uart_top']
            if top=='io_bus':
                commands+=['chparam -set UART_PINS 1 io_bus']
            commands += [f'hierarchy -check -top {top}','proc','opt','check -assert',
                         f'synth -top {top} -noabc','check -assert',
                         f'tee -o {prefix}/stat.json stat -json',f'write_json {prefix}/mapped.json',
                         f'write_verilog -noattr {prefix}/mapped.v']
            script='; '.join(commands)
            put(work/'run.ys',script+'\n')
            log=invoke([executable,'-Q','-T','-s',prefix+'/run.ys'],root,work/'synthesis.log')
            (DEST/(top+'.log.gz')).write_bytes(gzip.compress(log.encode('utf-8'),mtime=0))
            net=json.loads((work/'mapped.json').read_text(encoding='utf-8')); counts=totals(net,top)
            record['tops'][top]=dict(counts=counts,warnings=[s for s in log.splitlines() if s.startswith('Warning:')],
                                     script=script)
            for suffix,name in [('mapped.json',top+'.json.gz'),('mapped.v',top+'.v.gz')]:
                (DEST/name).write_bytes(gzip.compress((work/suffix).read_bytes(),mtime=0))
            put(DEST/(top+'-stat.json'),(work/'stat.json').read_text(encoding='utf-8').rstrip()+'\n')
            put(ROOT/f'docs/assets/synthesis/{top}.svg',hierarchy_svg(net,top))
            print(top,counts['total_cells'],'generic cells;',counts['flip_flop_bits'],'FF bits; 0 latches')
        record['gate_tests']=gate_tests(root)
        (DEST/'system-gate.vcd.gz').write_bytes(gzip.compress((root/'build/synthesis/system-gate.vcd').read_bytes(),mtime=0))
        put(ROOT/'docs/assets/synthesis/system-gate.svg',render(VCD(DEST/'system-gate.vcd.gz'),GATE_VIEW))
        for file in [*DEST.iterdir(),*(ROOT/'docs/assets/synthesis').glob('*.svg')]:
            if file.name=='summary.json':
                continue
            record['artifacts'][file.relative_to(ROOT).as_posix()]=sha(artifact_bytes(file))
        dump(DEST/'summary.json',record)
    check()


if __name__=='__main__':
    main()
