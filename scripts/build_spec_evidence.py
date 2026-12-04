#!/usr/bin/env python3
"""Capture current compliance evidence separately from the preserved 3-Dec baseline."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys

from build_evidence import ROOT, profile, program, pwm_counts, pwm_duty_sweep_counts
from build_clock_evidence import edges, concurrent
from run_wave import capture, tool
from vcd import VCD
from wave_views import view, render
from windows_path import repository_path

DEST=ROOT/'docs/evidence/spec'
VIEWS={
    'standard-io': view('tb_standard_io','Standard I/O: timer, UART registers and real RX',0,8200,
        'clk rst_n port rd wr ready rdata leds dut.timer_count dut.tx_busy dut.rx_valid dut.rx_data rx tx'),
    'uart-echo': view('tb_uart_echo','Actual serial receive, status polling, RX clear and TX echo H',400,2300,
        'clk rst_n rx tx dut.imem_addr dut.u_cpu.instr_reg dut.u_cpu.u_ctrl.state dut.io_rd dut.io_wr dut.io_port dut.io_rdata dut.u_io.rx_valid dut.u_io.tx_busy dut.u_cpu.io_sample dut.u_cpu.retire'),
    'coexistence': view('tb_standard_optional','Standard timer/echo and optional PWM/event coexist',0,840,
        'clk rst_n dut.io_port dut.io_rd dut.io_wr dut.io_ready dut.u_io_bus.timer_count dut.u_cpu.retire leds ah al'),
    'current-transfer': view('tb_dsd8_top','Current pre-ack echo: IN/OUT/IO_WAIT and accepting edge',280,520,
        'clk rst_n dut.imem_addr dut.u_cpu.instr_reg dut.u_cpu.u_ctrl.state dut.io_rd dut.io_wr dut.io_ready dut.io_rdata dut.u_cpu.io_sample dut.cpu_retire leds'),
}


def sha(path): return hashlib.sha256(path.read_bytes().replace(b'\r\n',b'\n')).hexdigest()


def check():
    j=json.loads((DEST/'current.json').read_text())
    for path,digest in j['sources'].items(): assert sha(ROOT/path)==digest,'stale current source: '+path
    for path,digest in j['artifacts'].items(): assert sha(ROOT/path)==digest,'stale current artifact: '+path
    for key,spec in VIEWS.items():
        path=DEST/(j['views'][key]+'.vcd.gz')
        spec=dict(spec,display_source=j['views'][key]+'.vcd')
        assert (DEST/(key+'.svg')).read_text(encoding='utf-8')==render(VCD(path),spec),key+' render mismatch'
    for row in j['performance']:
        name=row['program']; listing,_=program(name)
        got,_,_=profile(VCD(DEST/(row['capture']+'.vcd.gz')),name,listing)
        got['capture']=row['capture']
        assert got==row,name+' current performance mismatch'
    assert pwm_counts(VCD(DEST/'tb_dsd8_interrupt_top.vcd.gz'),'tb_dsd8_interrupt_top','dut.u_pwm_controller')==j['pwm']
    assert pwm_duty_sweep_counts(VCD(DEST/'tb_pwm_duty_sweep.vcd.gz'))==j['pwm_sweep']
    assert concurrent(VCD(DEST/'tb_dsd8_interrupt_top.vcd.gz'))==j['concurrent_pwm']
    assert all(r['status']=='PASS' for r in j['units']) and len(j['units'])+40==j['unique_baseline']
    assert {r['name'] for r in j['units']}=={p.name for p in (ROOT/'tb').glob('tb_*.v') if p.name!='tb_dsd8.v'},'stale current bench discovery'
    assert len(j['performance'])==6,'six current profiles required'
    contracts=json.loads((DEST/'results.json').read_text())
    assert len(contracts['cases'])==40 and all(r['status']=='PASS' for r in contracts['cases'])
    for name,digest in contracts['rtl_sha256'].items(): assert sha(ROOT/'rtl'/name)==digest,'stale contracts: '+name
    print('PASS: current sources/artifacts, 40 public contracts, six remeasured profiles, UART/I/O views, five duty cases and autonomous PWM.')


def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('--check',action='store_true'); args=ap.parse_args()
    if args.check: check(); return
    DEST.mkdir(parents=True,exist_ok=True)
    j={'performance':[],'views':{},'clock_examples':{},'commands':{}}
    commands=[['scripts/run_all.py'],['scripts/run_all.py','--lint-only'],['scripts/run_conformance.py'],
        ['scripts/run_partner.py','tests/partner/haq_flags.v','--top','tb_flags_reg'],
        ['scripts/build_clock_evidence.py','--check'],['scripts/run_spec_contracts.py']]
    for i,cmd in enumerate(commands):
        p=subprocess.run([sys.executable,*cmd],cwd=ROOT,capture_output=True,text=True,timeout=180)
        log=p.stdout+p.stderr; name=f'command-{i+1}.log'
        (DEST/name).write_text(log,encoding='utf-8')
        j['commands']['python '+' '.join(cmd)]={'exitcode':p.returncode,'log':name}
        if p.returncode: raise RuntimeError(log)
    j['units']=json.loads((ROOT/'build/unit/results.json').read_text()); j['unique_baseline']=len(j['units'])+40
    for row in j['units']:
        name=Path(row['name']).stem+'.log'
        (DEST/('unit-'+name)).write_text((ROOT/'build/unit'/name).read_text(encoding='utf-8'),encoding='utf-8')
    with repository_path(ROOT) as root:
        j['tool_versions']={'python':sys.version,'platform':platform.platform(),
            'iverilog':subprocess.check_output([tool(root,'iverilog'),'-V'],cwd=root,text=True,stderr=subprocess.STDOUT).splitlines()[0],
            'git':subprocess.check_output(['git','--version'],cwd=root,text=True).strip()}
        captures=[('tb_standard_io',None),('tb_uart',None),('tb_uart_echo',None),('tb_standard_optional',None),
            ('tb_pwm_duty_sweep',None),('tb_pwm_demo',None),('tb_dsd8_interrupt_top',None)]
        profiles={'walkthrough':'tb_dsd8_top_walkthrough','multiply':'tb_dsd8_top_multiply','popcount':'tb_dsd8_top_popcount',
                  'bubblesort':'tb_dsd8_top_bubblesort','tests/T34':'tb_dsd8_top_T34'}
        captures += [('tb_dsd8_top',Path('sim')/(name+'.hex')) for name in profiles]
        captures += [('tb_dsd8_top',Path('sim')/(name+'.hex')) for name in ('ldi_add','compare_loop')]
        for tb,image in captures:
            path,_=capture(root,tb,image); base=path.stem
            raw=(root/path).read_bytes(); archive=DEST/(base+'.vcd.gz')
            archive.write_bytes(gzip.compress(raw,mtime=0))
            (DEST/(base+'.log')).write_text((root/path.with_suffix('.log')).read_text(),encoding='utf-8')
            v=VCD(archive)
            name=next((n for n,b in profiles.items() if b==base),None)
            if tb=='tb_dsd8_interrupt_top': name='interrupt_smoke'
            if name:
                listing,_=program(name); metrics,rows,trace=profile(v,name,listing); metrics['capture']=base; j['performance'].append(metrics)
                if name=='walkthrough': j['current_execution']=rows
            if image and image.stem in ('ldi_add','compare_loop'):
                j['clock_examples'][image.stem]=edges(v,image.stem,'tb_dsd8_top','dut.u_cpu.')
            for key,spec in VIEWS.items():
                if spec['capture']==tb and (tb!='tb_dsd8_top' or image.stem=='walkthrough'):
                    spec['display_source']=base+'.vcd'
                    (DEST/(key+'.svg')).write_text(render(v,spec),encoding='utf-8'); j['views'][key]=base
        j['pwm']=pwm_counts(VCD(DEST/'tb_dsd8_interrupt_top.vcd.gz'),'tb_dsd8_interrupt_top','dut.u_pwm_controller')
        j['pwm_sweep']=pwm_duty_sweep_counts(VCD(DEST/'tb_pwm_duty_sweep.vcd.gz'))
        j['concurrent_pwm']=concurrent(VCD(DEST/'tb_dsd8_interrupt_top.vcd.gz'))
    # Stable source hashes are authoritative for a run made before its evidence
    # commit exists. The parent commit is also recorded; no future hash is invented.
    j['parent_revision']=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
    j['sources']={p.relative_to(ROOT).as_posix():sha(p) for folder,pat in [('rtl','*.v'),('tb','*.v'),('scripts','*.py')]
                  for p in sorted((ROOT/folder).glob(pat))}
    j['artifacts']={p.relative_to(ROOT).as_posix():sha(p) for p in sorted(DEST.iterdir()) if p.name!='current.json'}
    (DEST/'current.json').write_text(json.dumps(j,indent=2)+'\n',encoding='utf-8')
    check()

if __name__=='__main__': main()
