#!/usr/bin/env python3
"""Fresh local verification/capture session, separate from historical snapshots."""
import argparse
from datetime import datetime, timezone
import gzip
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

from run_wave import capture
from windows_path import repository_path
from vcd import VCD
from wave_views import VIEWS as UNIT_VIEWS, view, render
from build_clock_evidence import edges, concurrent
from build_evidence import profile, program, pwm_counts, pwm_duty_sweep_counts
import build_documentation_assets as assets

ROOT=Path(__file__).resolve().parent.parent
DATA=ROOT/'docs/evidence/final-session'
FIG=ROOT/'docs/assets/screenshots'
SYN=ROOT/'docs/assets/schematics'


def sha(path): return hashlib.sha256(path.read_bytes().replace(b'\r\n',b'\n')).hexdigest()
def put(path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(value,indent=2)+'\n' if not isinstance(value,str) else value,encoding='utf-8')
def git(*args): return subprocess.check_output(['git',*args],cwd=ROOT,text=True).strip()
def source_hashes():
    return {p.relative_to(ROOT).as_posix():sha(p) for folder,pat in [('rtl','*.v'),('tb','*.v'),('sim','*.asm'),('sim','*.hex'),('tools','dsd8*.py')] for p in sorted((ROOT/folder).glob(pat))}


def verify():
    commands=[['scripts/run_all.py'],['scripts/run_all.py','--lint-only'],['scripts/run_conformance.py'],
        ['scripts/run_spec_contracts.py','--ci'],['scripts/run_synthesis.py','--check'],
        ['scripts/build_spec_evidence.py','--check'],['scripts/run_partner.py','tests/partner/haq_flags.v','--top','tb_flags_reg']]
    rows=[]
    for i,args in enumerate(commands,1):
        p=subprocess.run([sys.executable,*args],cwd=ROOT,text=True,capture_output=True,timeout=300)
        log=DATA/f'command-{i}.log';put(log,p.stdout+p.stderr)
        rows.append(dict(command='python '+' '.join(args),returncode=p.returncode,log=log.relative_to(ROOT).as_posix(),sha256=sha(log)))
        print(rows[-1]['command'], 'PASS' if p.returncode==0 else 'FAIL')
        if p.returncode: raise RuntimeError(p.stdout+p.stderr)
    put(DATA/'verification.json',dict(captured_utc=datetime.now(timezone.utc).isoformat(),revision=git('rev-parse','HEAD'),branch=git('branch','--show-current'),remote=git('remote','get-url','origin'),sources=source_hashes(),commands=rows,baseline_unique=62,unit_integration=22,baseline_traces=40,duplicate_pipelines=2,public_bounded=40,synthesis_targets=7,post_synthesis_recorded=46,note='Commands rerun here. run_synthesis --check validates retained netlists; fresh gate execution is recorded separately.'))


def specs():
    cuts={k:(name,dict(s)) for k,(name,s) in assets.VIEWS.items()}
    for key in ['alu','pc','rom','decode','control','rf','flags','ram','response','io','timers','configure']:
        s=dict(UNIT_VIEWS[key]); name=s['capture']
        cuts['unit-'+key if key=='ram' else key]=(name,s)
    for d in [0,64,128,191,255]:
        s=dict(UNIT_VIEWS[f'pwm-duty-{d}']);cuts[f'pwm-duty-{d}']=(s['capture'],s)
    cuts['system']=('tb_dsd8_interrupt_top',view('tb_dsd8_interrupt_top','Complete system: timer event, LED A5, PWM disable, HLT',1740,2276,
        'clk rst_n dut.imem_addr dut.u_cpu.instr_reg dut.u_cpu.u_ctrl.state dut.io_rd dut.io_wr dut.io_port dut.io_ready dut.u_interrupt_controller.timer_a_count dut.u_interrupt_controller.timer_a_irq leds pwm_a_high pwm_a_low pwm_b_high pwm_b_low halted'))
    return cuts


