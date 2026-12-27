#!/usr/bin/env python3
"""Render HTML lab tables from checked-in measurements; no browser API/server needed."""
from html import escape as e
import json
import re
import sys
import textwrap

from build_evidence import DATA, ROOT, WAVES, put, require
from module_notes import NOTES
from vcd import VCD
from wave_views import VIEWS, scope

DOC=ROOT/'docs'
NAV='<nav aria-label="Report"><a class="brand" href="index.html">TrySync <b>/</b> DSD-8</a><div><a href="modules.html">RTL atlas</a><a href="execution.html">Execution</a><a href="cycles.html">Clock edges</a><a href="index.html#addons">Peripherals</a><a href="results.html">Lab results</a><a href="index.html#team">Team</a></div></nav>'


def page(title,kicker,intro,body):
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | TrySync DSD-8</title><link rel="stylesheet" href="assets/report.css"></head>
<body><a class="skip" href="#main">Skip to content</a>{NAV}<main id="main" class="wrap"><p class="note"><b>Current compliance:</b> <a href="compliance.html">4-Dec standard I/O, serial Hi!, reports and fresh measurements</a>. Earlier captures and the 58-case ledger on these original notebook pages are dated 3-Dec history; current baseline is 62 cases. Original screenshots remain authentic.</p><header class="pagehead"><p class="eyebrow">{kicker}</p><h1>{title}</h1><p class="lead">{intro}</p></header>{body}</main><footer>TrySync / Digital System Design · <a href="index.html">Report home</a> · <a href="FINAL_SPEC_COMPLIANCE_MATRIX.md">Original-specification compliance</a></footer></body></html>
'''


def table(headers,rows):
    return '<div class="scroll" tabindex="0"><table><thead><tr>'+''.join('<th>'+v+'</th>' for v in headers)+'</tr></thead><tbody>\n'+''.join(
        '<tr>'+''.join('<td>'+str(v)+'</td>' for v in row)+'</tr>\n' for row in rows)+'</tbody></table></div>'


def fig(key,caption=''):
    s=VIEWS[key]; f='assets/waveforms/'+key+'.svg'; gz='assets/waveforms/'+s['capture']+'.vcd.gz'
    return f'<figure><a href="{f}"><img loading="lazy" src="{f}" alt="{e(s["title"])}"></a><figcaption>{caption} <a href="{gz}">Original VCD (.gz)</a></figcaption></figure>'


def modules():
    body='<div class="jump">'+''.join(f'<a href="#{k}">{k}</a>' for k in NOTES)+'</div>'
    for i,(name,note) in enumerate(NOTES.items(),1):
        purpose,timing,path,limit,bench,cut,marker,count,expect,ns,probe,val=note
        src=(ROOT/'rtl'/(name+'.v')).read_text(encoding='utf-8'); lines=src.splitlines(); at=next(i for i,l in enumerate(lines) if marker in l)
        snippet=e(textwrap.dedent('\n'.join(lines[at:at+count])))
        ports=re.findall(r'^\s*(input|output)\s+(?:reg|wire)\s+(\[[^]]+\])?\s*(\w+)',src.split('endmodule')[0],re.M)
        pins=[' · '.join('<code>'+n+w+'</code>' for dr,w,n in ports if dr==direction) for direction in ('input','output')]
        cap=VIEWS[cut]['capture']; v=VCD(WAVES/(cap+'.vcd.gz')); observed=v.number(scope(cap)+'.'+probe,round(ns*1000/v.tick_ps)); require(observed==val,name+' sample mismatch')
        body+=f'''<section class="module" id="{name}"><p class="eyebrow">RTL / {i:02} &nbsp; · &nbsp; <a href="../rtl/{name}.v">rtl/{name}.v</a></p><h2>{name}</h2><p class="lead">{purpose}</p>
