#!/usr/bin/env python3
"""Compose editable 20-chapter report from real fresh records and authored analysis.

All dynamic tables/excerpts derive from actual current files. This authoring
script emits Markdown; build_engineering_report.py renders/audits the result.
"""
import json
from pathlib import Path
import re
import subprocess

ROOT=Path(__file__).resolve().parent.parent
DATA=ROOT/'docs/evidence/final-session'
PAGES=[];FIGURES=[];TABLES=[];COUNTS={};CHAPTERS=[]
TABLE_CAPTIONS={
    (2,1):'Recorded team roles and confirmation status',
    (3,1):'Development tools and evidence limitations',
    (4,1):'As-built processor and programmer model',
    (5,1):'Frozen instruction-set summary',
    (5,2):'Branch-condition encoding',
    (5,3):'Assembler source and emitted instruction words',
    (6,1):'Per-edge LDI and ADD execution',
    (6,2):'Per-edge compare and branch execution',
    (6,3):'Per-edge RAM and delayed-I/O execution',
    (8,1):'PWM register map and programmed values',
    (8,2):'CPU issue, acceptance and retirement edges',
    (8,3):'Integrated PWM output widths measured from the VCD',
    (8,4):'Period-255 duty sweep measurements',
    (9,1):'Standard and optional I/O port contracts',
    (10,1):'Progressive integration checkpoints',
    (11,1):'Verification oracles and scope',
    (14,1):'Measured processor execution performance',
    (14,2):'Generic synthesis resources, not FPGA utilization',
    (15,1):'Observed defects and verified corrections',
    (16,1):'Demonstration programs and measured results',
    (17,1):'Verification conclusions and evidence limits',
    (20,1):'Primary project and technical sources',
    (20,2):'Human confirmation and assessment status',
}


def page(text):PAGES.append(text.strip())
def write_text(path,text):path.write_text(text,encoding='utf-8',newline='\n')
def chapter(n,title,text):
    CHAPTERS.append((n,title,len(PAGES)+1));page(f'## {n}. {title}\n\n'+text)
def table(headers,rows):return '\n'.join(['| '+' | '.join(headers)+' |','| '+' | '.join(['---']*len(headers))+' |',*['| '+' | '.join(map(str,r))+' |' for r in rows]])


def caption_tables(text):
    lines=text.splitlines(); output=[]; in_code=False; chapter_number=None; counts={}; records=[]; i=0
    while i<len(lines):
        line=lines[i]
        if line.startswith('```'):
            in_code=not in_code
            output.append(line); i+=1; continue
        if not in_code:
            match=re.match(r'^## (\d+)\. ',line)
            if match: chapter_number=int(match.group(1))
            if line.startswith('|'):
                block=[]
                while i<len(lines) and lines[i].startswith('|'):
                    block.append(lines[i]); i+=1
                if chapter_number is not None:
                    counts[chapter_number]=counts.get(chapter_number,0)+1
                    number=(chapter_number,counts[chapter_number])
                    title=TABLE_CAPTIONS[number]
                    label=f'{number[0]}.{number[1]}'
                    output.append(f'**Table {label} — {title}.**')
                    records.append(dict(number=label,title=title))
                output.extend(block)
                continue
        output.append(line); i+=1
    expected=set(TABLE_CAPTIONS)
    observed={(int(r['number'].split('.')[0]),int(r['number'].split('.')[1])) for r in records}
    assert expected==observed, f'Report table captions do not match table blocks: missing {expected-observed}, extra {observed-expected}'
    TABLES.extend(records)
    return '\n'.join(output)
def excerpt(file,start,end):
    path=ROOT/file
    lines=path.read_text(encoding='utf-8').splitlines()
    kind='Assembly' if path.suffix.lower()=='.asm' else 'Verilog'
    fence='asm' if path.suffix.lower()=='.asm' else 'verilog'
    return f'**{kind} source:** [{file}, lines {start}–{end}](../{file}#L{start}).\n\n```{fence}\n'+'\n'.join(f'{i}: {lines[i-1]}'.rstrip() for i in range(start,end+1))+'\n```'
def fig(ch,key,title,explanation,kind='wave'):
    explanation=explanation[:1].upper()+explanation[1:]
    COUNTS[ch]=COUNTS.get(ch,0)+1;num=f'{ch}.{COUNTS[ch]}'
    if kind=='wave':
        path=f'docs/assets/screenshots/{key}-detail.png';row=WAVES['waveforms'][key];source=f'[{row["testbench"]}](../{row["testbench"]}) · [actual VCD](../{row["source"]}) · [run/signals/hashes](../docs/assets/screenshots/manifest.json)'
    elif kind=='schematic':
        path=f'docs/assets/schematics/print/{key}-detail.png';row=SCHEM['targets'][key];source=f'Yosys {key}: [full signal-connected SVG](../docs/assets/schematics/{key}.svg) · [actual DOT](../{row["dot"]}) · [JSON](../{row["source_json"]}) · [executed script](../{row["script"]}) · [log](../{row["log"]}) · [exact crop provenance](../docs/assets/schematics/print/manifest.json)'
        title={'dsd8_cpu':'Yosys CPU: ALU instance and real ports','alu':'Yosys ALU: shared-arithmetic operator detail','register_file':'Yosys RF: asynchronous memory-read port detail','pwm_controller':'Yosys PWM: channel-A instance detail','uart':'Yosys UART: TX-busy net detail'}[key]
        explanation={'dsd8_cpu':'the enlarged actual u_alu instance exposes its operand, result and flag ports; the full connected graph is linked below','alu':'the enlarged $add region is taken directly from Yosys output, with surrounding original connections retained','register_file':'the actual $memrd operator exposes address/data ports; the full RF graph contains both read paths and write/reset logic','pwm_controller':'this exact crop enlarges u_pwm_a and its ports; the full controller graph contains the second independent channel as well','uart':'the actual tx_busy output and neighboring signal geometry are enlarged; the full vector retains TX/RX/mailbox logic'}[key]
    elif kind=='dashboard':
        path=f'dashboard/screenshots/{key}.png';source='[actual browser URL/state/source hashes](../dashboard/screenshots/manifest.json) · [dashboard source and launch](../dashboard/README.md)'
    elif kind=='concept':
        path=key;source='[author-drawn conventional digital model](../docs/assets/engineering/pwm-model.svg) · [implemented RTL for comparison](../rtl/pwm_controller.v) · [diagram source/hash provenance](../docs/assets/engineering/manifest.json); explanatory only, not simulation evidence'
    elif kind=='measured':
        path=VISUAL['graphs'][key+'.svg']['file']
        source='[measured source files, values and hashes](../docs/evidence/visual-evidence.json)'
        if key=='yosys-generic-resources':
            source='[Yosys summary](../docs/evidence/synthesis/summary.json) · '+source
    else:
        path=key;source='[source-derived architecture and diagram provenance](../docs/assets/engineering/manifest.json) · [RTL](../rtl/dsd8_cpu.v)'
    FIGURES.append(dict(number=num,title=title,file=path,source=source,kind=kind))
    return f'As shown in Figure {num}, {explanation}.\n\n![{title}](../{path})\n\n**Figure {num} — {title}.** {explanation}.\n\n**Source:** {source}.\n\n'
def figure_pair(first,second):
    return '<!-- figure-pair:start -->\n'+first+'<!-- figure-pair:second -->\n'+second+'<!-- figure-pair:end -->'
def cycles(name,select=None):
    rows=CLOCK[name]['cycles'];rows=rows if select is None else [r for r in rows if select(r)]
    return table(['Clock / ns','PC / HEX','FSM','Register / flags','Memory or I/O','Observed result'],[
        [f'{r["cycle"]} / {r["ns"]:g}',r['pc']+' / '+r['ir'],r['state'],r['register_change']+'; '+r['flags'],r['memory'] if r['memory']!='-' else r['output'],('commit → '+r['next_pc']) if r['retire'] else ('→ '+r['state_after'])] for r in rows])
def module(title,file,start,end,description,bench,wave):
    return f'### {title}\n\n{description}\n\n'+excerpt('rtl/'+file,start,end)+f'\n\n**Check:** [{bench}](../tb/{bench}.v). '+fig(7,wave,title+' hardware behavior',description.split('. ')[-1].rstrip('.'))


