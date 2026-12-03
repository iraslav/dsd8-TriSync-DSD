"""Presentation cuts: names are real testbench-relative paths; times are ns."""
from bisect import bisect_right
from html import escape


def view(capture, title, start, end, signals):
    return dict(capture=capture, title=title, start_ns=start, end_ns=end, signals=signals.split())


TOP = 'tb_dsd8_top'
EXT = 'tb_dsd8_interrupt_top'
PWM = 'tb_pwm_demo'
TIMER = 'tb_interrupt_controller'
VIEWS = {
    'fetch': view('tb_dsd8_T36','Multiply · reset, fetch and first register writes',0,115,
        'clk rst_n imem_addr imem_data u_cpu.instr_reg u_cpu.dec_opcode u_cpu.u_ctrl.state retire retire_rf_we retire_rf_addr retire_rf_data'),
    'ldi': view(TOP,'Walkthrough · LDI R1,5 fetch and writeback',55,95,
        'clk rst_n dut.imem_addr dut.u_cpu.instr_reg dut.u_cpu.u_ctrl.state dut.u_cpu.rf_we_w dut.cpu_retire_rf_we dut.cpu_retire_rf_addr dut.cpu_retire_rf_data dut.cpu_retire'),
    'add': view(TOP,'Walkthrough · ADD R3,R1,R2 writeback',115,155,
        'clk rst_n dut.imem_addr dut.u_cpu.instr_reg dut.u_cpu.u_ctrl.state dut.u_cpu.rf_rd1 dut.u_cpu.rf_rd2 dut.u_cpu.alu_result dut.cpu_retire_rf_we dut.cpu_retire_rf_addr dut.cpu_retire_rf_data dut.cpu_retire_flags dut.cpu_retire'),
    'branch_loop': view('tb_dsd8_compare_loop','CMP/BNE loop · count down and accumulate',15,545,
        'clk rst_n imem_addr u_cpu.instr_reg u_cpu.u_ctrl.state retire retire_pc retire_ir retire_rf_we retire_rf_addr retire_rf_data retire_flags u_cpu.pc_reg'),
    'memory': view(TOP,'Walkthrough · subtract, store, load, compare',145,275,
        'clk rst_n dut.imem_addr dut.u_cpu.instr_reg dut.u_cpu.u_ctrl.state dut.u_cpu.wb_sel dut.u_cpu.rf_rd1 dut.u_cpu.rf_rd2 dut.u_cpu.dmem_rdata dut.cpu_retire_mem_we dut.cpu_retire_rf_we dut.cpu_retire_rf_data dut.cpu_retire_flags dut.cpu_retire'),
    'transfer': view(TOP,'Walkthrough · delayed echo read and writeback',295,405,
        'clk rst_n dut.imem_addr dut.u_cpu.instr_reg dut.u_cpu.u_ctrl.state dut.io_port dut.io_wdata dut.io_wr dut.io_rd dut.io_ready dut.u_cpu.io_sample dut.cpu_retire_rf_data dut.cpu_retire'),
    'halt': view(TOP,'Baseline top · result on LEDs and final retirement',405,540,
        'clk rst_n dut.imem_addr dut.imem_data dut.u_cpu.instr_reg dut.u_cpu.u_ctrl.state dut.io_wr dut.io_ready leds dut.cpu_retire halted'),
    'pwm': view(PWM,'Two channels · same clock, independent phase and blanking',125,385,
        'clk rst_n dut.enable_a dut.u_pwm_a.phase_count pwm_a_high pwm_a_low dut.u_pwm_b.phase_count dut.u_pwm_b.deadtime_count pwm_b_high pwm_b_low'),
    'disable': view(PWM,'Disable · register write precedes channel shutdown',565,636,
        'clk rst_n io_wr io_port io_wdata dut.enable_a dut.enable_b pwm_a_high pwm_a_low pwm_b_high pwm_b_low'),
    'live': view('tb_pwm_controller','Live writes · phase recovery and new duty sample',955,1125,
        'clk rst_n io_wr io_port io_wdata dut.enable_a dut.period_a dut.duty_a dut.u_pwm_a.phase_count pwm_a_high pwm_a_low'),
    'configure': view(EXT,'Software enables PWM, then samples the period register',550,740,
        'clk rst_n dut.u_cpu.instr_reg dut.io_wr dut.io_rd dut.io_ready dut.io_port dut.io_wdata dut.io_rdata dut.u_pwm_controller.enable_a pwm_a_high pwm_b_high dut.u_cpu.retire'),
    'poll': view(EXT,'Timer A · match, status sample and polling loop',1800,2015,
        'clk rst_n dut.u_interrupt_controller.timer_a_enable dut.u_interrupt_controller.timer_a_count dut.u_interrupt_controller.timer_a_irq dut.io_rd dut.io_port dut.io_rdata dut.u_cpu.io_sample dut.u_cpu.instr_reg dut.u_cpu.pc_load_w'),
    'timers': view(TIMER,'Timer unit · up-match, W1C and B countdown',55,210,
        'clk rst_n io_wr io_port dut.timer_a_threshold dut.timer_a_count dut.timer_b_threshold dut.timer_b_count dut.timer_a_irq dut.timer_b_irq dut.irq_any_pending dut.irq_source'),
    'priority': view(TIMER,'Four sticky sources · fixed priority as software clears',400,487,
        'clk rst_n io_wr io_port io_wdata dut.timer_a_irq dut.timer_b_irq dut.event_irq dut.manual_irq dut.irq_any_pending dut.irq_source'),
    'pc': view('tb_prog_counter','PC · enable, branch load and wrap',20,96,'clk rst_n pc_en pc_load branch_addr pc'),
    'rom': view('tb_instr_memory','ROM · addresses change without a clock edge',0,20,'clk addr data'),
    'decode': view('tb_instr_decoder','Decoder · overlapping register, branch and port fields',0,7,'instr opcode rd rs1 rs2 addr9 imm8 cond port io_dir'),
    'control': view('tb_control_unit','Controller · quiet fetch, execute, committing WB',0,175,'clk rst_n opcode dut.opcode_r dut.state pc_en pc_load rf_we flags_we retire'),
    'rf': view('tb_register_file','Register file · two reads and a same-address write',110,146,'clk rst_n we wa wd ra1 rd1 ra2 rd2'),
    'alu': view('tb_alu','Combinational ALU · carry, overflow and borrow',0,14,'op a b dut.adder_sum result flag_z flag_n flag_c flag_v'),
    'flags': view('tb_flags_reg','Flags · hold and capture ZNCV',0,56,'clk rst_n flags_we flags_in flags_out'),
    'ram': view('tb_data_memory','RAM · addressed synchronous byte writes',275,365,'clk rst_n we addr wdata rdata'),
    'io': view('tb_io_bus','I/O bus · switch/button reads and latched LED write',0,42,'clk rst_n io_port io_rd io_wr io_ready io_rdata io_wdata leds'),
    'response': view('tb_cpu_handshake','CPU · data valid only at acknowledge',20,110,'clk rst_n pc rd ready response dut.io_sample wb_data retire'),
    'pwm-duty-0': view('tb_pwm_duty_sweep','PWM duty sweep · period 255, duty 0',116,2656,
        'clk dut.enable_a dut.period_a dut.duty_a pwm_a_high pwm_a_low'),
    'pwm-duty-64': view('tb_pwm_duty_sweep','PWM duty sweep · period 255, duty 64',2746,5286,
        'clk dut.enable_a dut.period_a dut.duty_a pwm_a_high pwm_a_low'),
    'pwm-duty-128': view('tb_pwm_duty_sweep','PWM duty sweep · period 255, duty 128',5376,7916,
        'clk dut.enable_a dut.period_a dut.duty_a pwm_a_high pwm_a_low'),
    'pwm-duty-191': view('tb_pwm_duty_sweep','PWM duty sweep · period 255, duty 191',8006,10546,
        'clk dut.enable_a dut.period_a dut.duty_a pwm_a_high pwm_a_low'),
    'pwm-duty-255': view('tb_pwm_duty_sweep','PWM duty sweep · period 255, duty 255',10636,13176,
        'clk dut.enable_a dut.period_a dut.duty_a pwm_a_high pwm_a_low'),
}