def waves(gui=True):
    FIG.mkdir(parents=True,exist_ok=True);wave_dir=DATA/'waves';wave_dir.mkdir(parents=True,exist_ok=True)
    cuts=specs();names={name for name,_ in cuts.values()}
    names |= {f'tb_dsd8_top_{n}' for n in ['multiply','popcount','bubblesort','T34']}
    commands={}
    with repository_path(ROOT) as root:
        for name in sorted(names):
            tb='tb_dsd8_top' if name.startswith('tb_dsd8_top_') else name
            asm=name.removeprefix('tb_dsd8_top_') if tb=='tb_dsd8_top' else None
            image=(Path('sim/tests/T34.hex') if asm=='T34' else Path('sim')/(asm+'.hex')) if asm else None
            path,_=capture(root,tb,image)
            raw=(root/path).read_bytes(); dest=wave_dir/(name+'.vcd.gz');dest.write_bytes(gzip.compress(raw,mtime=0))
            put(wave_dir/(name+'.log'),(root/path.with_suffix('.log')).read_text())
            commands[name]='python scripts/run_wave.py '+tb+(' --test T34' if asm=='T34' else ' --asm '+asm if asm else '')+' --no-view'
    records={};assets.OUT=FIG
    for key,(name,s) in cuts.items():
        source=wave_dir/(name+'.vcd.gz');v=VCD(source)
        if key=='timer':
            t=next(t for t in v.rises('tb_standard_io.clk') if v.number('tb_standard_io.wr',t,True) and v.number('tb_standard_io.port',t,True)==0x31 and v.number('tb_standard_io.data',t,True)==3)
            s.update(start_ns=v.ns(t)-20,end_ns=v.ns(t)+135)
        s['display_source']=name+'.vcd'
        svg=FIG/(key+'.svg');put(svg,render(v,s))
        row=dict(source=source.relative_to(ROOT).as_posix(),testbench='tb/'+s['capture']+'.v',command=commands[name],revision=git('rev-parse','HEAD'),rtl_sources={p.relative_to(ROOT).as_posix():sha(p) for p in sorted((ROOT/'rtl').glob('*.v'))},vcd_sha256=hashlib.sha256(gzip.decompress(source.read_bytes())).hexdigest(),archive_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),view=s,svg=svg.relative_to(ROOT).as_posix(),svg_sha256=sha(svg))
        if gui: row['screenshot']=assets.capture_window(gzip.decompress(source.read_bytes()),v,s,key)
        else: row['capture_status']='VCD-derived SVG only; GUI not requested'
        records[key]=row;print('Fresh figure:',key)
    metrics={};clock={}
    for name in ['ldi_add','compare_loop','walkthrough','interrupt_smoke']:
        cap='tb_dsd8_interrupt_top' if name=='interrupt_smoke' else 'tb_dsd8_top_'+name
        top='tb_dsd8_interrupt_top' if name=='interrupt_smoke' else 'tb_dsd8_top'
        clock[name]=edges(VCD(wave_dir/(cap+'.vcd.gz')),name,top,'dut.u_cpu.')
    for name,cap in [('multiply','tb_dsd8_top_multiply'),('popcount','tb_dsd8_top_popcount'),('bubblesort','tb_dsd8_top_bubblesort'),('walkthrough','tb_dsd8_top_walkthrough'),('tests/T34','tb_dsd8_top_T34'),('interrupt_smoke','tb_dsd8_interrupt_top')]:
        listing,_=program(name);m,_,_=profile(VCD(wave_dir/(cap+'.vcd.gz')),name,listing);metrics[name]=m
    put(DATA/'clock-level.json',clock)
    put(DATA/'measurements.json',dict(performance=metrics,pwm_sweep=pwm_duty_sweep_counts(VCD(wave_dir/'tb_pwm_duty_sweep.vcd.gz')),pwm=pwm_counts(VCD(wave_dir/'tb_pwm_demo.vcd.gz'),'tb_pwm_demo','dut'),concurrent=concurrent(VCD(wave_dir/'tb_dsd8_interrupt_top.vcd.gz'))))
    put(FIG/'manifest.json',dict(captured_utc=datetime.now(timezone.utc).isoformat(),generator='scripts/build_final_evidence.py --waves',waveforms=records))


