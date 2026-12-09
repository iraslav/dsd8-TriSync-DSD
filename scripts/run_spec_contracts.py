#!/usr/bin/env python3
"""Independent public tests of PDF 8.4 contracts; never the private grader.

Existing sim/tests images/golden traces and tools/dsd8*.py are never changed.
New expected traces are generated from the unmodified course model before DUT
simulation. Both are archived, together with sources, logs and side effects.
"""
from collections import Counter
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import zipfile

from run_wave import ROOT, tool
from windows_path import repository_path
sys.path.insert(0, str(ROOT))
from tools import dsd8asm as asm, dsd8sim as ref

CONTRACTS = [
    'LDI all eight writable registers','LDI five boundaries','MOV every register pair',
    'LDI preserves flags','NOP state preservation','immediate source dependency',
    'same source on both ALU ports','rd=rs1=rs2','all never-written RAM is zero',
    'store/load at 00 and FF','address is register contents','ST [Rx],Rx',
    'walking ones at all 256 RAM addresses','LD preserves flags',
    'ADD carry boundaries','SUB no-borrow carry','signed overflow',
    'logic clears C/V','shifted bits into carry','logical SHR','CMP has no RF write',
    'constructed arithmetic shift','JMP forward/back/000/last used',
    'all eight branch conditions taken','all eight branch conditions fall through',
    'self-target conditional branch; taken-loop escape needs reset',
    'branches preserve flags','both unsigned orders at 7F/80','signed N xor V ordering',
    'exact 256-iteration loop','LED output and independent switches','unmapped I/O',
    'RAM/I/O isolation','repeated variable 0..7 echo waits','IN/OUT preserve flags',
    'multiply visible LED 5B','popcount visible LED 06','eight-byte bubble sort',
    'max/min over complete block','scripted serial UART Hi! polling echo',
]