def scope(capture):
    return 'tb_dsd8' if capture.startswith('tb_dsd8_T') or capture == 'tb_dsd8_compare_loop' else capture


CURATED = {'DSD8_Demo_ALU':'alu', 'DSD8_Demo_CPU_T36':'fetch',
           'DSD8_Demo_Polling_Integration':'poll','DSD8_Demo_Timer_Controller':'timers',
           'PWM_Basic':'pwm','PWM_Two_Channel':'pwm','PWM_Complementary_Deadtime':'disable',
           'PWM_CPU_Configuration':'configure'}


def layout(name, v):
    cut = VIEWS[CURATED[name]]; cap=cut['capture']; base=scope(cap)+'.'
    signals = cut['signals']
    if name=='PWM_Basic':
        signals='clk rst_n dut.enable_a dut.period_a dut.duty_a dut.u_pwm_a.phase_count pwm_a_high pwm_a_low'.split()
    if name=='PWM_Complementary_Deadtime':
        signals='clk rst_n dut.enable_b dut.period_b dut.duty_b dut.deadtime_b dut.u_pwm_b.phase_count dut.u_pwm_b.desired_high dut.u_pwm_b.deadtime_count pwm_b_high pwm_b_low'.split()
    return '\n'.join([f'[dumpfile] "sim/waves/{cap}.vcd"','[size] 1230 650','[timestart] 0','@22',
                      *[base+s+v.signals[base+s][2] for s in signals]])+'\n'


