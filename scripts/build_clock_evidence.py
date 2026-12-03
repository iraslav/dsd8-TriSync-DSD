#!/usr/bin/env python3
"""Capture exact viva programs and derive per-edge and concurrent PWM evidence."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path

from build_evidence import ROOT, DATA, WAVES, dump, put, program, require, golden
from run_wave import capture
from vcd import VCD
from wave_views import view, render
from windows_path import repository_path
from tools import dsd8asm as assembler

STATES = {0: 'FETCH', 1: 'EXECUTE', 2: 'IO_WAIT', 3: 'WRITEBACK', 4: 'HALTED'}
CAPTURES = {
    'ldi_add': ('tb_dsd8_top', 'dut.u_cpu.', 'viva-add'),
    'compare_loop': ('tb_dsd8_top', 'dut.u_cpu.', 'viva-loop'),
    'walkthrough': ('tb_dsd8_top', 'dut.u_cpu.', 'tb_dsd8_top'),
    'interrupt_smoke': ('tb_dsd8_interrupt_top', 'dut.u_cpu.', 'tb_dsd8_interrupt_top'),
}
ADD_VIEW = view('tb_dsd8_top', 'Exact LDI / ADD program: ROM, decode and retiring edges', 25, 156,
    'clk rst_n dut.imem_addr dut.imem_data dut.u_cpu.instr_reg dut.u_cpu.dec_opcode '
    'dut.u_cpu.dec_rd dut.u_cpu.dec_imm8 dut.u_cpu.u_ctrl.state dut.u_cpu.rf_rd1 '
    'dut.u_cpu.rf_rd2 dut.u_cpu.alu_result dut.u_cpu.rf_we_w dut.u_cpu.rf_wd_w '
    'dut.cpu_retire_flags dut.cpu_retire')
ADD_VIEW['display_source'] = 'tb_dsd8_top_ldi_add.vcd'
CONCURRENT_VIEW = view('tb_dsd8_interrupt_top', 'One RTL capture: CPU timer polling and autonomous PWM A/B', 1500, 2020,
    'clk rst_n dut.imem_addr dut.u_cpu.instr_reg dut.u_cpu.u_ctrl.state dut.u_cpu.retire '
    'dut.io_rd dut.io_wr dut.io_port dut.u_interrupt_controller.timer_a_count '
    'dut.u_interrupt_controller.timer_a_irq dut.u_pwm_controller.u_pwm_a.phase_count '
    'pwm_a_high pwm_a_low dut.u_pwm_controller.u_pwm_b.phase_count pwm_b_high pwm_b_low')


def edges(v, name, top, suffix):
    cpu = top + '.' + suffix
    listing, image = program(name)
    rows, trace, registers = [], [], [0]*8
    for t in v.rises(top+'.clk'):
        pre = lambda p: v.number(cpu+p, t, before=True)
        post = lambda p: v.number(cpu+p, t)
        if not v.number(top+'.rst_n', t, before=True):
            continue
        if pre('halted'):
            break
        state = pre('u_ctrl.state')
        pc = pre('imem_addr')
        ir = pre('imem_data') if state == 0 else pre('instr_reg')
        retired = pre('retire')
        change = '-'
        if retired:
            vals = [pre('retire_'+s) for s in ('pc','ir','rf_we','rf_addr','rf_data','mem_we','mem_addr','mem_data','flags')]
            a,b,c,d,e,f,g,h,i = vals
            trace.append(f'{len(trace)+1:04d} {a:03X} {b:04X} {c} {d} {e:02X} {f} {g:02X} {h:02X} {i:04b}')
            if c:
                change = f'R{d}: {registers[d]:02X}->{e:02X}'
                registers[d] = e
        mem = f"[{pre('rf_rd1'):02X}]={pre('rf_rd2'):02X}" if pre('dmem_we_w') else '-'
        io = '-'
        if pre('io_rd') or pre('io_wr'):
            direction = 'IN' if pre('io_rd') else 'OUT'
            data = pre('io_rdata') if pre('io_rd') else pre('io_wdata')
            io = f"{direction} {pre('io_port'):02X}={data:02X} ready={pre('io_ready')}"
            if pre('io_rd') and pre('io_ready'):
                require(post('io_sample') == data, 'accepted IN byte not captured')
        if pre('flags_we_w'):
            require(post('flags_out') == pre('retire_flags'), 'flag register/trace disagreement')
        rows.append(dict(cycle=len(rows)+1, ns=v.ns(t), pc=f'{pc:03X}',
            ir=f'{ir:04X}', rom=f"{pre('imem_data'):04X}", ir_before=f"{pre('instr_reg'):04X}",
            ir_after=f"{post('instr_reg'):04X}", asm=listing[pc][2], state=STATES[state],
            state_after=STATES[post('u_ctrl.state')], a=f"{pre('rf_rd1'):02X}", b=f"{pre('rf_rd2'):02X}",
            alu=f"{pre('alu_result'):02X}", rf_we=pre('rf_we_w'), wb_sel=pre('wb_sel'),
            register_change=change, flags=f"{pre('flags_out'):04b}->{post('flags_out'):04b}",
            memory=mem, output=io, leds=f"{v.number(top+'.leds',t):02X}",
            next_pc=f"{post('imem_addr'):03X}", retire=retired, registers=registers.copy()))
    require(trace and trace[-1].split()[2] == 'F000', name+' missing HLT')
    if name != 'interrupt_smoke':
        expected, state = golden.run(image)
        require(trace == [golden.format_trace_line(r).upper() for r in expected], name+' reference mismatch')
        require(registers == state['registers'], name+' shadow RF differs from reference')
    stalls = sum('ready=0' in r['output'] for r in rows)
    require(len(rows) == 3*len(trace)+stalls, name+' edge/CPI accounting')
    return dict(cycles=rows, retired=len(trace), execution=len(rows), stalls=stalls,
                cpi=len(rows)/len(trace), final_registers=registers, trace=trace)


def concurrent(v):
    top = 'tb_dsd8_interrupt_top.'
    pwm = top+'dut.u_pwm_controller.'
    timer = top+'dut.u_interrupt_controller.'
    active = [t for t in v.rises(top+'clk') if v.number(top+'rst_n',t,before=True)]
    clock_ns = v.ns(active[1]-active[0])
    accepted = lambda t,port: (v.number(top+'dut.io_wr',t,before=True)
        and v.number(top+'dut.io_ready',t,before=True)
        and v.number(top+'dut.io_port',t,before=True)==port)
    # Timer programming through software event clearing, including both polls.
    # The sticky flag being set does not stop the timer or the polling program.
    start = next(t for t in active if accepted(t,0x52))
    end = next(t for t in active if t>start and accepted(t,0x59))
    ticks = [t for t in active if start <= t <= end]
    require(len(ticks)>48, 'insufficient timer polling/PWM observation')
    start,end = ticks[0],ticks[-1]
    cpu = top+'dut.u_cpu.'
    retired = []
    for t in ticks:
        require(not (v.number(top+'dut.io_wr',t,before=True) and
                    0x60 <= v.number(top+'dut.io_port',t,before=True) <= 0x6A), 'PWM reprogrammed in autonomous interval')
        if v.number(cpu+'retire',t,before=True):
            retired.append(dict(ns=v.ns(t),pc=f"{v.number(cpu+'retire_pc',t,before=True):03X}",
                                ir=f"{v.number(cpu+'retire_ir',t,before=True):04X}"))
    require(any(r['ir'].startswith('E') for r in retired) and any(r['ir'].startswith('D') for r in retired),
            'concurrent interval must contain IN and a retired branch')
    channels=[]
    for side in 'ab':
        hi,lo = (top+f'pwm_{side}_{s}' for s in ('high','low'))
        # Test every value-change timestamp, not only posedges.
        changes = sorted(set(v.events(hi)[0]) | set(v.events(lo)[0]))
        require(all(v.number(hi,t)+v.number(lo,t)<=1 for t in changes
                    if t >= v.rises(top+'clk')[0]),'PWM overlap after first reset edge')
        p=v.number(pwm+'period_'+side,start)
        dt=v.number(pwm+'deadtime_'+side,start)
        phase=pwm+f'u_pwm_{side}.phase_count'
        for t in ticks:
            require(v.number(phase,t)==(v.number(phase,t,before=True)+1)%p,'PWM phase stopped while CPU polling')
        rises=[t for t in v.rises(hi) if start <= t <= end]
        periods=[v.ns(b-a) for a,b in zip(rises,rises[1:])]
        require(periods and all(ns==p*clock_ns for ns in periods),'autonomous period mismatch')
        gaps=[]
        for i,t in enumerate(changes[:-1]):
            t1=changes[i+1]
            if start <= t and t1 <= end and not v.number(hi,t) and not v.number(lo,t):
                gaps.append(v.ns(t1-t)/clock_ns)
        require(gaps and all(g==dt for g in gaps),'measured dead-time mismatch')
        channels.append(dict(channel=side.upper(),period_clocks=p,deadtime_clocks=dt,
                             high_rises_ns=[v.ns(t) for t in rises],periods_ns=periods,blank_gaps_clocks=gaps))
    return dict(start_ns=v.ns(start),end_ns=v.ns(end),active_edges=len(ticks),
                timer_enabled_edges=sum(v.number(timer+'timer_a_enable',t,before=True) for t in ticks),
                pwm_configuration_writes=0,retirements=retired,channels=channels)


def computed():
    record={}
    for name,(top,suffix,archive) in CAPTURES.items():
        path=WAVES/(archive+'.vcd.gz')
        raw=gzip.decompress(path.read_bytes())
        record[name]=dict(archive=path.relative_to(ROOT).as_posix(),sha256=hashlib.sha256(raw).hexdigest(),
                          **edges(VCD(path),name,top,suffix))
    record['concurrent_pwm']=concurrent(VCD(WAVES/'tb_dsd8_interrupt_top.vcd.gz'))
    require(record['ldi_add']['final_registers'][1:4]==[5,3,8], 'exact ADD result')
    loop=record['compare_loop']
    require(loop['final_registers'][1:3]==[0,3], 'loop result')
    branch=[r for r in loop['cycles'] if r['retire'] and r['ir'].startswith('D')]
    require([r['next_pc'] for r in branch]==['003','003','007'], 'expected two taken branches and fallthrough')
    return record


def cycle_markdown(record):
    text=['# Measured clock-edge ledger', '',
          'Generated from retained RTL VCDs by `python scripts/build_clock_evidence.py`.', '',
          'State/operands/enables are sampled **before** the rising edge; arrows and LED values show settled effects after that edge. During FETCH the instruction column is ROM[PC], while the IR still holds the preceding instruction. RF state is reconstructed from actual retirement writes and compared with the course model for baseline programs. Non-ALU opcodes have an electrically present but unused ALU output.', '']
    for name in CAPTURES:
        item=record[name]
        text += [f'## {name}', '', f"{item['execution']} active edges / {item['retired']} retirements = {item['cpi']:.6f} CPI; {item['stalls']} stalled request edges. Reset and post-halt observation excluded.", '',
                 '| Cycle / ns | PC → next | Instruction | FSM → next | A / B / ALU | Register change | ZNCV | RAM write | Output / handshake |',
                 '|---|---|---|---|---|---|---|---|---|']
        for r in item['cycles']:
            text.append(f"| {r['cycle']} / {r['ns']:g} | {r['pc']} → {r['next_pc']} | {r['ir']} {r['asm']} | {r['state']} → {r['state_after']} | {r['a']} / {r['b']} / {r['alu']} | {r['register_change']} | {r['flags']} | {r['memory']} | {r['output']}; LED={r['leds']} |")
        text.append('')
    return '\n'.join(text).rstrip()+'\n'


def check():
    record=computed()
    require(json.loads((DATA/'clock-level.json').read_text(encoding='utf-8'))==record,'stale clock evidence')
    require((DATA/'clock-cycles.md').read_text(encoding='utf-8')==cycle_markdown(record),'stale cycle table')
    for spec,file,archive in ((ADD_VIEW,'viva-add.svg','viva-add'),
                              (CONCURRENT_VIEW,'concurrent-pwm.svg','tb_dsd8_interrupt_top')):
        require((WAVES/file).read_text(encoding='utf-8')==render(VCD(WAVES/(archive+'.vcd.gz')),spec),'stale '+file)
    print('Clock evidence: exact ADD, three-iteration loop, memory/I/O edge tables and concurrent PWM remeasured.')


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--check',action='store_true'); args=ap.parse_args()
    if args.check:
        check(); return
    words,_,_=assembler.assemble((ROOT/'sim/ldi_add.asm').read_text(encoding='utf-8'))
    put(ROOT/'sim/ldi_add.hex',''.join(f'{w:04X}\n' for w in words+[0]*(512-len(words))))
    with repository_path(ROOT) as root:
        for name in ('ldi_add','compare_loop'):
            path,_=capture(root,'tb_dsd8_top',Path('sim')/(name+'.hex'))
            dest=WAVES/(CAPTURES[name][2]+'.vcd.gz')
            raw=(root/path).read_bytes()
            old=gzip.decompress(dest.read_bytes()) if dest.exists() else b''
            if not old or old.partition(b'$end')[2]!=raw.partition(b'$end')[2]:
                dest.write_bytes(gzip.compress(raw,mtime=0))
            put(DATA/(name+'-capture.log'),(root/path.with_suffix('.log')).read_text())
    record=computed(); dump(DATA/'clock-level.json',record)
    put(DATA/'clock-cycles.md',cycle_markdown(record))
    for spec,file,archive in ((ADD_VIEW,'viva-add.svg','viva-add'),
                              (CONCURRENT_VIEW,'concurrent-pwm.svg','tb_dsd8_interrupt_top')):
        put(WAVES/file,render(VCD(WAVES/(archive+'.vcd.gz')),spec))
    check()
    print(json.dumps(record['concurrent_pwm'],indent=2))


if __name__=='__main__':
    main()