def schematics(executable,viz):
    SYN.mkdir(parents=True,exist_ok=True);out=DATA/'schematics';out.mkdir(parents=True,exist_ok=True);rows={}
    version=subprocess.check_output([executable,'-V'],text=True).strip()
    targets=['dsd8_cpu','alu','register_file','pwm_controller','pwm_channel','interrupt_controller','uart','dsd8_interrupt_top']
    with repository_path(ROOT) as root:
        for top in targets:
            prefix='docs/evidence/final-session/schematics/'+top
            cmd='read_verilog -sv -defer rtl/*.v; '
            if top=='dsd8_interrupt_top':cmd+='chparam -set IMAGE "sim/interrupt_smoke.hex" dsd8_interrupt_top; '
            cmd+=f'hierarchy -check -top {top}; proc; opt; check -assert; write_json {prefix}.json; '
            # Yosys emits the actual signal-connected graph, kept distinct from
            # the existing synth -noabc generic mapped-cell resource campaign.
            cmd+=f'show -format dot -prefix {prefix} -notitle {top}; stat'
            put(out/(top+'.ys'),cmd+'\n')
            p=subprocess.run([executable,'-Q','-T','-p',cmd],cwd=root,text=True,capture_output=True,timeout=300)
            put(out/(top+'.log'),p.stdout+p.stderr)
            if p.returncode: raise RuntimeError(p.stdout+p.stderr)
            dot=out/(top+'.dot');svg=SYN/(top+'.svg')
            subprocess.run(['node',str(ROOT/'scripts/render_yosys_dot.mjs'),viz,str(dot),str(svg)],check=True,cwd=ROOT,timeout=120)
            rows[top]=dict(source_json=(out/(top+'.json')).relative_to(ROOT).as_posix(),dot=dot.relative_to(ROOT).as_posix(),script=(out/(top+'.ys')).relative_to(ROOT).as_posix(),log=(out/(top+'.log')).relative_to(ROOT).as_posix(),svg=svg.relative_to(ROOT).as_posix(),sha256={p.relative_to(ROOT).as_posix():sha(p) for p in [dot,svg,out/(top+'.json'),out/(top+'.ys'),out/(top+'.log')]})
            print('Actual Yosys schematic:',top)
    put(SYN/'manifest.json',dict(tool=version,flow='Yosys hierarchy/proc/opt/check + show DOT; Graphviz WebAssembly renders that exact DOT. Signal-connected RTL-level synthesis graphs, not generic FPGA utilization.',revision=git('rev-parse','HEAD'),rtl_sources={p.relative_to(ROOT).as_posix():sha(p) for p in sorted((ROOT/'rtl').glob('*.v'))},targets=rows))


def gate():
    from run_synthesis import invoke, tool
    import zipfile
    work=ROOT/'build/final-gate';work.mkdir(parents=True,exist_ok=True);rows=[]
    with repository_path(ROOT) as root:
        # Reuse the real retained mapped netlists, without rewriting their
        # historical manifest. This is a fresh functional execution of them.
        for top in ['dsd8_cpu','pwm_controller','interrupt_controller','dsd8_interrupt_top','dsd8_uart_top']:
            (root/'build/final-gate'/(top+'.v')).write_bytes(gzip.decompress((ROOT/'docs/evidence/synthesis'/(top+'.v.gz')).read_bytes()))
        binary='build/final-gate/cpu.vvp'
        invoke([tool(root,'iverilog'),'-g2012','-s','tb_dsd8','-o',binary,'tb/tb_dsd8.v','rtl/io_bus.v','rtl/uart.v','build/final-gate/dsd8_cpu.v'],root)
        for n in range(1,41):
            name=f'T{n:02}';trace='build/final-gate/'+name+'.trace'
            log=invoke([tool(root,'vvp'),binary,'+IMAGE=sim/tests/'+name+'.hex','+TRACE='+trace],root)
            assert (root/trace).read_text().upper().splitlines()==(ROOT/'sim/tests'/(name+'_gold.trace')).read_text().upper().splitlines()
            rows.append(dict(name=name,status='PASS',log=log))
        for bench,top in [('tb_cpu_handshake','dsd8_cpu'),('tb_pwm_demo','pwm_controller'),('tb_pwm_duty_sweep','pwm_controller'),('tb_interrupt_controller','interrupt_controller'),('tb_synth_system','dsd8_interrupt_top'),('tb_uart_gate','dsd8_uart_top')]:
            src=('sim/' if bench in ['tb_synth_system','tb_uart_gate'] else 'tb/')+bench+'.v'
            binary='build/final-gate/'+bench+'.vvp'
            invoke([tool(root,'iverilog'),'-g2012','-s',bench,'-o',binary,src,'build/final-gate/'+top+'.v'],root)
            log=invoke([tool(root,'vvp'),binary],root);assert 'PASS: '+bench in log and 'FAIL' not in log
            rows.append(dict(name=bench,status='PASS',log=log))
    put(DATA/'gate-rerun.json',dict(captured_utc=datetime.now(timezone.utc).isoformat(),cases=rows,mapped_sources={p.relative_to(ROOT).as_posix():sha(p) for p in (ROOT/'docs/evidence/synthesis').glob('*.v.gz')}))
    print('Fresh mapped-netlist executions: 46 PASS')


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--verify',action='store_true');ap.add_argument('--waves',action='store_true');ap.add_argument('--no-gui',action='store_true');ap.add_argument('--schematics',action='store_true');ap.add_argument('--gate',action='store_true');ap.add_argument('--yosys');ap.add_argument('--viz-module')
    a=ap.parse_args();DATA.mkdir(parents=True,exist_ok=True)
    if a.verify:verify()
    if a.waves:waves(not a.no_gui)
    if a.schematics:
        if not a.yosys or not a.viz_module:ap.error('--schematics requires --yosys and --viz-module')
        schematics(a.yosys,a.viz_module)
    if a.gate:gate()