<div class="pair"><div><h3>State &amp; timing</h3><p>{timing}</p><h3>Connections</h3><p>{path}</p></div><div class="panel"><h3>Inputs</h3><p>{pins[0]}</p><h3>Outputs</h3><p>{pins[1]}</p></div></div>
<pre><code>{snippet}</code></pre><p><b>Bench:</b> <code>{bench}</code>. <b>Expected:</b> {expect} <b>Observed:</b> <code>{probe} = 0x{observed:X}</code> at {ns} ns (settled VCD).</p>
{fig(cut)}<p class="note"><b>Boundary.</b> {limit}</p></section>'''
    body+='''<section class="module" id="pwm_channel"><p class="eyebrow">RTL / submodule · <a href="../rtl/pwm_controller.v">rtl/pwm_controller.v</a></p><h2>pwm_channel</h2><p class="lead">One independent complementary phase engine, instantiated twice by pwm_controller.</p>
<div class="pair"><div><h3>Inputs and outputs</h3><p>Inputs: clk, synchronous active-low rst_n, enable, period[15:0], duty[15:0], deadtime[7:0]. Registered outputs: pwm_high and pwm_low.</p><h3>Internal state</h3><p>phase_count[15:0], deadtime_count[7:0], pending_high, output_active and active_high. Counter wraps at period−1. Comparator requests high for duty≠0 and (duty≥period or phase&lt;duty).</p></div><div><h3>Clock/reset and integration</h3><p>Reset, disable, zero period or zero duty blanks both pins on the sampling edge. A polarity change blanks both pins and counts dead-time before activating the pending side. The two instances share the clock but no phase/state register.</p><h3>Challenge and measured result</h3><p>If the requested side changes while blanking, the pending side and blanking count restart; sufficiently short pulses can disappear. In tb_pwm_demo, B uses P=12,D=5,T=2: actual high=3, low=5 and both-off=4 clocks per period; no observed overlap. CPU-concurrent phase advance and gaps are checked separately.</p></div></div>
<p><a href="../tb/tb_pwm_controller.v">Boundary/live-update bench</a> · <a href="../tb/tb_pwm_demo.v">Two-channel bench</a> · <a href="../tb/tb_pwm_duty_sweep.v">Five-duty bench</a> · <a href="cycles.html#concurrent">Combined CPU/PWM proof</a>.</p>'''+fig('pwm','Both independent phase_count signals and B deadtime_count are present in this genuine RTL view.')+'</section>'
    return page('RTL atlas','01 / Hardware reference','Fourteen RTL source files and fifteen module definitions, from instruction address to output pins. The PWM channel submodule is detailed separately below. Ports and excerpts come from Verilog; every timing figure comes from a retained Icarus dump.',body)


def execution():
    rows=json.loads((DATA/'execution.json').read_text()); results=[]
    for r in rows:
        word=r['ir']; op=word>>12; bits=f'{word:016b}'
        lens= (4,3,1,8) if op in (1,14) else (4,3,3,6) if op in (2,3) else (4,3,9) if op in (12,13) else (4,12) if op==15 else (4,3,3,3,3)
        fields=[]; p=0
        for n in lens: fields.append(bits[p:p+n]); p+=n
        action=[]
        if op in (4,5,11): action.append(f"{r['a']:02X} {'+' if op==4 else '−'} {r['b']:02X} → {r['alu']:02X}; flags_we=1")
        if r['mem_we']: action.append(f"mem_we=1: RAM[{r['mem_addr']:02X}] ← {r['mem_data']:02X}")
        if op==2: action.append(f"RAM[{r['a']:02X}] → WB")
        if r['io']:
            io=r['io']; action.append(f"{io['direction']} port {io['port']:02X}, data {io['data']:02X} @ {io['ns']:g} ns ({'rd' if io['direction']=='IN' else 'wr'} &amp; ready)")
        if r['rf_we']: action.append(f"rf_we=1, wb_sel={r['wb']}: R{r['rf_addr']} ← {r['rf_data']:02X}")
        if op in (12,13): action.append('pc_load=1'+(' (Z=1)' if op==13 else ' (absolute)'))
        if op==15: action.append('pc_en=0; retire HLT, enter state 4')
        results.append([f"<code>{r['pc']:03X}: {word:04X}</code><br>{e(r['asm'])}",f'<code>{" ".join(fields)}</code>',
                        f"{r['fetch_ns']:g} → {r['retire_ns']:g}",'<br>'.join(action),f"{r['flags']:04b} / {r['next_pc']:03X}"])
    body='''<p><a href="evidence/walkthrough.lst">Assembler listing</a> · <a href="evidence/walkthrough.trace">Ten-field DUT trace</a> · <a href="evidence/execution.json">Decoded edge samples (JSON)</a></p>