def render(vcd, spec):
    """Pure function: every corner is a value-change timestamp from the VCD."""
    start, end = [round(spec[k]*1000/vcd.tick_ps) for k in ('start_ns','end_ns')]
    if not 0 <= start < end <= vcd.end:
        raise ValueError(f'Window outside {spec["capture"]}: {spec["end_ns"]} > {vcd.ns(vcd.end)}?')
    signals = spec['signals']; left, width, row = 235, 945, 31
    height = 108 + row*len(signals)
    x = lambda t: left + (t-start)*width/(end-start)
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 {height}" role="img">',
           f'<title>{escape(spec["title"])}</title>',
           '<style>text{font:14px monospace;fill:#eff7fb}.bus{font-size:12px;fill:#abf3d9}.note{font-size:12px;fill:#a3c0cd}</style>',
           '<rect width="100%" height="100%" rx="8" fill="#102732"/>',
           f'<text x="18" y="25">{escape(spec["title"])}</text>',
            f'<text class="note" x="18" y="48">VCD-derived · {escape(spec.get("display_source", spec["capture"]+".vcd"))} · buses in hex · x = unknown · time in ns</text>']
    for i in range(6):
        tick = start+(end-start)*i/5; xpos = x(tick)
        svg += [f'<path d="M{xpos:.2f} 75V{height-12}" stroke="#33515f"/>',
                f'<text class="note" x="{xpos:.2f}" y="70" text-anchor="middle">{vcd.ns(tick):g}</text>']
    for i, name in enumerate(signals):
        full = scope(spec['capture'])+'.'+name
        bits = vcd.signals[full][1]; ts, vals = vcd.events(full)
        a,b = bisect_right(ts,start),bisect_right(ts,end-1)
        changes = [(start,vcd.value(full,start)), *zip(ts[a:b],vals[a:b])]
        mid = 94 + i*row
        label = name.split('.')[-1]
        if name.endswith('.phase_count'): label = name.split('.')[-2][-1].upper()+'.phase_count'
        svg.append(f'<g><title>{escape(full)}</title><text x="18" y="{mid+4}">{label}{vcd.signals[full][2]}</text>')
        for j,(t,val) in enumerate(changes):
            lo = x(t); hi = x(changes[j+1][0] if j+1 < len(changes) else end)
            unknown = 'x' in val or 'z' in val
            color = '#e8a76e' if unknown else '#73e0bf'
            if bits == 1 and not unknown:
                y = mid+7 if val == '0' else mid-7
                d = f'M{lo:.2f} {y}H{hi:.2f}'
                if j and changes[j-1][1] in ('0','1') and val != changes[j-1][1]: d += f'M{lo:.2f} {mid-7}v14'
                svg.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2"/>')
            else:
                k = min(4,(hi-lo)/3)
                pts = f'{lo:.2f},{mid} {lo+k:.2f},{mid-9} {hi-k:.2f},{mid-9} {hi:.2f},{mid} {hi-k:.2f},{mid+9} {lo+k:.2f},{mid+9}'
                label = val if unknown else f'{int(val,2):0{(bits+3)//4}X}'
                svg.append(f'<polygon points="{pts}" stroke="{color}" fill="#193c49"><title>{vcd.ns(t):g} ns: {label}</title></polygon>')
                if hi-lo > 8*len(label)+6:
                    svg.append(f'<text class="bus" x="{(hi+lo)/2:.2f}" y="{mid+4}" text-anchor="middle">{label}</text>')
        svg.append('</g>')
    return '\n'.join(svg+['</svg>',''])