def compose():
    global CLOCK,WAVES,SCHEM,VISUAL
    read=lambda path:path.read_text(encoding='utf-8')
    CLOCK=json.loads(read(DATA/'clock-level.json'));WAVES=json.loads(read(ROOT/'docs/assets/screenshots/manifest.json'));SCHEM=json.loads(read(ROOT/'docs/assets/schematics/manifest.json'));VISUAL=json.loads(read(ROOT/'docs/evidence/visual-evidence.json'));M=json.loads(read(DATA/'measurements.json'))
    page('''# TriSync DSD-8

## Final engineering project report

**Sukkur IBA University, Pakistan**

**Digital System Design**

Abdul Wasia — Department of Computer Systems Engineering — Group Leader

Farooq Ahmed — Department of Computer Systems Engineering

Muhammad Zuhaib — Department of Electrical Engineering

Documentation edition: **28 December 2026**; evidence capture dates are retained in the source records.

| Submission field | Actual record |
| --- | --- |
| Section and instructor | To be confirmed by team |
| Publication | [Team repository](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD); [instructor review](https://github.com/iraslav/dsd8-TriSync-DSD/pull/5) is separate |
| Scope | RTL simulation, generic synthesis and functional netlist simulation |
| Editable source | doc/ENGINEERING_REPORT.md |
| Browser edition | [Engineering website](../docs/engineering.html) |
| Dashboard | [Launch and engine distinctions](../dashboard/README.md) |

### Abstract

DSD-8 is an eight-bit Harvard processor with sixteen-bit instructions, a nine-bit program counter, eight writable byte registers and 256 bytes of RAM. The report's central demonstration follows `sim/interrupt_smoke.asm` from unchanged ISA words through CPU `OUT` transactions, PWM register readback, both independent output pairs and concurrent timer polling.

The demonstration is set against a conventional counter/comparator PWM model and the actual RTL's registered dead-time interlock. Edge tables, raw VCD transitions, measured widths, a register map, and source excerpts make the path reproducible rather than illustrative.

The project retains 62 unique baseline passes, 40 overlapping public bounded runs and 46 functional mapped-netlist executions. No physical FPGA, private grade, invented team ownership, verified video content or defence is claimed. Those limits are part of the result, not omitted evidence.''')
    page('''## Report contents

Chapter pages are updated from the actual rendered PDF bookmarks by the renderer. The teaching order puts architecture and ISA before timing, modules and PWM.

<!-- contents:start -->
CONTENTS
<!-- contents:end -->

### Figure conventions

Figures use chapter-local numbering. Each is introduced, explained and linked to its source. GTKWave GUI captures are distinct from VCD-derived plots, source-derived explanations, Yosys signal graphs and dashboard replay screenshots. Figures are registered in Appendix A and in the machine-readable figure inventory.

### Evidence authority

The original specification and kickoff define the course contract [R1–R2]. RTL, testbenches and unchanged course reference tools establish implementation/checking [R3]. Fresh command logs and VCD measurements support this edition [R4]. Retained mapped netlists, fresh functional reruns and new Yosys DOT/JSON outputs provide synthesis evidence [R5]. Human contribution and publication records remain explicitly qualified [R6].''')
    page('''### List of Figures

<!-- figure-list:start -->
<!-- figure-list:end -->''')
    page('''### List of Tables

<!-- table-list:start -->
<!-- table-list:end -->''')
    chapter(1,'Introduction','''Digital systems combine state-holding elements with combinational functions. A microprocessor makes that combination programmable: a binary instruction selects operands and actions, while clocked control determines when results become architectural state. DSD-8 is small enough to inspect at each edge but rich enough to demonstrate arithmetic, memory, conditional control and peripheral handshakes.

The course project connects architectural intent to actual Verilog behavior. An assembler's bits must agree with decoder slices; ALU carry conventions must agree with branch software; RAM latency must agree with writeback; and an I/O responder must supply data at the edge the CPU accepts. These interface relationships motivate a layered verification strategy instead of relying on a final LED value alone.

### Motivation and objectives

The objectives are to preserve the frozen sixteen-opcode programmer model; explain every baseline hardware block; verify modules and complete instruction traces; demonstrate RAM, delayed I/O, serial echo and CPU-programmed PWM; and compare synthesized functional behavior with RTL. A reproducible evidence chain is as important as an attractive report.

Academic significance comes from reasoning about state, control, encoding, arithmetic flags and verification oracles. Employer-facing value comes from diagnosable failures, source-backed claims and executable reproduction steps. Neither audience benefits from unsupported hardware statements or inflated test totals.

### Scope and reading sequence

The baseline is a serialized multi-cycle Harvard CPU. Extensions use ordinary port transactions and do not change opcodes. Event handling is polling, not CPU interrupt entry. This report follows introduction/team/objectives/tools/requirements, baseline architecture/ISA/encoding, clock-level execution, modules, PWM/standard I/O, integration/tests/waves, synthesis/performance/bugs/results and limitations.

The deliverable includes digital RTL and functional netlist evidence. The [Artix-7 guide](../docs/ARTIX7_FPGA.md) supplies a Basys 3 pinout and a simulated LED smoke test; Vivado timing and board validation remain pending. The group leader confirmed the contribution and learning summaries on 28 December 2026. Individual signatures, private grading, independent video content review and oral defence require separate confirmation. Chapter 18 lists remaining technical questions.''')
    chapter(2,'Team and Project Planning','''The team members are Abdul Wasia (Group Leader), Farooq Ahmed and Muhammad Zuhaib, all of Sukkur IBA University. The baseline processor was provided by the instructor. The group leader confirmed the responsibilities and learning summaries below on 28 December 2026. Git history records change provenance and AI assistance without establishing exclusive authorship.

'''+table(['Member','Department and role','Confirmed contribution'],[
        ["Abdul Wasia","Department of Computer Systems Engineering — Group Leader","Project coordination, system integration, PWM implementation, verification, engineering documentation, dashboard development and GitHub publication."],
        ["Farooq Ahmed","Department of Computer Systems Engineering","PWM and timer analysis, complementary waveform verification, duty-cycle calculations and peripheral operation."],
        ["Muhammad Zuhaib","Department of Electrical Engineering","Analysis of the instructor-provided processor architecture, instruction execution, datapath, ALU and control FSM."]
    ])+'''

### Individual learning reflections

**Abdul Wasia.** I learned how hardware integration, RTL verification and Yosys synthesis work together. I also developed an understanding of why accurate test accounting and reproducible evidence are essential in engineering.

**Farooq Ahmed.** I learned how counters, comparators and dead-time logic generate complementary PWM signals and prevent output overlap in digital simulation.

**Muhammad Zuhaib.** I learned how assembly instructions travel through the processor's fetch, execute and writeback stages, and how timing diagrams demonstrate correct hardware operation.

The [team record](../docs/TEAM.md) provides role descriptions and supporting evidence. AI-assisted work is acknowledged. Individual signatures and oral-defence completion remain separate confirmation items.

'''+fig(2,'docs/assets/engineering/timeline.svg','Recorded milestone timeline','the points are actual delivered Git milestones; they do not reconstruct labour durations, member allocation or an original Gantt schedule',kind='diagram')+'''

### Dependencies and integration strategy

Decoder/ALU/RF/flags/PC/RAM tests precede core integration. Trace-verified CPU behavior precedes real ROM/bus tests. Peripheral unit contracts precede CPU programming/readback. Serial wires and full-system side effects precede documentation claims. Generic netlist execution follows synthesis, because structural success alone cannot establish correct ROM initialization.

The specification's W11–W16 milestones are relative weeks; absolute planning dates and historical task durations are unrecorded. A genuine Gantt can be completed only from team records. This evidence-backed milestone view is the honest available substitute. Individual signatures and final oral-defence completion remain to be confirmed.''')
    chapter(3,'Tools and Development Platforms','''The local workflow uses Windows, VS Code, Python, Icarus, GTKWave, Git and Yosys. The team repository hosts GitHub Actions and the public site; the instructor review is separate. Recorded command logs and source hashes identify the verification environment.

'''+table(['Tool / status','Licensing and accessibility','Debugging / performance / learning trade-off'],[
        ['Icarus — used','Open-source GPL toolchain; lightweight local install','Event-driven simulation and VCD support; straightforward student benches; not the fastest large-design simulator'],['GTKWave — used','Open-source GPL viewer; local GUI','Hierarchical signals, hex buses and edge inspection; requires meaningful layouts/time windows'],['Yosys — used','Open-source ISC framework; optional YoWASP distribution','Inspectable synthesis passes/JSON/DOT; generic flow is not vendor timing or FPGA mapping'],['Python — used','PSF/open-source; standard library for runners/server','Readable automation, golden tools and evidence measurement; not a hardware execution engine'],['VS Code — environment','Code-OSS MIT; Microsoft distribution has separate product terms','Editing/integration aids; does not itself simulate RTL'],['Git / GitHub — used','Git GPLv2; GitHub hosted service terms','Versioned provenance and CI; Git authorship alone does not prove personal effort'],['OpenCode / AI — used','Harness/provider terms depend on installation','Assists implementation/documentation; outputs require source review and real tests'],['ModelSim / Questa — alternative','Commercial tool, educational editions depend on availability','Rich simulator/debug coverage; licensing/setup heavier; not used for these results'],['Verilator — alternative','Open source LGPL/Artistic options','Fast compiled simulation/style diagnostics; different timing/model workflow; no local Verilator pass claimed'],['EDA Playground — alternative','Hosted service; simulator availability/terms vary','Useful small shared examples; network/session dependence; no campaign here']])+'''

Icarus fits the supplied event-driven benches and golden traces. GTKWave gives direct VCD inspection without a commercial GUI. Yosys makes synthesis transformations and initialized-ROM failures visible. Python minimizes setup and keeps commands reproducible. Alternatives are discussed for trade-offs, not claimed as tools used by students without evidence.

The project's Icarus “lint” is syntax/elaboration, not Verilator -Wall. Fresh Yosys show graphs are rendered with Graphviz WebAssembly from exact emitted DOT. PDF rendering is optional ReportLab/PyMuPDF; it is independent of RTL verification.''')
    chapter(4,'Baseline DSD-8 Architecture','''### System requirements and programmer model

Requirements come from the original specification, especially R1–R25 [R1]. The [clause matrix](../docs/FINAL_SPEC_COMPLIANCE_MATRIX.md) retains interface exceptions instead of claiming unconditional compliance.

The instructor-provided course baseline defines the DSD-8 ISA, required processor contract and reference tools; the RTL preserves that contract. Repository-level project extensions add complementary PWM, event/timer integration and serial-capable wrappers. This scope distinction describes repository features, not individual authorship; see the [team record](../docs/TEAM.md).

'''+table(['Property','As-built contract'],[['Data / instruction / PC','8 / 16 / 9 bits'],['Register file','Eight writable 8-bit registers, including R0'],['Instruction memory','512×16 ROM, word addresses000–1FF'],['Data RAM','256×8 bytes, addresses00–FF'],['I/O','Separate 256-port byte address space, request/ready acceptance'],['Flags','Z,N,C,V; subtraction carry1 means no borrow'],['Controller/reset','FETCH,EXECUTE,IO_WAIT,WRITEBACK,HALTED; synchronous active-low reset']])+'''

'''+fig(4,'docs/assets/engineering/system.svg','Complete system and wrapper boundaries','ROM feeds the CPU instruction input; RAM is inside the core, while standard and optional devices occupy separate port windows',kind='diagram')+'''

PC selects a ROM word. FETCH captures IR and a PC tag. Decoder slices select register operands and immediate/branch fields. The ALU, RAM or accepted I/O byte feeds writeback. Controller enables commit RF/flags/RAM/PC at the correct edge. IN/OUT address ports, not RAM, so address40 has different meanings in the two spaces.

`dsd8_top` combines ROM/CPU/standard I/O. `dsd8_interrupt_top` adds events/PWM. `dsd8_uart_top` exposes real serial pins because the frozen original top has none. These are distinct existing shells, not an asserted all-feature physical board. Nominal instructions consume three active edges; waits add edges without retirement.''')
    chapter(5,'Instruction Set Architecture','''The ISA is explained before any timing figure. Instruction words are16bits; opcode[15:12] selects one of16values. Decoder fields overlap: rd/cond[11:9], rs1[8:6], rs2[5:3], imm8/port[7:0], addr9[8:0], direction[8]. The opcode determines which slices have meaning; reserved bits are emitted as zero by the assembler.

'''+table(['Opcode','Mnemonic / category','Effect'],[['0','NOP','Advance PC; preserve flags'],['1','LDI','imm8→rd; preserve flags'],['2 / 3','LD / ST','RAM[rs1]→rd / rd→RAM[rs1]'],['4 / 5','ADD / SUB','Byte arithmetic result and ZNCV'],['6 / 7 / 8','AND / OR / XOR','Logic result; flags update, C/V clear'],['9 / A','SHL / SHR','Logical shift; shifted bit→C'],['B','CMP','Subtract for flags; no RF write'],['C / D','JMP / Bcc','Absolute addr9; branch condition selects one flag'],['E','IN / OUT','dir0 read,dir1 write; flags preserved'],['F','HLT','Retire once, hold PC, suppress later CPU writes']])+'''

'''+table(['cond','Branch predicate'],[['000 / 001','BEQ Z / BNE not Z'],['010 / 011','BCS C / BCC not C'],['100 / 101','BMI N / BPL not N'],['110 / 111','BVS V / BVC not V']])+'''

C and V are different: SUB/CMP carry denotes no unsigned borrow; signed less-than requires N xor V. CMP cannot be treated as an RF write. R0 is writable, SHR zero-fills, and there is no hardware multiply/call/IRQ. MOV is an assembler convenience expanding to OR and changes flags.

### Actual assembler example

'''+table(['Address','Source from sim/ldi_add.asm','Actual word'],[[f'{i:03X}',s,h] for i,(s,h) in enumerate(zip(['LDI R1,5','LDI R2,3','ADD R3,R1,R2','HLT'],(ROOT/'sim/ldi_add.hex').read_text(encoding='utf-8').split()[:4]))])+'''

`1205=(1<<12)|(1<<9)|05`; `4650=(4<<12)|(3<<9)|(1<<6)|(2<<3)`. The words are checked against the project assembler and fresh VCD fetch records, not typed into a decorative waveform. Assembly source/image links and the frozen reference tools are in Appendix B.''')
    chapter(6,'Clock-Level Instruction Execution','''### 6.1. LDI and ADD: from source to committed state

The exact program is `LDI R1,5; LDI R2,3; ADD R3,R1,R2; HLT`, encoded1205/1403/4650/F000. PC000 selects1205; decoder chooses opcode1,rd1,imm05. FETCH latches IR, EXECUTE advances, and WRITEBACK selects immediate mux2. ADD later selects RF operands05/03, result08 and ZNCV0000. The table contains every active edge, derived from the fresh VCD rather than an idealized three-box sketch.

'''+cycles('ldi_add')+'''

Register state shown is after the edge; FSM is the state sampled before that edge. LDI R1 commits at 55 ns, R2 at 85 ns, ADD R3 at 115 ns, HLT at 145 ns. The nominal three-edge cost gives 12 clocks / 4 retirements = CPI 3. Reset/drain edges are excluded.

'''+fig(6,'add','ADD instruction operand/result/writeback','05 and03 reach the combinational ALU before the115ns edge; only the write-enable/retire edge makes08 architectural state') )
    page('''### 6.2. CMP, conditional branch and loop

The loop loads R1=3,R2=0,R3=1. Each iteration increments R2, decrements R1, compares R1 with reset-zero R0, then executes BNE003. Its actual words at 003–006 are 4498, 5258, B040, D203. CMP's ALU result changes ZNCV but never writes an RF destination. BNE uses Z from that committed comparison and preserves flags.

'''+cycles('compare_loop',lambda r: r['pc'] in ['005','006'])+'''

The three CMP/BNE pairs above include all their FETCH/EXECUTE/WRITEBACK edges. PC loads003 twice and advances007 after the final zero comparison. Final R1=00, R2=03 follows 16 retirements / 48 edges. Flags at compare writeback are forwarded into the retirement record before nonblocking storage updates settle.

'''+fig(6,'branch','CMP/BNE: taken, taken, fall-through','the last two iterations expose the control dependency from comparison flags to pc_load and the final loop exit') )
    page('''### 6.3. RAM, I/O and SLOW_ECHO

Walkthrough ST uses word3800: address from R0=2A and data from rd=R4=05. The205ns edge writes RAM2A. Word2A00 then selects LD R5,[R0] and commits05 at235ns. OpcodeE uses rd as the OUT source and a separate direction bit; RAM and port40 cannot alias.

'''+cycles('walkthrough',lambda r:r['pc'] in ['005','006'] or (r['pc'] in ['00A','00B'] and r['state']!='FETCH'))+'''

Requests are the actual io_rd/io_wr signals. IO_WAIT retains PC/IR and direction/port/data while ready is0. The accepting IN edge captures io_rdata into io_sample; RF writeback occurs later. A read-to-clear responder may change data immediately after acceptance, so live bus data is not valid writeback storage. Current walkthrough totals 45 edges / 14 retirements / 3 stalls, distinct from the historical 47/5 capture.

'''+fig(6,'handshake','Pre-ack delayed I/O acceptance','wait edges perform no architectural write, while the accepted byte is held for later writeback') )
    chapter(7,'CPU Hardware Modules',module('Program counter','prog_counter.v',19,26,'Inputs clk/rst_n,pc_en/pc_load and9-bit target drive the9-bit PC output. Synchronous reset clears PC; enable selects hold versus update, and load selects target versus increment. The unit waveform includes load/hold and1FFwrap','tb_prog_counter','pc')+module('Instruction memory','instr_memory.v',23,28,'Inputs clk compatibility and9-bit address produce a16-bit combinational ROM word. IMAGE initializes512words; there is no CPU write or runtime reset port. The sparse endpoint bench shows data changing without a clock edge','tb_instr_memory','rom'))
    page(module('Instruction decoder','instr_decoder.v',24,30,'The16-bit IR input is sliced into opcode/register/immediate/branch/condition/port fields; combinational logic has no reset state. Overlapping fields are meaningful only under the selected opcode. The waveform checks actual worked encodings','tb_instr_decoder','decode')+module('Register file','register_file.v',25,27,'Two3-bit read selectors produce byte outputs; one wa/wd/we port writes on the edge. Reset clears all eight registers, including writableR0. Before an edge reads show old data; settled outputs show the new stored byte','tb_register_file','rf'))
    page(module('Arithmetic logic unit','alu.v',25,28,'Byte inputs a/b and opcode select a byte result and ZNCV. Combinational defaults prevent inferred state; the shared widened expression handles ADD/SUB/CMP. No clock/reset input is needed. Carry and signed overflow are checked independently','tb_alu','alu')+module('Flags register','flags_reg.v',18,23,'Clock/rst_n,flags_we and4-bit flags_in control ZNCV storage. Reset wins, disabled cycles hold state, and only the eight flag-setting opcode classes assert its enable. The waveform distinguishes hold from capture','tb_flags_reg','flags'))
    page(module('Control unit','control_unit.v',51,56,'Latched opcode/condition, ZNCV and io_ready select state and write enables. Active-low synchronous reset returns FETCH. States0/1/2/3/4 mean FETCH/EXECUTE/IO_WAIT/WRITEBACK/HALTED. Requests persist through wait; HLT retires once','tb_control_unit','control')+module('Data memory','data_memory.v',25,31,'Byte address/wdata and we feed256bytes with combinational rdata. Reset clears every byte; an enabled edge writes only the selected location. This reset extension resolves functional clearing but still needs instructor interface confirmation','tb_data_memory','unit-ram'))
    page('''### CPU integration and I/O bus

The CPU joins PC/IR/decoder/RF/ALU/flags/RAM/control. RF operand2 selects rd for ST/OUT; ordinary ALU operations select rs2. The four-way writeback mux selects ALU,RAM,immediate,accepted-I/O. The exact accepting-data logic below is the regression-protected fix for B05.

'''+excerpt('rtl/dsd8_cpu.v',182,186)+'''

'''+fig(7,'response','CPU accepts volatile input exactly once','the handshake bench suppliesA6 at acceptance andDE later; the accepted byte must survive through writeback')+'''

The bus takes address/write data/requests and returns read data/ready; physical-style inputs/outputs include switches,buttons,LEDs,segments and serial pins. Reset clears its storage and blanks display. Its combinational ready expression is request-qualified; the volatile byte is stored in the CPU rather than requiring every peripheral to hold it longer.

'''+excerpt('rtl/io_bus.v',53,56)+'''

**Checks:** [bus bench](../tb/tb_io_bus.v), [standard bench](../tb/tb_standard_io.v), [top bench](../tb/tb_dsd8_top.v). [Actual bus waveform](../docs/assets/screenshots/io-detail.png) and Chapter6 demonstrate request/response timing.

### Top-level contracts

The core exposes instruction address/data and I/O plus an ordered retirement interface. Baseline/serial/extended wrappers reset synchronously but instantiate different peripherals/pins. A low request gap is not required by the bus. Leaf optional blocks advertise readiness; wrapper selection prevents unrelated leaf data from becoming an acknowledgment. None of the wrappers adds a CPU interrupt pin or changes the ISA.

### State machines and sequential control

The CPU and UART RX have explicit five-state and four-state FSMs. UART TX, PWM phase/dead-time, event timers and SLOW_ECHO use counters, shift registers or flags, not additional enum FSMs. Moore outputs depend on state; Mealy outputs may also depend on inputs. CPU outputs decode state and latched instruction fields, with branch control also using flags.

The eight [source-linked diagrams](../dashboard/analysis.html#moore-mealy) distinguish these controls and document transitions/resets: [Moore/Mealy](../docs/assets/fsm/moore-mealy.svg), [CPU](../docs/assets/fsm/cpu-controller.svg), [UART RX](../docs/assets/fsm/uart-rx.svg), [UART TX](../docs/assets/fsm/uart-tx.svg), [PWM phase](../docs/assets/fsm/pwm-phase.svg), [PWM dead-time](../docs/assets/fsm/pwm-deadtime.svg), [event timers](../docs/assets/fsm/event-timers.svg), and [SLOW_ECHO](../docs/assets/fsm/slow-echo.svg). Synchronous active-low reset returns the CPU to FETCH, resets serial/peripheral outputs and counters, clears event state, and seeds the echo PRNG to 1.''')
    chapter(8,'PWM Add-On: From ISA Instruction to Two Timed Outputs','''The end-to-end question is simple: how does the unchanged DSD-8 execute a short program that configures two independent complementary PWM outputs? The path is visible at each layer: source assembly, checked-in HEX, the `OUT` request/acceptance edge, decoded port registers, the two phase counters, comparator decisions, dead-time blanking and the resulting pins. No new CPU instruction is introduced.

The block diagram below is a conventional explanatory model, not a waveform, synthesis graph or power-stage design. It defines the counter/comparator vocabulary used to explain the measured implementation.

'''+fig(8,'docs/assets/engineering/pwm-model.svg','Conventional counter/comparator PWM model','the explanatory path separates period counting, the duty comparison and complementary break-before-make logic; the following evidence checks the actual implementation rather than assuming the model is the RTL',kind='concept')+'''

### CPU program and configuration

The CPU programs both channels while disabled, then enables them together. These source lines are from the actual integration program. The words are verified against its checked-in HEX: PC001 contains `E161` (`OUT 0x61,R0`), and PC013 contains `ED60` (`OUT 0x60,R6`).

'''+excerpt('sim/interrupt_smoke.asm',5,25)+'''

'''+table(['Port(s)','Field','Programmed value'],[
        ['60','Enable mask: bit0 A, bit1 B','03 (both enabled)'],['61/62','A period, low/high','10 00 = 16 clocks'],['63/64','A duty, low/high','06 00 = 6 clocks'],['65','A dead-time','01 clock'],['66/67','B period, low/high','18 00 = 24 clocks'],['68/69','B duty, low/high','09 00 = 9 clocks'],['6A','B dead-time','02 clocks']])+'''

The eleven-byte readback at RAM F0–FA is `10 00 06 00 01 18 00 09 00 02 03`. It establishes that the CPU can program and read both configurations; it is not, by itself, proof of PWM output timing.

### A bus write is not the same event as instruction retirement

The VCD shows `OUT 0x61,R0` request asserted from 65 ns and accepted at the 75 ns active edge (`io_port=61`, `io_wdata=10`, `io_wr=1`, `io_ready=1` immediately before sampling). That instruction retires at 85 ns. The enable write `OUT 0x60,R6` is similarly accepted at 615 ns and retires at 625 ns. The table records the clock-ledger state at each edge; request acceptance and CPU retirement are distinct events.

'''+cycles('interrupt_smoke',lambda r:r['pc'] in {'001','013'})+'''

The same captured CPU sequence reads all eleven bytes back, stores them in RAM F0–FA and later uses the timer's sticky status while both phase engines continue to run. The table below counts complete output intervals directly from the integrated raw VCD, not from requested duty alone.

'''+table(['Channel','P / D / T (clocks)','Measured high','Measured low','Both off','Period'],[
        ['A','16 / 6 / 1','5 clocks','9 clocks','2 clocks','160 ns'],['B','24 / 9 / 2','7 clocks','13 clocks','4 clocks','240 ns']])+'''

The raw waveform shows A high for 50 ns, low for 90 ns, and both-off gaps of 10 ns at each transition. B is high for 70 ns, low for 130 ns, with 20 ns both-off at each transition. These observations match the corresponding whole-clock counts and the stable-intermediate-duty relation. Source: the [integrated VCD](../docs/evidence/final-session/waves/tb_dsd8_interrupt_top.vcd.gz), independently checked by the documentation validator.

'''+fig(8,'configure','CPU writes enables and reads PWM settings','ordinary OUT writes port 60 with 03 and later IN retrieves configuration while registered PWM outputs run') )
    page('''### 8.1. Counter/comparator, blanking and autonomous operation

The conventional edge-aligned model assumes a stable period P, a counter that advances once per clock and wraps at the period boundary, and a comparator that requests the active side while phase < D. Its ideal single-ended duty fraction is D/P and its frequency is f_clk/P. This mathematical model does not describe analog voltage, a load, a gate driver or switching safety.

The implementation adds registered complementary outputs and a break-before-make interval. A zero period, zero duty or disabled channel holds both outputs low; D≥P requests the high side after startup blanking. When the desired side changes, the controller first drives both pins low, remembers the requested side and waits for the dead-time counter. For stable 0<D<P and T<min(D,P−D), the measured active widths follow high=D−T, low=P−D−T, with two T-clock blank intervals per period.

The RTL's actual desired-side comparison is:

'''+excerpt('rtl/pwm_controller.v',123,124)+'''

The phase counter wraps when it reaches period−1 (source lines142–145); the stateful blanking and output selection follow in lines147–172 of [`pwm_controller.v`](../rtl/pwm_controller.v). In the integrated run, B's P24/D9/T2 setting therefore gives seven high, thirteen low and four both-off clocks, as independently recounted from the raw VCD. Long dead-time can suppress short pulses; live register writes are not atomic.

'''+fig(8,'pwm','Actual complementary dead-time','the real registered B outputs show two both-off gaps; programmed high request 5 becomes active width 3')+'''

The integrated capture has 52 edges / 17 retirements during timer servicing with no PWM writes. A/B retain 16/24-clock periods and 1/2-clock gaps. Live period reductions recover on `phase_count>=period−1`; duty writes affect the next sample. No shadow commit exists. Bench checks cover independent settings, readback, reset/disable, 65535 wrap, live changes and non-overlap.

Non-overlap is a synchronous digital assertion, not an analog gate-driver guarantee. The design has no physical power stage, emergency shutdown characterization or pin measurement. The distinction matters when using PWM terminology associated with real inverters.

For wider engineering context, [R9]–[R11] are authoritative guides for enhanced PWM peripherals. They cover features such as shadowed or buffered updates, trip-zone or break protection, choppers and configurable dead-time generators. Those features are outside this teaching RTL and are not claimed here; these references are background only, not evidence that this implementation has them or meets analog switching margins.''')
    page('''### 8.2. Period255 duty sweep: zero, quarter and half

The selected period is 255 counter clocks, not 256. The bench measures a full settled period per setting with zero dead-time; counter endpoints and actual output counts are checked from the VCD. Requested zero holds both outputs off in this design.

'''+table(['Requested D','Measured high/low/off','High fraction'],[[c['duty'],f'{c["high"]}/{c["low"]}/{c["both_off"]}',f'{100*c["high"]/255:.3f}%'] for c in M['pwm_sweep']['cases']])+'''

'''+fig(8,'pwm-duty-0','P255, D0, T0: zero active output','all 255 observed clocks are both-off, rather than low-side complementary switching')+fig(8,'pwm-duty-64','P255, D64, T0: approximately 25 percent','64 high clocks and 191 low clocks span one 255-clock period')+fig(8,'pwm-duty-128','P255, D128, T0: approximately 50 percent','128 high and 127 low clocks expose the odd-period quantization') )
    page('''### 8.3. Three-quarter and full duty; interpretation

'''+fig(8,'pwm-duty-191','P255, D191, T0: approximately 75 percent','191 high and 64 low clocks give 74.902 percent, not an exact 75 percent fraction')+fig(8,'pwm-duty-255','P255, D255, T0: full high-side request','D≥P produces 255 high clocks and no low/blank clocks in the selected settled interval')+'''

The five GUI screenshots show actual signals; the settled VCD measurements are 0, 25.098, 50.196, 74.902 and 100 percent. These T=0 fractions do not describe nonzero-dead-time operation; the separate P12/D5/T2 and integrated P16/D6/T1, P24/D9/T2 runs verify blanking. Simulation clocks do not establish FPGA frequency. Fresh values and source hashes are in [measurements.json](../docs/evidence/final-session/measurements.json); RTL and benches are unchanged.

### 8.4. Measured sweep and integrated channel intervals

'''+figure_pair(
    fig(8,'pwm-duty-sweep','Measured P255 duty sweep','measured high-time follows all five requested settings, including zero and full-high boundaries',kind='measured'),
    fig(8,'integrated-pwm-periods','Integrated A/B interval counts','VCD-measured high, low and both-off cycles sum to each channel period; complementary pins do not overlap',kind='measured')))
    chapter(9,'Standard I/O Hardware','''### UART transmitter, receiver and CPU integration

UART uses 8N1: idle high, start low, eight LSB-first data bits, stop high. CLKS_PER_BIT sets an integer clock division, minimum 4; no board/baud is assumed. TX loads a 10-bit frame and shifts at bit intervals. Busy writes acknowledge but do not overwrite an active frame. RX uses two synchronization registers, start-center validation, eight samples and a stop check.

'''+excerpt('rtl/uart.v',29,38)+'''

RX states 0/1/2/3 represent idle/start/data/stop. A false start returns idle; invalid stop discards. A one-byte mailbox retains unread data on overrun; a simultaneously consumed/new valid frame keeps the new byte. These are explicit decisions for unspecified framing/overrun behavior, not private grading requirements.

Ports 20W/21R/22R mean TX data, RX mailbox, status. Status bit 0 is TX busy, bit 1 RX valid. An accepting RX read clears valid; empty reads return 00. The CPU io_sample register preserves the byte despite read-clear. The frozen original top ties RX idle; real serial input uses the separate dsd8_uart_top.

'''+fig(9,'uart','Real RX-valid/read-clear/TX-busy sequence','serial H enters the mailbox, is consumed through port 21 and is echoed through 20; the complete decoder observes Hi!')+'''

The unit independently decodes all 256 TX values and loops through real RX. System stimulus 48/69/21 yields exactly 3 frames, 3 RX reads, 60 polls and 246 retirements; watchdog expiry is failure, not success. Digital synchronizers do not establish measured metastability MTBF, physical baud drift or adapter reliability.''')
    page('''### 9.1. Standard decoder, display, timer and echo

'''+table(['Port(hex)','Access','Actual hardware contract'],[['00 / 01 / 02','R / R / W','Switches / five debounced buttons / LED latch'],['10 / 11','W','Hex byte shown00HH / digit-enable mask'],['20 / 21 / 22','W / R / R','TX / RX read-clear / status busy-valid'],['30 / 31','R / W','Byte counter / bit0enable,bit1clear'],['40','R/W','Stored echo byte with0–7pre-ack wait edges'],['50–5F','Optional','Two16-bit event timers, gated sticky flags, masks,W1C,priority'],['60–6A','Optional','PWM read/write configuration']])+'''

Unmapped/wrong-direction standard reads return 00; writes are discarded. Display hardware converts nibbles to active-low abcdefg and scans active-low digit selects. Enabled digits 0/1 show low/high nibbles; 2/3 show zero. Scan division/polarity are documented choices, not physical board measurements. All 16 glyphs/masks are tested.

'''+fig(9,'timer','Standard timer clear/enable/count/disable','accepted 31←03 clears/enables; increments follow and a later disable preserves count')+'''

Counter clear wins increment; enabled count wraps modulo 256. This is distinct from optional A/B 16-bit timers. Those use 50/51 and 54/55 counts, 52/53 and 56/57 thresholds, 58 status, 59 W1C, 5A masks/vector storage, 5B priority, 5C enable/mode/load, 5D/5E triggers. Up-match/down-to-zero flags are source-gated; down mode disables at zero. Masking latched flags hides pending/priority but does not erase raw status. No CPU IRQ or automatic vector entry exists.

SLOW_ECHO selects an LFSR-derived 0–7 delay before the selected transfer accepts. Its busy state is port-local, so LEDs/timers/PWM are not delayed. Continuous accepted accesses need no low request gap. Standard tests cover 1085 accesses and all eight delay bins across 512 echo transfers.''')
    chapter(10,'Development Process and Gradual Integration','''The record supports delivered milestones and reproduced defects, not invented personal diaries. Interfaces and starter tools precede the processor upload. Unit fixes and runner corrections precede the accepted-input/coverage audit, optional PWM integration, synthesis correction and standard-I/O completion. Chapter2's milestone chart establishes dates without inventing labour intervals.

'''+table(['Stage','What integration establishes','Actual check'],[['Primitive modules','Arithmetic,field slicing,reset/read/write/hold','Individual self-checking benches'],['Core','Mux wiring,PC/flags and ordered completion','T01–T40 ten-field traces'],['Volatile I/O','Read/write waits and accepted data retention','tb_cpu_handshake'],['Baseline wrapper','Actual ROM/ST/LD/echo/LED/halt','tb_dsd8_top'],['Optional units','Register programming and autonomous timing','PWM/event benches'],['Extended CPU','Writes/readback,poll/clear,LED,disable','tb_dsd8_interrupt_top'],['Coexistence','Standard and optional address isolation','tb_standard_optional'],['Serial shell','Actual bit-level RX/TX and mailbox software','tb_uart_echo'],['Mapped logic','Synthesis preserves instructions and side effects','40trace matches+6netlist benches']])+'''

Development progressed through testable invariants. Local arithmetic success does not establish operand mux wiring. Register readback does not establish actual PWM pulse widths. An in-order trace does not encode every OUT side effect. A structurally clean netlist does not establish correct fixed ROM contents. Gradual integration adds the missing observation at each level.

Fresh integration smoke writes/readbacks elevenPWMbytes, polls58, clears59,displaysA5,disablesPWM andhalts in225edges. The separate coexistence bench exercises standard timer/echo while optional PWM/events run. The non-halting serial loop terminates its test only on correct three-frame results and state assertions.

No RTL or ISA change was needed in this session. Dashboard reorganization fixed presentation/service limitations locally while keeping the old launcher/model route. Measurements and teaching engines are labeled separately, so UI convenience cannot masquerade as a hardware result.''')
    chapter(11,'Testbench Design','''Automatic checks decide verdicts; figures explain them. The suite combines independent oracles with different sensitivities, then preserves failing historical examples that show the checks can detect relevant bugs.

'''+table(['Test class','Stimulus / oracle','Scope and limit'],[['Unit directed/boundary','Reset,hold,all-address storage,opcode enables','Local digital contracts; not analog timing'],['ALU random','200directed+12000random independent model','Exact bin sum/unknown rejection; not all65536pairs/op'],['Controller','8conditions×16flag words','All single-flag predicates in bounded test'],['Golden traces','All10retirement fields versus unchanged gold','Architectural behavior; OUTside effects need extra checks'],['Public bounded','Generated programs/model expectations,allRAM/output','40overlapping runs; C26interpretation remains partial'],['PWM assertions','Counts,limits,independent channels,non-overlap','Synchronous pins; not power-stage safety'],['UART serial','Real RXbits,independent TXdecode,mailbox checks','No physical baud/CDC reliability measurement'],['External flags bench','Pinned HAQ source:5directed+3000random','Module scope,not signed reciprocal review'],['Post-synthesis','Retained mapped logic on40traces+6benches','Fresh functional rerun; noSDF/routed delays']])+'''

New benches release reset away from the sampling edge; measurements distinguish setup from settled nonblocking values. Unknown arithmetic stimulus is fatal. All eight random opcode bins must be nonzero and sum12000. Marginal A/B boundary bins do not establish every pair, so the directed5×5×8matrix separately covers selected corners.

Busy UART overwrite, unread RXoverrun retention, empty/read-clear semantics, timerclear/wrap, all16glyphs/masks and all8echo wait bins are explicit tests. Compilation failure, missing gold/verdict and watchdog timeout are failure/blockage, not pass.

Fresh commands confirm62unique baseline, two duplicate pipeline executions and40public bounded runs. These are separate from46netlist executions and the external bench. Private stimulus remains unavailable; no private grade follows. See [test strategy](../docs/TESTBENCH_STRATEGY.md), [actual command logs](../docs/evidence/final-session/verification.json) and [public trace archive](../docs/evidence/spec/contracts.zip).''')
    chapter(12,'Simulation and Waveform Analysis','''The fresh gallery follows the earlier ISA/encoding and clock-level chapters. It includes26actual GTKWave GUI captures, rather than redrawing ideal square waves. Each source VCD is retained losslessly with exact bench/run command, revision plus RTL hashes, signal names, timescale/window and image hashes. Crops remove empty workspace only; full images are preserved.

'''+fig(12,'ram','Memory store/readback at the real top','address2A,data05 and actual store/RF enables distinguish RAM activity from a mnemonic label')+fig(12,'system','Complete extended-system completion','timer servicing drivesLEDA5,thenPWM is disabled before the finalHLT; CPU and peripheral signals share one actual capture')+'''

Interpret the state at the sampling edge and settled architectural changes separately. Numeric states0/1/2/3/4meanFETCH/EXECUTE/IO_WAIT/WRITEBACK/HALTED. A visible ALU result is not a write unless its enable commits. Sampling only rising edges can miss output-change overlap, so PWM non-overlap is also checked at every relevant change timestamp.

Unit captures coverPC,ROM,decoder,RF,ALU,flags,control,RAM,bus andvolatileCPUinput. The integrated configure capture shows CPU register writes/readback; duty-sweep captures cover five fractions. The [complete manifest](../docs/assets/screenshots/manifest.json) links all raw sources and readable SVG companions.''')
    page('''### 12.1. Genuine engineering-dashboard views

The dashboard is a browser view of actual captured edges. Moving its slider does not run Verilog; it replays the selected VCD-derived record. The separate JS teaching model remains labeled and available, while a real server button executes Icarus regression and returns actual output.

'''+fig(12,'processor-add','Live browser view: recorded LDI/ADD execution','the actual HTTP dashboard showsR1=05,R2=03,R3=08after the four-instruction replay and retains the original program/edge history',kind='dashboard')+fig(12,'peripherals','Live browser view: actual peripheral evidence','the actual dashboard displays measured PWM counts, independently decodedUARTconsole and real GTKWave captures',kind='dashboard')+'''

Ten dashboard unit tests and a browser automation run started the supported Python service on a loopback port, checked clock/retirement controls, RAM[2A] readback, eleven PWM configuration bytes, the live 62-case RTL button and legacy teaching route, and captured 18 retained browser views. The automation then shut down its server and browser. URL, viewport, revision and dirty-source hashes are recorded. Mobile 390 px and desktop 1600 px checks reject page-width overflow.

Launch with `python run_dashboard.py --no-browser --port 8080`, then open the printed URL. The original no-argument command opens a browser. [Dashboard guide](../dashboard/README.md) explains source organization, limitations and capture reproduction.''')
    chapter(13,'Yosys RTL Synthesis','''Synthesis translates behavior into hardware structures; it is not a waveform screenshot or a decorative block diagram. The fresh procedure selects actual RTL, binds the optional complete-system ROM image, checks hierarchy, converts processes, optimizes, checks connectivity and emits JSON/DOT. Exact scripts/logs are retained.

```text
read_verilog -sv -defer rtl/*.v
hierarchy -check -top dsd8_cpu
proc; opt; check -assert
write_json <target>.json
show -format dot -prefix <target> -notitle dsd8_cpu
```

The actual Yosys `show` DOT is rendered by Graphviz WebAssembly without invented edges. Retained source-verified targets cover CPU, ALU, RF, PWM controller/channel, event timer, UART and extended system. These RTL-level process/optimization graphs are different from the retained seven-target `synth -noabc` mapped-cell campaign used for resource counts.

'''+fig(13,'dsd8_cpu','Actual Yosys CPU signal-connected schematic','module ports and buses are connected by actual netlist signals; the graph is not merely a containment tree',kind='schematic')+'''

PC/IR/state storage, decoder and operand/writeback muxes remain visible at the selected abstraction. Synchronous resets become explicit data/control structures; combinational defaults prevent unwanted storage. Large complete graphs must be opened as vector files to inspect tiny generated labels. No vendor placement/routing or FPGA LUT percentage is implied.

The separate generic flow continues through technology-independent bit mapping and `stat -json`. It counts instantiated children, not just definitions, including both PWM channels. Latch checks and functional netlist tests answer different questions.''')
    page('''### 13.1. Arithmetic and register storage structures

'''+fig(13,'alu','Yosys ALU process-converted hardware','the shared add/sub path, opcode selection and zero/sign/carry/overflow logic are actual synthesized operators',kind='schematic')+fig(13,'register_file','Yosys register-file write/read structure','address decoders and read selection connect the eight writable byte registers at the RTL-synthesis abstraction',kind='schematic')+'''

The ALU source complements B for SUB/CMP and adds the subtract carry-in. Its widened carry supports no-borrow semantics, while overflow uses sign relationships. The graph may contain more than one arithmetic operator for the RTL expression; a source requirement for shared arithmetic must not be embellished into an unevidenced physical adder count.

The RF has 64 storage bits; the 256×8 RAM adds 2048 bits. In the mapped generic campaign memory lowering turns storage into flip-flops and muxes, explaining much of the CPU's 2169 FF bits. This is not evidence of vendor BRAM inference. Reset/read semantics favor clarity; changing memory latency for block RAM would require control redesign and renewed traces.

The RTL-level RFgraph may retain memory cells before later lowering. The mapped-resource report is the authority for primitive totals. Comparing diagrams from different passes without naming that abstraction would be misleading.''')
    page('''### 13.2. Peripheral and full-system structures; netlist testing

'''+fig(13,'pwm_controller','Actual two-channel PWM schematic','one register bank connects two separate channel instances; each channel owns phase and blanking state',kind='schematic')+fig(13,'uart','Actual UART synthesized signal graph','TXshift/count andRXsampling/mailbox state connect through real busy/read/write signals',kind='schematic')+'''

The [PWM channel graph](../docs/assets/schematics/pwm_channel.svg) shows comparator, phase increment/wrap, pending side and blanking selection. The [event graph](../docs/assets/schematics/interrupt_controller.svg) shows independent counters/thresholds, sticky flags, mask/priority and W1C. The [full extended graph](../docs/assets/schematics/dsd8_interrupt_top.svg) connects CPU, ROM, bus and optional blocks. Their DOT/JSON/logs are in the schematic manifest.

Two genuine ROM failures motivate post-synthesis execution: unresolved $fopen prevented original elaboration; an intermediate correction synthesized zero instructions despite clean structure, failing after 300 clocks / LED00. The final synthesis path uses only padded $readmemh. Fresh reruns of retained mapped netlists pass 40 CPU traces + 6 benches, including volatile IN, PWM demo/sweep, events, 225-clock LEDA5 smoke and public-pin serial Hi!.

This is functional zero-delay post-synthesis verification, not SDFtiming. The original diagnostics are preserved, not counted as current failures. Reproduction uses `python scripts/run_synthesis.py --check` for hashes/counts and `python scripts/build_final_evidence.py --gate` for fresh functional execution.''')
    chapter(14,'Performance','''CPI is active execution edges/retired instructions. It includes stalls and retiringHLTbut excludes reset/drain. Polling instructions count as executed work, not I/Ostallcycles. Fresh VCD measurement reproduces the retained current numbers.

    '''+table(['Program','Retired','Clocks','Stalls','CPI','Image words / RAM bytes touched'],[[name,m['retired'],m['execution'],m['stalls'],f'{m["cpi"]:.6f}',f'{m["imem_words"]} / {m["dmem_bytes"]}'] for name,m in M['performance'].items()])+'''


Walkthrough satisfies 3×14+3=45; T34 satisfies 3×4+3=15. Ready-only programs observe CPI 3 because fetch, execute and writeback are serialized. Integer period quantizes PWM fractions, while nonzero dead-time reduces active width. Simulated nanoseconds do not establish FPGA frequency or Fmax.

'''+table(['Generic target','Cells','FFbits','Latches'],[[name,v['counts']['total_cells'],v['counts']['flip_flop_bits'],v['counts']['latch_cells']] for name,v in json.loads((ROOT/'docs/evidence/synthesis/summary.json').read_text(encoding='utf-8'))['tops'].items()])+'''


Seven targets have zero inferred latches. These generic `synth -noabc` counts are not LUT/BRAM utilization, routed timing or power. Extended counts increased 540 cells / 79 FF bits after standard-I/O completion; fixed-ROM image changes can alter optimized resources.

Sort needs 24 preload plus 454 algorithm instructions; polling limits throughput.

'''+figure_pair(
    fig(14,'processor-performance','Multiply and popcount results','multiply: 51 retirements/153 clocks, CPI 3.00, LED 5B; popcount: 44/132, CPI 3.00, LED 06',kind='measured'),
    fig(14,'yosys-generic-resources','Yosys 0.71 resources','Seven generic targets; zero inferred latches. Counts are not FPGA utilization.',kind='measured')))
    chapter(15,'Bugs and Resolutions','''The identified register links real symptoms to causes, fixes and verification. Unknown discovery identities and historical durations remain unknown. Full before/after narratives and negative controls are preserved in the [bug history](../docs/BUG_HISTORY.md).

'''+table(['ID / module','Observed symptom / cause','Correction / evidence / revision','Lesson'],[
        ['B01 / bench','Icarus rejected function-result bit-select','Local byte then select;66f8789; retained replay','Compile before claiming behavioral coverage'],['B02 / Windows','Spaced child-tool path split','Temporary alias;c14e089/073d18b','Inspect child process paths'],['B03 / totals','Two identical pipelines double-counted','Canonical image+trace;c14e089','Executions ≠ unique coverage'],['B04 / timer docs','Stored vector mistaken for IRQentry','Polled wording;073d18b; actual status','Trace the wire before naming feature'],['B05 / CPUIN','AcceptedA6becameDEatWB; livebus','io_sample;6328113;volatilebench','Specify accepting edge'],['B06 / bus','Idle ready asserted without request','Request qualification;6328113','Availability ≠ acknowledgment'],['B07 / random','Only6718validhits/12000; signedindex','Boundedrandom/Xreject/bins;6328113','Check stimulus itself'],['B08 / browser','Canned traces/greenAPIerror','Actuallogs/errorstate;reportseries','UI must preserve evidence integrity'],['B09 / ROM','Synthesis$fopenunresolved','Separate simulation path;5978aad','Simulation init need not synthesize'],['B10 / ROM','ZeroROM,NOPs,LED00after300edges','Padded readmemh;5978aad;225edgegatepass','Structural success ≠ function'],['B11 / I/O','MissingUART/timer/rawsegments','RealUART/counter/hex;f17de7a','Audit full reserved map'],['B12 / echo','Post-ackdelay/globalblocking','Port-localpre-ack;f17de7a;allbins/C34','Delay the actual transaction']])+'''

B05is reproduced by a responder changing after acknowledgment; stable echo had masked it. B07shows why model andDUTcanagree on invalid/default behavior. B10shows why a clean cell report needs a program-executing netlist bench. These are evidence-supported fault mechanisms, not invented success stories.

The dashboard's new routing/command tests also reject falsePASSand concurrent shared builds; browser tests exercise actual supported paths. This session did not change working RTL to improve images or alter golden traces to make a mismatch disappear. Member finder identities and time-to-fix cannot be reconstructed from file timestamps.''')
    chapter(16,'Final Demonstrations','''The central integration demonstration is `interrupt_smoke`: it links the unchanged CPU ISA to both programmed PWM channels, readback in RAM, concurrent event polling, LED A5 and HLT. The separate required T6 programs are multiply and popcount; further tests expose memory, looping, delayed I/O and serial. Exact source, image, VCD and console links are retained in the [demonstration guide](../docs/DEMONSTRATIONS.md).

'''+table(['Program','Input / algorithm','Actual observed result'],[['Multiply','13×7,repeatedaddition','R3=5B,LED5B;51retirements/153clocks'],['Popcount','B7,sixsetbits','R2=06,LED06;44/132'],['Sort','Eightbytes inRAM','1,2,3,4,5,7,8,9;478/1434'],['LDI/ADD','1205,1403,4650,F000','R1=05,R2=03,R3=08;4/12'],['Compare loop','Threecountdowniterations','R1=00,R2=03;16/48'],['Walkthrough','Store/load,echo,LED','RAM2A=05,LED05;14/45/3stalls'],['PWM/events','CPUconfig/readback,poll/clear','F0–FAverified,LEDA5;75/225'],['UART','ActualRX48/69/21','DecodedHi!,3RXreads/3TXframes;246retirements']])+'''

Walkthrough and minimalADDhave different leading instructions, so theirADDcommit edges differ:145nsinwalkthrough versus115nsinminimal. A presentation must name the program before quoting a timestamp. Old echo47-clock/5-stallcaptures remain historical; fresh currentwalkthrough is45/3.

### Reproduce and explain

```powershell
python scripts/run_wave.py tb_dsd8_top --asm multiply --no-view
python scripts/run_wave.py tb_dsd8_top --asm popcount --no-view
python scripts/run_wave.py tb_uart_echo --no-view
python scripts/run_wave.py tb_dsd8_interrupt_top --no-view
python run_dashboard.py --no-browser --port 8080
```

A meaningful viva follows source→HEX→PC/IR→decode→enable→edge→state/output. First show the minimal instruction, then loop/RAM/handshake, then PWM and serial. The dashboard is useful for reviewing real edges but does not replace independent test verdicts. The storyboard and presentation are preparation and do not replace an oral defence; no human signature or professor approval is generated.

The team supplied a [project demonstration video](https://youtu.be/VkzEDX9iVrg), *From Code to Signal | 8-Bit CPU Design with Timer & PWM in Verilog | DSD-8 Final Project* (title and author verified through YouTube oEmbed; supplied runtime 13:41). The group leader confirmed signed-out YouTube playback. Independent technical-content review remains pending. The video supplements the source-linked simulation evidence.''')
    chapter(17,'Results and Discussion','''The strongest result is a complementary closure argument rather than one aggregate score. Source inspection ties requirements to hardware, unit models isolate behavior, traces test every architectural completion, side-effect scoreboards inspect ports/RAM, serial decoding checks real wires, VCD recounts validate timing, and netlist execution catches synthesis divergence.

'''+table(['Requirement/result class','Fresh or retained evidence','Conclusion'],[['Baseline ISA/storage/control','22 benches + 40 traces rerun','62 unique passes; frozen ISA and gold retained'],['Public contracts','40 bounded runs rerun with --ci','Pass within bounds; overlaps baseline'],['Accepted I/O/standard peripherals','Volatile bench, all ports/delays/glyphs, serial','Digital contracts verified for selected stimulus'],['PWM','Five fraction counts, dead-time, independence/readback','Programmed and actual width distinguished'],['Synthesis','7 retained generic counts checked; 8 fresh show graphs','No FPGA utilization claim'],['Post-synthesis','40 trace + 6 bench fresh mapped executions','46 functional passes; zero delay'],['Dashboard','Real HTTP/browser control/API and compatibility tests','Replay and teaching engines separated'],['Human/private/physical','Not available','No approval/grade/board claim']])+'''

Lessons are engineering conclusions, not invented personal reflections. Sampling must name an edge; random stimulus must be accounted; side effects need more than traces; synthesis needs functional validation; documentation must preserve historic/current distinctions. Requested PWM duty is not necessarily active width, and a module called interrupt_controller is not necessarily a CPU interrupt architecture.

The actual external HAQ flags bench supplies useful module-level comparison, not reciprocal signed review. The public ISA model has no wall-clock UART, so C40's accepted-input adapter is explicit and wire decoding is independent. These qualifications prevent model convenience from becoming an unsupported assertion.

The new report, README, dashboard, website and current review presentation share the fresh session dataset. Old reports/decks remain inspectable snapshots with their dates. This avoids rewriting history while giving the professor one coherent current review path.''')
    chapter(18,'Limitations and Future Work','''### Technical boundaries

No board part/pins/clock constraints, vendor mapping/place-route/timing or physical measurements are available. Generic latch-free counts and zero-delay functional netlists establish neither Fmax nor LUT/BRAM utilization, power, analog PWM margin or serial reliability. The RX synchronizer is not an MTBF measurement.

Verification is bounded rather than exhaustive/formal. Arbitrary reset/traffic sequences, all ALU pairs, unbounded I/O waits and correlated model misunderstandings may escape. The CPU can wait indefinitely for an external unready device; finite implemented peripherals are tested.

The original baseline top has no serial pins. A separate serial shell proves actual RX/TX without changing frozen pins; it is not an assertion that serial and optional PWM are combined in one board wrapper. The RAM reset extension versus omitted PDF reset pin, and the taken-self-loop escape wording, require instructor clarification. Public C26 execution does not close every interpretation.

The core is serialized, with no hardware multiply/call/IRQ. Events are polled. UART receives one unread byte; PWM register writes are live and non-atomic. Software should configure disabled channels. No asynchronous shutdown or safety interlock is claimed.

### Human and assessment boundaries

The group leader confirmed contribution and learning summaries; individual signatures and course section/session still require confirmation. Git identity does not prove personal implementation or hours. Private grading, reciprocal review, the individual 10-minute defence and technical review of the uploaded video remain pending. The 7:30 storyboard is separate from the upload. The original professor audio and LMS announcement are unavailable.

### Future work

Candidate improvements are atomic/shadow PWM commit, UART FIFO, software optimization and verified synchronous-memory inference. Pipeline or CPU interrupt entry would require approval and new architectural verification. A future board effort needs a specific device/clock/pins/constraints, actual implementation reports and bench measurements. None is counted as implemented.

This local session does not commit, push, merge, open PRs or change instructor remote history. The workspace is left for review with an exact Git status record.''')
    chapter(19,'Conclusion','''TriSync DSD-8 is a complete small-processor engineering exercise whose behavior can be followed from source instruction to committed state. The fixed architecture remains unchanged while timer/events, PWM and standard serial/I/O demonstrate useful hardware composition through ordinary port transactions.

The final teaching sequence begins with the programmer model and encoding before timing. Cycle-by-cycle tables show why LDI/ADD normally take three edges, why CMP affects flags without RF writes, how branch decisions use committed flags, how ST/LD route address/data, and why IN acceptance precedes writeback. Per-module code, reset/interface explanations and real waveforms connect the abstract architecture to Verilog.

Fresh local results support 62 unique baseline passes, 40 overlapping public bounded runs and 46 passing functional netlist executions. New Yosys signal graphs explain hardware connections, while the separate generic count campaign retains zero-inferred-latch results for seven targets. No FPGA utilization, timing closure or physical operation is inferred.

The PWM extension demonstrates independent counter/comparator/blanking hardware and CPU programming. Period-255 measurements reveal integer duty quantization; nonzero dead-time reduces actual active width. Actual serial stimulus and independent output decoding produce Hi! through the UART shell. These are verified digital functions, not illustrative images.

The project's strongest lesson is that credible verification must challenge assumptions. Volatile input exposed late sampling, bin accounting exposed invalid random trials, and netlist execution exposed zero ROM after clean structural checks. Preserving those faults and the checks closing them is part of the submission's engineering value.

The dashboard and website provide clear entrypoints without confusing recorded RTL replay with software teaching or physical hardware. Source-hashed figures, run commands, PDF bounds checks and browser captures make the documentation reproducible. The remaining work requires genuine human assessment and confirmation, not more invented automation results.''')
    chapter(20,'References and Appendices','''### References

'''+table(['ID','Primary source and purpose'],[        ['R1','[Original specification](../DSD8-Processor-Project-Specification.pdf), §§2–9 and Appendices A–C: architecture/interfaces/verification/deliverables'],['R2','[Kickoff](../DSD-8%20Processor%20Project%20Kickoff.pdf): workflow, milestones, review/defence expectations'],['R3','[CPU RTL](../rtl/dsd8_cpu.v), [bench catalog](../tb/README.md), unchanged tools `dsd8asm.py` and `dsd8sim.py`'],['R4','[Verification record](../docs/evidence/final-session/verification.json), [clock ledger](../docs/evidence/final-session/clock-level.json), [measurements](../docs/evidence/final-session/measurements.json), [screenshot manifest](../docs/assets/screenshots/manifest.json)'],['R5','[Synthesis](../docs/SYNTHESIS.md), [generic manifest](../docs/evidence/synthesis/summary.json), [gate rerun](../docs/evidence/final-session/gate-rerun.json), [schematic manifest](../docs/assets/schematics/manifest.json)'],['R6','[Team](../docs/TEAM.md), [bug history](../docs/BUG_HISTORY.md), [video](../docs/VIDEO.md), [viva prompts](../docs/viva/SYSTEM_ANSWERS.md), [professor feedback compliance](../docs/PROFESSOR_FEEDBACK_COMPLIANCE.md)'],['R7','[Dashboard](../dashboard/README.md), [browser capture manifest](../dashboard/screenshots/manifest.json), [31-slide viva presentation](../docs/assets/presentation/TriSync_DSD8_Final_Viva.pptx)'],['R8','[Icarus Verilog](https://steveicarus.github.io/iverilog/), [Yosys](https://yosys.readthedocs.io/), [GTKWave](https://gtkwave.sourceforge.net/)'],['R9','[Texas Instruments SPRU791F, TMS320x280x/2801x/2804x ePWM Reference Guide](https://www.ti.com/lit/ug/spru791f/spru791f.pdf) — enhanced-PWM context'],['R10','[Microchip DS70000323H, dsPIC33/PIC24 High-Speed PWM Family Reference Manual](https://ww1.microchip.com/downloads/en/DeviceDoc/70000323h.pdf) — high-speed PWM context'],['R11','[STMicroelectronics RM0008, STM32F10xxx Reference Manual](https://www.st.com/resource/en/reference_manual/rm0008-stm32f101xx-stm32f102xx-stm32f103xx-stm32f105xx-and-stm32f107xx-advanced-armbased-32bit-mcus-stmicroelectronics.pdf) — advanced-control timer context']])+'''

### Appendix A — Figure source register

The [figure inventory](../docs/FINAL_FIGURE_INVENTORY.md) lists every chapter-local figure, title, asset, source and provenance class. The [complete asset inventory](../docs/ASSET_INVENTORY.md) includes reports, HTML, PDFs, logs, VCDs, scripts, images and four original decks extracted from real OOXML. Local build artifacts are identified rather than assumed published.

Full GTKWave captures are preserved beside print crops. VCD-derived SVG companions are distinct from GUI images. Yosys DOT comes from show and Graphviz only renders that graph. Dashboard images are actual HTTP browser captures with state/URL/source hashes. No AI-generated illustrative image is used as execution evidence.''')
    page('''### Appendix B — Reproduction commands

Run from the repository root with Python 3.10+ and Icarus. GTKWave is optional for regression, but required for GUI captures. Optional Yosys and document tools are separate from CPU execution.

```powershell
python scripts/run_all.py
python scripts/run_all.py --lint-only
python scripts/run_conformance.py
python scripts/run_spec_contracts.py --ci
python scripts/run_synthesis.py --check
python scripts/build_spec_evidence.py --check
python scripts/validate_report.py
python scripts/validate_documentation.py
git diff --check
```

```powershell
python scripts/build_final_evidence.py --verify --gate
python scripts/build_final_evidence.py --waves
python -m dashboard.build_data
python run_dashboard.py --no-browser --port 8080
python -m unittest discover -s dashboard/tests -v
node dashboard/tests/browser.mjs "C:/Program Files/Google/Chrome/Application/chrome.exe"
python scripts/compose_final_report.py
python scripts/build_engineering_report.py
```

The waveform builder uses existing capture/simulator helpers and retains raw VCD/logs. The fresh schematics command requires `--schematics --yosys <executable> --viz-module <Graphviz module path>`; exact executed scripts are in the manifest. PDF/contact-sheet previews stay under build/engineering-preview. The dashboard browser test starts/stops its own server and browser and records the actual ephemeral URL.

### Appendix C — Human confirmation fields

'''+table(['Item','Truthful current status'],[['Instructor and section','To be confirmed by team'],['Personal ownership/reflection','Group-leader-confirmed summaries; individual signatures pending'],['Reciprocal review/private grade','No authenticated approval/result supplied'],['Video/oral defence','Group leader confirmed signed-out playback; independent content review and defence attendance pending'],['Artix-7','Basys 3 wrapper simulated; implementation and board validation pending']])+'''

Do not regenerate expected gold to repair a DUT failure. Do not sum overlapping executions into a coverage headline. No Git publication is part of this local build.''')
    # Improve prose typography without touching code, addresses or actual source excerpts.
    # Author paragraphs intentionally use source symbols; explicit word spacing is
    # handled in Markdown text below rather than altering quoted source or HEX.
    contents=table(['Chapter','Title','Page'],[[n,t,p] for n,t,p in CHAPTERS])
    text='\n\n<!-- pagebreak -->\n\n'.join(PAGES).replace('CONTENTS',contents)+'\n'
    text=caption_tables(text)
    figure_list=table(['Figure','Title','Page'],[[f['number'],f['title'],'?'] for f in FIGURES])
    table_list=table(['Table','Title','Page'],[[t['number'],t['title'],'?'] for t in TABLES])
    text=text.replace('<!-- figure-list:start -->\n<!-- figure-list:end -->','<!-- figure-list:start -->\n'+figure_list+'\n<!-- figure-list:end -->')
    text=text.replace('<!-- table-list:start -->\n<!-- table-list:end -->','<!-- table-list:start -->\n'+table_list+'\n<!-- table-list:end -->')
    revision=subprocess.check_output(['git','rev-parse','--short','HEAD'],cwd=ROOT,text=True).strip()
    text=text.replace('Eight additional Yosys signal-connected schematic targets','Eight retained, source-verified Yosys signal-connected schematic targets')
    text=text.replace('8 fresh show graphs','8 retained source-verified show graphs')
    text=text.replace('Fresh targets coverCPU,ALU,RF,PWMcontroller/channel,eventtimer,UARTandextendedsystem.', 'Retained source-verified targets cover CPU, ALU, RF, PWM controller/channel, event timer, UART and extended system.')
    text=text.replace('new Yosys DOT/JSON outputs','retained source-verified Yosys DOT/JSON outputs')
    text=text.replace('The fresh procedure selects actual RTL','The retained synthesis procedure selects actual RTL')
    text=text.replace('Fresh Yosys show graphs','Retained source-verified Yosys show graphs')
    text=text.replace('New Yosys signal graphs','Retained source-verified Yosys signal graphs')
    text=text.replace('[current review presentation](../docs/assets/presentation/TriSync_DSD8_Engineering_Review.pptx)','[31-slide viva presentation](../docs/assets/presentation/TriSync_DSD8_Final_Viva.pptx)')
    text=text.replace('The new report, README, dashboard, website and current review presentation share the fresh session dataset.', 'The rebuilt report, README, dashboard and website use this verified session dataset. The repository presentation remains a 31-slide snapshot; the matching PowerPoint for the separate 34-slide speaking script was not found, so exact slide-by-slide parity is unverified. Team contribution/hours, physical hardware results, video and professor approval remain subject to authentic evidence.')
    # Readable typography in authored prose only; quoted code/HEX is preserved.
    terms={'word addresses000':'word addresses 000','addresses00':'addresses 00','carry1':'carry 1','words16bits':'words 16 bits','one of16values':'one of 16 values','encoded1205':'encoded 1205','PC000':'PC 000','selects1205':'selects 1205','opcode1,rd1,imm05':'opcode 1, rd 1, imm 05','operands05/03':'operands 05/03','result08':'result 08','ZNCV0000':'ZNCV 0000','at55ns':'at 55 ns','at85ns':'at 85 ns','at115ns':'at 115 ns','at145ns':'at 145 ns','at235ns':'at 235 ns','at205ns':'at 205 ns','before the115ns':'before the 115 ns','makes08':'makes 08','12clocks/4retirements=CPI3':'12 clocks / 4 retirements = CPI 3','R1=3,R2=0,R3=1':'R1=3, R2=0, R3=1','BNE003':'BNE 003','at003–006':'at 003–006','are4498,5258,B040,D203':'are 4498, 5258, B040, D203','loads003':'loads 003','advances007':'advances 007','follows16retirements/48edges':'follows 16 retirements / 48 edges','word3800':'word 3800','R0=2A':'R0=2A','The205ns':'The 205 ns','RAM2A':'RAM 2A','Word2A00':'Word 2A00','LD R5,[R0]':'LD R5,[R0]','commits05':'commits 05','OpcodeE':'Opcode E','is0':'is 0','45edges/14retirements/3stalls':'45 edges / 14 retirements / 3 stalls','historical47/5capture':'historical 47/5 capture','ZNCV0000':'ZNCV 0000','Period255':'Period 255','period255':'period 255','actualROM/CPU/I/O':'actual ROM/CPU/I/O','noSDF':'no SDF','SDFtiming':'SDF timing','RFgraph':'RF graph','the20-chaptereditable':'the 20-chapter editable'}
    token_fixes={
        'Actuallogs':'Actual logs','andvolatile':'and volatile','Boundedrandom':'Bounded random',
        'currentwalkthrough':'current walkthrough','edgegatepass':'edge gate pass','Eightbytes':'Eight bytes',
        'errorstate':'error state','globalblocking':'global blocking','nsinwalkthrough':'ns in walkthrough',
        'nsinminimal':'ns in minimal','oraldefence':'oral defence','Ostallcycles':'O stall cycles',
        'I/Ostallcycles':'I/O stall cycles','privategrade':'private grade','rawsegments':'raw segments',
        'repeatedaddition':'repeated addition','reportseries':'report series','signedindex':'signed index',
        'sixsetbits':'six set bits','stallcaptures':'stall captures','Threecountdowniterations':'Three countdown iterations',
        'timerclear':'timer clear','unchangedtools':'unchanged tools','volatilebench':'volatile bench',
        'andhalts':'and halts','andserial':'and serial','falsePASSand':'false PASS and','Synthesis$fopenunresolved':'Synthesis $fopen unresolved',
        'Post-ackdelay/globalblocking':'Post-ack delay / global blocking','AcceptedA6':'Accepted A6',
        'ActualRX48/69/21':'Actual RX 48/69/21','address2A':'address 2A','address40':'address 40',
        'after300':'after 300','All10':'All 10','all16':'all 16','all65536':'all 65536','all8':'all 8',
        'and03':'and 03','and1FF':'and 1FF','and4-bit':'and 4-bit','and40':'and 40','and9-bit':'and 9-bit',
        'are16':'are 16','bit0':'bit 0','bit1':'bit 1','Chapter2':'Chapter 2','Chapter6':'Chapter 6',
        'clears59':'clears 59','confirm62':'confirm 62','data05':'data 05','dir0':'dir 0','dir1':'dir 1',
        'directed5':'directed 5','displaysA5':'displays A5','drivesLEDA5':'drives LEDA5','feed256':'feed 256',
        'from46':'from 46','gives12':'gives 12','in225':'in 225','includes26':'includes 26',
        'initializes512':'initializes 512','is45':'is 45','lines142–145':'lines 142–145',
        'lines147–172':'lines 147–172','on40':'on 40','Only6718':'Only 6718','operand2':'operand 2',
        'polls58':'polls 58','port40':'port 40','shown00HH':'shown 00HH','showsR1':'shows R1',
        'States0':'States 0','states0':'states 0','sum12000':'sum 12000','suppliesA6':'supplies A6',
        'totals45':'totals 45','versus115':'versus 115','with0–7':'with 0–7','writableR0':'writable R0',
        'andAppendicesA–C':'and Appendices A–C','DecodedHi!':'Decoded Hi!','a16-bit':'a 16-bit',
        'the9-bit':'the 9-bit','The16-bit':'The 16-bit','Two16-bit':'Two 16-bit','Two3-bit':'Two 3-bit',
        'Post-ackdelay':'Post-ack delay','Port-localpre-ack':'Port-local pre-ack','allbins':'all bins',
        'validhits':'valid hits','canagree':'can agree','entrypoints':'entry points','livebus':'live bus',
        'CPUIN':'CPU IN','Xreject':'X reject',
        'Address2A':'Address 2A','echo47-clock':'echo 47-clock',
        '3RXreads/3TXframes':'3 RX reads / 3 TX frames',
        'LEDA5':'LED A5','LED00':'LED 00','LED05':'LED 05','LED06':'LED 06','LED5B':'LED 5B',
        'PC001':'PC 001','PC013':'PC 013',
        '3×14+3=45':'3×14 + 3 = 45','3×4+3=15':'3×4 + 3 = 15',
    }
    protected=('GTKWave','YoWASP','PyMuPDF','WebAssembly','OpenCode','PowerPoint','ReportLab','ModelSim','GitHub','TrySync','TriSync','STMicroelectronics','STM32F10xxx','TMS320x280x/2801x/2804x','ePWM')
    def typeset(segment):
        saved=[]
        def hide(match):
            saved.append(match.group(0));return f'\ue000{len(saved)-1}\ue001'
        segment=re.sub(r'<[^>]+>',hide,segment)
        segment=re.sub(r'\]\([^)]*\)',hide,segment)
        segment=re.sub(r'https?://[^\s)]+',hide,segment)
        segment=re.sub(r'(?<![A-Za-z0-9_])(?=[0-9a-f]*[a-f])(?=[0-9a-f]*\d)[0-9a-f]{7,40}(?![A-Za-z0-9_])',hide,segment)
        segment=re.sub(r'\b0x[0-9A-Fa-f]+\b',hide,segment)
        segment=re.sub(r'\b(?:'+'|'.join(map(re.escape,protected))+r')\b',hide,segment)
        for old,new in terms.items():segment=segment.replace(old,new)
        for old,new in token_fixes.items():segment=segment.replace(old,new)
        segment=re.sub(r'(?<=\d)(?=(?:bits?|clocks?|edges?|retirements?|stalls?|ns|bytes?|words?)\b)',' ',segment)
        segment=re.sub(r'(?<=\d)(?=[a-z])',' ',segment)
        segment=re.sub(r'(?<=\])(?=[A-Za-z])',' ',segment)
        segment=re.sub(r'([A-Z]{2,})(?=[a-z]{2,})',r'\1 ',segment)
        segment=re.sub(r'([a-z])([A-Z]{2,}\b)',r'\1 \2',segment)
        segment=re.sub(r',(?=\S)',', ',segment)
        segment=re.sub(r';(?=\S)','; ',segment)
        segment=re.sub(r'(?<=[A-Za-z]):(?=\d)',': ',segment)
        segment=re.sub(r'(?<=\w)\+(?=\w)',' + ',segment)
        for idx,token in enumerate(saved):segment=segment.replace(f'\ue000{idx}\ue001',token)
        return segment
    parts=text.split('```')
    for i in range(0,len(parts),2):
        prose=parts[i].split('`')
        for j in range(0,len(prose),2):
            prose[j]=typeset(prose[j])
        parts[i]='`'.join(prose)
    text='```'.join(parts).replace('@@REVISION@@',revision)
    write_text(ROOT/'doc/ENGINEERING_REPORT.md',text)
    inventory=['# Final engineering figure inventory','','Generated alongside the 20-chapter editable report. Every item is introduced and explained near its use.','','| Figure | Title | Asset | Source |','| --- | --- | --- | --- |']
    for f in FIGURES:inventory.append(f'| {f["number"]} | {f["title"]} | [{f["file"]}](../{f["file"]}) | {f["source"].replace("(../", "(../")} |')
    write_text(ROOT/'docs/FINAL_FIGURE_INVENTORY.md','\n'.join(inventory)+'\n')
    write_text(DATA/'report-figures.json',json.dumps(FIGURES,indent=2)+'\n')
    print(f'Composed 20 chapters, {len(PAGES)} logical pages, {len(FIGURES)} sourced figures and {len(TABLES)} captioned tables.')


if __name__=='__main__':compose()