<h2>Read one row across</h2><p>The fetch edge samples <code>imem_data</code> at the displayed PC into IR and captures the opcode/condition. Decode continuously splits IR; EXECUTE drives an I/O request if needed. WRITEBACK asserts retire and the enables shown below. The retiring edge updates registers, flags, RAM and PC. Bus writes happen on an earlier accepting edge. Times are local to <code>tb_dsd8_top</code>; the table uses pre-edge control/data and the settled next PC.</p>
<div class="panel"><b>4650 = 0100 | 011 | 001 | 010 | 000</b><p>ADD selects R1=05 and R2=03 on the two read ports, and R3 on the write port. At 125 ns ROM[003] is captured; at 135 ns the FSM enters WB (ALU mux input 0). The 145 ns edge commits 08 and ZNCV=0000. Flags are forwarded to the retiring trace before the flag register updates.</p></div>'''
    body+=table(['IMEM[PC] / IR / assembly','Decoder fields [15:0]','Fetch → retire (ns)','Controller and action · hex data','ZNCV / next PC'],results)
    body+='<h2>Three clock-edge demonstrations</h2><p>Each timing view below is rendered directly from the archived Icarus VCD. An instruction uses fetch, execute and commit edges; the time gap between fetch and retirement is not its edge count.</p>'
    body+=fig('ldi','At PC 001, HEX 1205 loads the immediate 05. The register file write occurs on the 85 ns retiring edge.')
    body+=fig('add','At PC 003, HEX 4650 adds R1=05 and R2=03. R3 becomes 08 at the 145 ns commit edge.')
    body+=fig('branch_loop','The eight-word demo adds three ones, decrements R1, compares it with reset-zero R0, and takes BNE twice. The course model and RTL traces both retire 16 instructions and finish with R1=00, R2=03.')
    sweep=json.loads((DATA/'pwm-duty-sweep.json').read_text(encoding='utf-8'))
    body+='<h2 id="pwm-duty">Period 255 duty sweep · dead-time 0</h2><p>These are output-pin counts from five full 255-clock RTL periods. The zero-duty case intentionally holds both complementary outputs low. No analog voltage was measured.</p>'
    body+=table(['Duty count','Approx. duty','High clocks','Low clocks','Both off'],[
        [r['duty'],f"{r['duty_percent']:.1f}%",r['high'],r['low'],r['both_off']]
        for r in sweep['cases']])
    body+='<div class="pair">'
    for i,r in enumerate(sweep['cases']):
        body+=fig(f"pwm-duty-{r['duty']}",f"D={r['duty']}: {r['high']} high, {r['low']} low, {r['both_off']} both-off clocks.")
        if i%2==1 and i<len(sweep['cases'])-1: body+='</div><div class="pair">'
    body+='</div>'
    body+='<p>Two HLT sentinels at 009 and 00D are assembled but never fetched. BEQ consumes the preceding CMP flags; neither branch writes a register. The final PC holds 00F. All 14 retire records match the instructor’s functional model.</p>'
    body+=fig('memory','At 205 ns ST commits 05 to RAM[2A]. LD then selects WB input 1; CMP sets flags without a register write.')
    body+=fig('transfer','Port 40 accepts 05 at 315 ns. IN holds its request until the 385 ns rising edge and retires 05 at 395 ns. The echo busy counter also delays the later LED write.')
    body+='''<h2>Frozen ISA &amp; control table</h2><p>Every opcode is defined. R: op/rd/rs1/rs2/000; I: op/rd/0/imm8; M: op/rd-or-store-source/rs1/000000; J: op/cond/addr9; P: op/register/dir/port8. JMP targets are absolute. MOV expands to OR; NOT uses XOR with a register holding FF. Both aliases consequently set flags.</p>'''
    isa=[('0','NOP','—','none'),('1','LDI','2 imm','RF'),('2','LD','1 RAM','RF'),('3','ST','—','DMEM'),('4 / 5','ADD / SUB','0 ALU','RF, ZNCV'),('6 / 7 / 8','AND / OR / XOR','0 ALU','RF, ZN; C=V=0'),('9 / A','SHL / SHR','0 ALU','RF, ZN, shifted bit → C; V=0'),('B','CMP','—','ZNCV only'),('C','JMP','—','PC load'),('D','Bcc','—','PC load if predicate'),('E, dir=0','IN','3 sampled I/O','read request; RF in WB'),('E, dir=1','OUT','—','write request only'),('F','HLT','—','hold PC; retire once')]
    body+=table(['Opcode','Instruction','WB mux when used','Enabled effect (PC normally advances)'],isa)
    body+='<p>Conditions 000…111: BEQ Z, BNE !Z, BCS C, BCC !C, BMI N, BPL !N, BVS V, BVC !V. SUB/CMP C=1 means unsigned no borrow. Only opcodes 4…B alter flags.</p>'
    return page('An instruction, edge by edge','02 / Execution notebook','Follow an assembled sixteen-word program through the real top-level ROM. Its result makes a round trip through RAM and a stalled echo port before reaching the LEDs.',body)


def results():
    j=json.loads((DATA/'results.json').read_text()); perf=json.loads((DATA/'performance.json').read_text())
    body=f'''<div class="strip"><div><strong>{len(j['unit'])}</strong>bench passes</div><div><strong>{len(j['baseline'])}</strong>trace matches</div><div><strong>{len(j['pipelines'])}</strong>duplicate pipelines</div><div><strong>{j['lint']}</strong>Icarus syntax</div></div>