def sources():
    cases = {}
    for n in range(1,40):
        raw=(ROOT/f'sim/tests/T{n:02}.asm').read_bytes()
        try: cases[n]=raw.decode('utf-8')
        except UnicodeDecodeError: cases[n]=raw.decode('cp1252')
    cases[3]='\n'.join(f'LDI R{s}, {17+s}\nMOV R{d}, R{s}' for s in range(8) for d in range(8))+'\nHLT'
    cases[9]='LDI R0,0\nLDI R7,1\nLOOP: LD R1,[R0]\nADD R0,R0,R7\nBNE LOOP\nHLT'
    cases[13]='''LDI R0,0
LDI R1,1
LDI R7,1
STORE: ST [R0],R1
SHL R1,R1
BNE KEEP
LDI R1,1
KEEP: ADD R0,R0,R7
BNE STORE
READ: LD R2,[R0]
ADD R0,R0,R7
BNE READ
HLT'''
    cases[22]='\n'.join(f'''LDI R1,{a}
LDI R3,128
AND R4,R1,R3
SHR R2,R1
OR R2,R2,R4''' for a in (0,1,127,128,255))+'\nHLT'
    cases[23]='BEQ DONE\nLDI R1,1\nJMP FORWARD\nBACK: CMP R1,R1\nJMP 0\nFORWARD: JMP BACK\nDONE: HLT'
    names=['BEQ','BNE','BCS','BCC','BMI','BPL','BVS','BVC']
    true_pairs=[(0,0),(0,1),(1,0),(0,1),(0,1),(1,0),(128,1),(0,0)]
    false_pairs=[(0,1),(0,0),(0,1),(1,0),(1,0),(0,1),(0,0),(128,1)]
    for n,pairs in ((24,true_pairs),(25,false_pairs)):
        rows=[]
        for k,(branch,(a,b)) in enumerate(zip(names,pairs)):
            rows += [f'LDI R1,{a}',f'LDI R2,{b}','CMP R1,R2']
            if n==24: rows += [f'{branch} OK{k}','JMP BAD',f'OK{k}: LDI R6,{k+1}']
            else: rows += [f'{branch} BAD',f'LDI R6,{k+1}']
        cases[n]='\n'.join(rows+['HLT','BAD: LDI R6,255','HLT'])
    cases[26]='LDI R1,1\nCMP R1,R1\nSELF: BNE SELF\nHLT'
    cases[28]='LDI R1,128\nLDI R2,127\nCMP R1,R2\nBCS A\nHLT\nA: CMP R2,R1\nBCC B\nHLT\nB: LDI R6,2\nHLT'
    rows=[]
    for k,(a,b) in enumerate(( (a,b) for a in (0,1,127,128,255) for b in (0,1,127,128,255))):
        rows += [f'LDI R1,{a}',f'LDI R2,{b}','CMP R1,R2',f'BVS V{k}',f'BMI LT{k}',
                 f'JMP GE{k}',f'V{k}: BPL LT{k}',f'GE{k}: LDI R4,0',f'JMP END{k}',
                 f'LT{k}: LDI R4,1',f'END{k}: NOP']
    cases[29]='\n'.join(rows+['HLT'])
    cases[34]='LDI R7,1\nLDI R1,0\nLOOP: OUT 0x40,R1\nIN R2,0x40\nOUT 0x02,R2\nADD R1,R1,R7\nBNE LOOP\nHLT'
    cases[35]='LDI R0,0\nLDI R1,128\nLDI R2,1\nSUB R3,R1,R2\nOUT 2,R3\nIN R4,0\nBVS OK\nHLT\nOK: LD R5,[R0]\nOUT 0x40,R4\nIN R6,0x40\nBVS DONE\nHLT\nDONE: HLT'
    values=[0x12,0x85,0x43,0xFF,0,0x80,0x7F,1]
    rows=[]
    for a,b in enumerate(values): rows += [f'LDI R0,{a}',f'LDI R1,{b}','ST [R0],R1']
    rows += ['LDI R0,0','LD R1,[R0]','MOV R2,R1','LDI R7,1','LDI R6,8',
             'LOOP: LD R3,[R0]','CMP R3,R1','BCS NOTMIN','MOV R1,R3',
             'NOTMIN: CMP R3,R2','BCC NOTMAX','MOV R2,R3',
             'NOTMAX: ADD R0,R0,R7','CMP R0,R6','BNE LOOP','OUT 2,R2','OUT 0x10,R1','HLT']
    cases[39]='\n'.join(rows)
    return cases


def invoke(args,root):
    p=subprocess.run([str(x) for x in args],cwd=root,text=True,capture_output=True,timeout=60)
    if p.returncode: raise RuntimeError(p.stdout+p.stderr)
    return p.stdout+p.stderr