<p>{j['date']} · {j['system']} / Python {j['python']} / {e(j['compiler'])}. <a href="evidence/results.json">Case ledger</a> · <a href="evidence/regression.log">Console log</a> · <a href="evidence/baseline-traces.zip">40 actual DUT traces</a>.</p>
<h2 id="performance">What costs a clock?</h2><p>The CPU is measured on rising edges from the first FETCH with reset released through the WB edge retiring HLT, inclusive. <b>CPI = execution edges / retired instructions.</b> Three reset edges and post-HLT observation are excluded. Total to HLT includes reset; no five-edge harness drain is charged. Stalls count active read/write requests with ready low at the edge, not all edges in IO_WAIT (the last one can accept). Polling that retires instructions is work, not a bus stall.</p>'''
    body+=table(['Program / source VCD','Total to HLT','Execution','Retired','Stalls','CPI','ROM words /512 (executed)','RAM bytes /256','LED'],[
        [f'<a href="assets/waveforms/{r["capture"]}.vcd.gz">{r["program"]}</a>',r['total_to_halt'],r['execution'],r['retired'],r['stalls'],f"{r['cpi']:.3f}",f"{r['imem_words']} ({r['executed_words']})",r['dmem_bytes'],f"{r['leds']:02X}"] for r in perf])
    body+='<div class="panel"><h3>Execution length · clock edges</h3>'+''.join(f'<div class="barrow"><span>{r["program"]}</span><meter min="0" max="{max(p["execution"] for p in perf)}" value="{r["execution"]}">{r["execution"]}</meter><b>{r["execution"]}</b></div>' for r in perf)+'</div>'
    synthesis=json.loads((DATA/'synthesis/summary.json').read_text(encoding='utf-8'))
    body+='<h2 id="synthesis">Current generic synthesis and netlist checks</h2><p>Yosys 0.71 synthesizes seven tops with zero inferred latch cells. These counts come from actual mapped netlists and stat reports, recursively counting module instances. They are generic bit cells from synth -noabc, not FPGA LUT/BRAM utilization or timing closure. The extended system has a fixed interrupt_smoke ROM image; the serial system uses uart_echo.</p>'
    body+=table(['Synthesized top','Generic cells','Flip-flop bits','Combinational cells','Latch cells','Yosys warnings'],[
        [name,r['counts']['total_cells'],r['counts']['flip_flop_bits'],r['counts']['combinational_cells'],r['counts']['latch_cells'],len(r['warnings'])]
        for name,r in synthesis['tops'].items()])
    body+='<p>Forty synthesized-CPU traces and six netlist benches pass, including the extended smoke at225clocks/LED A5 and independently decoded serial Hi!. These46executions are separate from the62-case current RTL baseline. Actual synthesis exposed a ROM initialization defect; both original failures remain retained. <a href="SYNTHESIS.md">Exact flow and diagnosis</a> · <a href="evidence/synthesis/summary.json">Source hashes and complete logs</a>.</p><figure><a href="assets/synthesis/dsd8_interrupt_top.svg"><img loading="lazy" src="assets/synthesis/dsd8_interrupt_top.svg" alt="Module-instance hierarchy from the current generic synthesized extended system"></a><figcaption>Edges denote containment, not signal routing. Counts come from the mapped netlist.</figcaption></figure><figure><a href="assets/synthesis/system-gate.svg"><img loading="lazy" src="assets/synthesis/system-gate.svg" alt="Real post-synthesis system simulation showing program-counter progression and complementary PWM"></a><figcaption><a href="evidence/synthesis/system-gate.vcd.gz">Current generic-netlist simulation VCD</a>; zero-delay functional simulation.</figcaption></figure>'
    body+='''<p>ROM utilization counts assembled words, including NOPs and skipped sentinels, before zero padding. RAM utilization counts the union of distinct LD/ST byte addresses; reset clearing does not count. Five baseline profiles use the real dsd8_top and compare every retired record with tools/dsd8sim.py; the extended smoke uses its own integration expectations. <a href="evidence/performance.json">Measurements, monitor lines and final stores</a>.</p>
<p>Sort retires 478 instructions (24 preload instructions plus the 454-instruction sort) and touches eight bytes. Its cost is loop trips and instruction count, not I/O wait. Hoisting loop-invariant loads or reducing redundant comparisons needs a new trace/cycle comparison. T34 loses two cycles to echo; isolate busy by selected port before considering a more complex pipeline. Neither optimization has a measured speedup here.</p>
<h2>Bench results</h2><p>Directed scoreboards isolate module behaviour. The ALU checks 200 systematic corner combinations and 12,000 bounded-random vectors with an independent behavioural model. Operand bins are measured for both ports; the opcode hit count must sum to 12,000. PWM assertions include one full 65,535-clock wrap, non-overlap, dead-time and live updates. <a href="evidence/alu-coverage.txt">Actual opcode and corner counts</a>.</p>'''
    body+=table(['Self-checking bench','Result'],[[r['name'],r['status']] for r in j['unit']]); body+='<h2>Conformance ledger</h2><p>The public starter did not contain all 40 private grader images. These are the <em>repository</em> T01–T40. The collector also reassembles every source and replays the course functional model; uppercase-normalized ten-field traces must agree with both stored gold and RTL. A passing T40 does not validate a UART.</p>'
    body+=table(['Image','Result','Retired','First actual record','Last actual record'],[[r['name'],r['status'],r['retired'],'<code>'+r['first']+'</code>','<code>'+r['last']+'</code>'] for r in j['baseline']])
    body+=table(['Additional assembly → reference → RTL','Result','Same image and trace as'],[[r['name'],r['status'],r['duplicate_of']] for r in j['pipelines']]); body+='''<p>The unique total counts benches plus baseline images. Lint, profiles, screenshots and duplicate pipelines are not extra passing cases. Separately, a public HAQ flags-register bench passed five directed checks and 3000 random cycles against our RTL. <a href="evidence/partner-haq-flags.json">Pinned source hash and actual result</a> · <a href="CROSS_TEAM.md">Scope and reproduction</a>.</p>'''
    return page('Verification & performance','03 / Laboratory record','Case-by-case results and clock-edge measurements from Icarus RTL simulation.',body)


def clock_edges():
    record=json.loads((DATA/'clock-level.json').read_text(encoding='utf-8'))
    body='''<p><a href="CLOCK_LEVEL_ENGINEERING.md">Architecture and step-by-step engineering explanation</a> · <a href="evidence/clock-level.json">Machine measurements and capture hashes</a> · <a href="evidence/clock-cycles.md">Portable clock table</a> · <a href="FINAL_PROJECT_AUDIT.md">Final requirement audit</a></p>