def run():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--ci',action='store_true',help='execute fresh tests under build/, without rewriting committed evidence')
    args=ap.parse_args()
    dest=ROOT/('build/spec-ci' if args.ci else 'docs/evidence/spec'); dest.mkdir(parents=True,exist_ok=True)
    results=[]
    with repository_path(ROOT) as root, zipfile.ZipFile(dest/'contracts.zip','w',zipfile.ZIP_DEFLATED) as archive:
        work=root/'build/spec'; work.mkdir(parents=True,exist_ok=True)
        binary=work/'contracts.vvp'
        invoke([tool(root,'iverilog'),'-g2012','-s','tb_spec_contract','-o',binary,
                'sim/tb_spec_contract.v',*sorted((root/'rtl').glob('*.v'))],root)
        for n,source in sources().items():
            name=f'C{n:02}'; path=work/(name+'.hex'); trace=work/(name+'.dut.trace')
            words,_,_=asm.assemble(source)
            image=''.join(f'{w:04X}\n' for w in words+[0]*(512-len(words)))
            path.write_text(image,encoding='utf-8')
            gold,state=ref.run(path,switches=0xA5,buttons=0x1B)
            expected=[ref.format_trace_line(r).upper() for r in gold]
            assert state['halted'],name+' golden did not halt'
            log=invoke([tool(root,'vvp'),binary,f'+IMAGE=build/spec/{name}.hex',
                        f'+TRACE=build/spec/{name}.dut.trace',f'+VCD=build/spec/{name}.vcd'],root)
            actual=trace.read_text().upper().splitlines()
            difference=next((f'line {k}: expected {a}; actual {b}' for k,(a,b) in
                enumerate(zip(expected,actual),1) if a!=b),None)
            if len(expected)!=len(actual): difference=f'trace length expected={len(expected)}, actual={len(actual)}'
            side=re.search(r'SIDE leds=(\w+) seg_value=(\w+) seg_enable=(\w+) cycles=(\d+) retired=(\d+) stalls=(\d+) reads=(\d+) writes=(\d+)',log)
            assert side,name+' missing side-effect ledger'
            led,seg,en=(int(v,16) for v in side.groups()[:3])
            ram={int(a,16):int(b,16) for a,b in re.findall(r'RAM (\w+) (\w+)',log)}
            wanted={a:state['dmem_nonzero'].get(a,0) for a in range(256)}
            side_ok=(led,seg,en)==(state['leds'],state['seg_value'],state['seg_enable']&15) and ram==wanted
            assert side_ok,name+' peripheral/RAM side effect mismatch'
            if n in (24,25): assert state['registers'][6]==8
            if n==29:
                signed=lambda x:x if x<128 else x-256
                observed=[r['rf_data'] for r in gold if r['rf_we'] and r['rf_addr']==4]
                assert observed==[int(signed(a)<signed(b)) for a in (0,1,127,128,255) for b in (0,1,127,128,255)]
            if n==39: assert state['registers'][1:3]==[0,255]
            if n==13: assert wanted=={a:1<<(a%8) for a in range(256)},'walking-one expected RAM pattern'
            for suffix,data in [('asm',source),('hex',image),('gold.trace','\n'.join(expected)+'\n'),('dut.trace','\n'.join(actual)+'\n'),('log',log)]:
                archive.writestr(name+'.'+suffix,data)
            if n in (24,25,29,34,35,36,37,39):
                (dest/(name+'.vcd.gz')).write_bytes(gzip.compress((work/(name+'.vcd')).read_bytes(),mtime=0))
            results.append(dict(case=name,contract=CONTRACTS[n-1],status='FAIL' if difference else 'PASS',
                first_difference=difference,retired=len(actual),cycles=int(side[4]),stalls=int(side[6]),
                side_effects='PASS: all 256 RAM bytes, LEDs, display registers',leds=led,
                source=f'contracts.zip/{name}.asm',expected=f'contracts.zip/{name}.gold.trace',actual=f'contracts.zip/{name}.dut.trace',
                qualification='Not-taken self target; taken self branch cannot escape without external intervention in this ISA.' if n==26 else 'Independent public test, not official stimulus.'))
            print(name,results[-1]['status'],len(actual),'retirements')
        # The non-halting official example uses genuine serial pins, not a canned
        # instruction-limit success. Replay its actual accepted read values through
        # the unchanged course model and compare every retirement field.
        vvp=work/'uart.vvp'
        invoke([tool(root,'iverilog'),'-g2012','-s','tb_uart_echo','-o',vvp,'tb/tb_uart_echo.v',*sorted((root/'rtl').glob('*.v'))],root)
        log=invoke([tool(root,'vvp'),vvp,'+VCD=build/spec/C40.vcd'],root)
        assert 'PASS: tb_uart_echo' in log and 'UART terminal: Hi!' in log
        from vcd import VCD
        v=VCD(work/'C40.vcd'); cpu='tb_uart_echo.dut.u_cpu.'
        model=ref.Cpu(ref.load_hex(root/'sim/uart_echo.hex')); actual=[]; expected=[]
        for t in v.rises('tb_uart_echo.clk'):
            pre=lambda p:v.number(cpu+p,t,before=True)
            if pre('rst_n') and pre('retire'):
                if pre('instr_reg')>>12==14 and not(pre('instr_reg')&256):
                    port=pre('instr_reg')&255
                    if port==0x22:
                        # TX busy timing is outside the instruction-level model;
                        # an I/O adapter feeds measured external status to it.
                        status=pre('io_sample')
                        model.io_read=lambda p,s=status:s if p==0x22 else 0
                    else:
                        byte=pre('io_sample'); model.io_read=lambda p,b=byte:b if p==0x21 else 0
                row=model.step(); expected.append(ref.format_trace_line(row).upper())
                vals=[pre('retire_'+s) for s in ('pc','ir','rf_we','rf_addr','rf_data','mem_we','mem_addr','mem_data','flags')]
                a,b,c,d,e,f,g,h,i=vals
                actual.append(f'{len(actual)+1:04d} {a:03X} {b:04X} {c} {d} {e:02X} {f} {g:02X} {h:02X} {i:04b}')
        assert actual==expected and model.uart_tx_log==[72,105,33] and not model.halted
        print('C40 PASS',len(actual),'retirements')
        for suffix,data in [('asm',(ROOT/'sim/uart_echo.asm').read_text()),('hex',(ROOT/'sim/uart_echo.hex').read_text()),
                            ('gold.trace','\n'.join(expected)+'\n'),('dut.trace','\n'.join(actual)+'\n'),('log',log)]: archive.writestr('C40.'+suffix,data)
        (dest/'C40.vcd.gz').write_bytes(gzip.compress((work/'C40.vcd').read_bytes(),mtime=0))
        results.append(dict(case='C40',contract=CONTRACTS[39],status='PASS',first_difference=None,retired=len(actual),
            side_effects='PASS: independently decoded serial Hi!, three RX clears, RAM unchanged, I/O flags unchanged',
            qualification='Bounded non-halting B.4; unchanged ISA model with externally observed input/status adapter, plus independent serial scoreboard.'))
    record=dict(revision=invoke(['git','rev-parse','HEAD'],ROOT).strip(),
        rtl_sha256={p.name:hashlib.sha256(p.read_bytes().replace(b'\r\n',b'\n')).hexdigest() for p in sorted((ROOT/'rtl').glob('*.v'))},
        cases=results,totals=dict(Counter(r['status'] for r in results)),private_suite='BLOCKED: official private images/stimulus not supplied',
        compiler=invoke([tool(ROOT,'iverilog'),'-V'],ROOT).splitlines()[0])
    (dest/'results.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
    report=['# Public specification-contract conformance report','',
        'Generated by `python scripts/run_spec_contracts.py`. These C01–C40 are independent public tests of §8.4, not the private instructor suite. Original T01–T40 and stored golden files are preserved. C26 tests a not-taken self-target; an unchanging taken self-loop has no architectural escape without reset/IRQ. No private score is claimed.','',
        f"Source revision: `{record['revision']}`; exact RTL content hashes and tool version are in [results.json](evidence/spec/results.json).",'',
        '[Programs, HEX, expected/actual ten-field traces and console logs](evidence/spec/contracts.zip). C40 uses a serial-input/status adapter around the unmodified course ISA model; the independent UART scoreboard additionally checks output bytes and RX side effects. Duplicate demonstrations and overlapping legacy cases are not added to the 62-case baseline total.','',
        '| Case | PDF §8.4 contract | Result | Retired | Side effects / first difference |','| --- | --- | --- | ---: | --- |']
    report += [f"| {r['case']} | {r['contract']} | {r['status']} | {r['retired']} | {r['first_difference'] or r['side_effects']} |" for r in results]
    report += ['',f"Public contract executions: {record['totals']}. Private suite: BLOCKED. Human clarification of taken-self-loop escape: BLOCKED.",'']
    (dest/'CONFORMANCE_REPORT.md' if args.ci else ROOT/'docs/CONFORMANCE_REPORT.md').write_text('\n'.join(report),encoding='utf-8')
    if any(r['status']!='PASS' for r in results): raise SystemExit(1)

if __name__=='__main__': run()