<h2>Exact four-instruction demonstration</h2><pre><code>000: 1205  LDI R1,5
001: 1403  LDI R2,3
002: 4650  ADD R3,R1,R2
003: F000  HLT</code></pre><p>In this standalone run R1 receives 05 at 55 ns, R2 receives 03 at 85 ns, and R3 receives 08 with ZNCV=0000 at 115 ns. HLT retires at 145 ns: 12 active edges, four instructions, CPI=3.00. The older walkthrough includes an initial R0 load and therefore has different timestamps.</p>
<figure><a href="assets/waveforms/viva-add.svg"><img src="assets/waveforms/viva-add.svg" alt="Real ROM, decode, ALU and writeback signals for the exact four-instruction ADD program"></a><figcaption><a href="assets/waveforms/viva-add.vcd.gz">Original standalone VCD</a> · <a href="../sim/ldi_add.asm">ASM</a> · <a href="../sim/ldi_add.hex">HEX</a></figcaption></figure>
<h2 id="concurrent">One capture proves concurrent operation</h2><p>From 1665 to 2175 ns the CPU programs/polls/clears Timer A while PWM A/B continue: 52 active edges, 17 retirements, zero PWM configuration writes. A has successive high rises at 1755/1915/2075 ns (16 clocks); B at 1845/2085 ns (24 clocks). Measured both-off gaps are one and two clocks, respectively. Every phase advance and every output-change timestamp is checked for the stated properties.</p>
<figure><a href="assets/waveforms/concurrent-pwm.svg"><img loading="lazy" src="assets/waveforms/concurrent-pwm.svg" alt="Same integrated RTL capture showing CPU retirement, Timer A polling and independent PWM A and B"></a><figcaption><a href="assets/waveforms/tb_dsd8_interrupt_top.vcd.gz">Original integrated VCD</a>; this displayed cut is 1500–2020 ns. Full measurement window is 1665–2175 ns.</figcaption></figure>
<h2>Every active rising edge</h2><p>Controls, operands, IR and FSM state are sampled before the edge. Arrows, architectural flags and LED values include the settled effects after that edge. On FETCH the instruction shown is ROM[PC]; the old IR and its combinational ALU may still show the preceding instruction. Full before/after IR values are retained in JSON. RF snapshots are reconstructed from real retirement writes and cross-checked against the course model for baseline programs.</p>'''
    for name in ('ldi_add','compare_loop','walkthrough','interrupt_smoke'):
        item=record[name]
        body+=f'<details{ " open" if name=="ldi_add" else ""}><summary>{name}: {item["execution"]} edges / {item["retired"]} instructions = {item["cpi"]:.6f} CPI; {item["stalls"]} stalls</summary>'
        body+=table(['Cycle / ns','PC → next','HEX / assembly','FSM → next','A / B / ALU','Register change','ZNCV','RAM write','I/O and LED'],[
            [f"{r['cycle']} / {r['ns']:g}",f"{r['pc']} → {r['next_pc']}",e(r['ir']+' '+r['asm']),
             r['state']+' → '+r['state_after'],f"{r['a']} / {r['b']} / {r['alu']}",e(r['register_change']),
             e(r['flags']),e(r['memory']),e(r['output']+'; LED='+r['leds'])] for r in item['cycles']])
        body+='</details>'
    return page('Clock edges, not estimates','05 / Measured viva experiments','Exact instruction demonstrations and autonomous PWM while software polls the timer, derived from actual RTL value changes.',body)


def pages():
    return {'modules.html':modules(), 'execution.html':execution(), 'results.html':results(), 'handoff.html':handoff(), 'cycles.html':clock_edges()}


def handoff():
    # These four GFM tables are also the editable GitHub deliverables. Keep
    # one source for the final matrix, credit, bug histories and narration.
    def source_table(file, heading=''):
        src=(DOC/file).read_text(encoding='utf-8')
        if heading: src=src.split(heading,1)[1]
        lines=re.search(r'(?m)^\|[^\n]*(?:\n\|[^\n]*)+',src)[0].splitlines()
        def cells(line):
            values=[]
            for cell in line.strip('|').split('|'):
                value=e(cell.strip()); value=re.sub(r'`([^`]+)`',r'<code>\1</code>',value)
                value=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',value)
                value=re.sub(r'\[([^\]]+)\]\(([^ )]+)\)',r'<a href="\2">\1</a>',value)
                values.append(value)
            return values
        return table(cells(lines[0]),[cells(line) for line in lines[2:]])
    body='<div class="jump"><a href="#delivery-matrix">Delivery matrix</a><a href="#bugs">Debug ledger</a><a href="#team">Team record</a><a href="#recording">Video script</a></div>'
    for anchor,title,file,heading in [('delivery-matrix','Requirement closure','IMPLEMENTATION_AUDIT.md','## Delivery matrix'),
        ('bugs','What failed and how we know','BUG_HISTORY.md',''),('team','Confirmed contributions','TEAM.md',''),
        ('recording','Demonstration video record and proposed script','VIDEO.md','')]:
        body+=f'<section id="{anchor}"><h2>{title}</h2><p><a href="{file}">Editable source and supporting notes</a></p>'
        if anchor=='delivery-matrix':
            body+='<p class="note">The linked audit matrix is a 1-Dec historical snapshot. The supplied <a href="https://youtu.be/VkzEDX9iVrg">13:41 video</a> has public title/author metadata checked on 27-Dec; signed-out playback and technical-content review remain pending.</p>'
        body+=source_table(file,heading)+'</section>'
    body+='<p class="note">Video playback/content review and member reflections await team sign-off. A public HAQ flags-register bench now has a <a href="evidence/partner-haq-flags.json">separately archived PASS</a>; reciprocal partner design review remains open. <a href="FINAL_PROJECT_AUDIT.md">Current complete delivery audit</a> · <a href="PUBLICATION.md">Instructor publication status</a>.</p>'
    return page('Defence & handoff','04 / Review packet','A checklist an examiner can inspect and the team can update after the simulation work.',body)


if __name__=='__main__':
    for name,html in pages().items():
        if '--check' in sys.argv:
            require((DOC/name).read_text(encoding='utf-8')==html,name+' out of date')
        else: put(DOC/name,html)
