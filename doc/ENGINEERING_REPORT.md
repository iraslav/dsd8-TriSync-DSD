# TriSync DSD-8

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

The project retains 62 unique baseline passes, 40 overlapping public bounded runs and 46 functional mapped-netlist executions. No physical FPGA, private grade, invented team ownership, verified video content or defence is claimed. Those limits are part of the result, not omitted evidence.

<!-- pagebreak -->

## Report contents

Chapter pages are updated from the actual rendered PDF bookmarks by the renderer. The teaching order puts architecture and ISA before timing, modules and PWM.

<!-- contents:start -->
| Chapter | Title | Page |
| --- | --- | ---: |
| — | Final engineering project report | 1 |
| — | Report contents | 2 |
| 1 | Introduction | 5 |
| 2 | Team and Project Planning | 6 |
| 3 | Tools and Development Platforms | 8 |
| 4 | Baseline DSD-8 Architecture | 9 |
| 5 | Instruction Set Architecture | 10 |
| 6 | Clock-Level Instruction Execution | 11 |
| 7 | CPU Hardware Modules | 14 |
| 8 | PWM Add-On: From ISA Instruction to Two Timed Outputs | 19 |
| 9 | Standard I/O Hardware | 25 |
| 10 | Development Process and Gradual Integration | 27 |
| 11 | Testbench Design | 28 |
| 12 | Simulation and Waveform Analysis | 29 |
| 13 | Yosys RTL Synthesis | 31 |
| 14 | Performance | 34 |
| 15 | Bugs and Resolutions | 35 |
| 16 | Final Demonstrations | 36 |
| 17 | Results and Discussion | 37 |
| 18 | Limitations and Future Work | 38 |
| 19 | Conclusion | 39 |
| 20 | References and Appendices | 40 |
<!-- contents:end -->

### Figure conventions

Figures use chapter-local numbering. Each is introduced, explained and linked to its source. GTKWave GUI captures are distinct from VCD-derived plots, source-derived explanations, Yosys signal graphs and dashboard replay screenshots. Figures are registered in Appendix A and in the machine-readable figure inventory.

### Evidence authority

The original specification and kickoff define the course contract [R1–R2]. RTL, testbenches and unchanged course reference tools establish implementation/checking [R3]. Fresh command logs and VCD measurements support this edition [R4]. Retained mapped netlists, fresh functional reruns and retained source-verified Yosys DOT/JSON outputs provide synthesis evidence [R5]. Human contribution and publication records remain explicitly qualified [R6].

<!-- pagebreak -->

### List of Figures

<!-- figure-list:start -->
| Figure | Title | Page |
| --- | --- | ---: |
| 2.1 | Recorded milestone timeline | 6 |
| 4.1 | Complete system and wrapper boundaries | 9 |
| 6.1 | ADD instruction operand/result/writeback | 11 |
| 6.2 | CMP/BNE: taken, taken, fall-through | 12 |
| 6.3 | Pre-ack delayed I/O acceptance | 13 |
| 7.1 | Program counter hardware behavior | 14 |
| 7.2 | Instruction memory hardware behavior | 14 |
| 7.3 | Instruction decoder hardware behavior | 15 |
| 7.4 | Register file hardware behavior | 15 |
| 7.5 | Arithmetic logic unit hardware behavior | 16 |
| 7.6 | Flags register hardware behavior | 16 |
| 7.7 | Control unit hardware behavior | 17 |
| 7.8 | Data memory hardware behavior | 17 |
| 7.9 | CPU accepts volatile input exactly once | 18 |
| 8.1 | Conventional counter/comparator PWM model | 19 |
| 8.2 | CPU writes enables and reads PWM settings | 21 |
| 8.3 | Actual complementary dead-time | 22 |
| 8.4 | P255, D0, T0: zero active output | 23 |
| 8.5 | P255, D64, T0: approximately 25 percent | 23 |
| 8.6 | P255, D128, T0: approximately 50 percent | 23 |
| 8.7 | P255, D191, T0: approximately 75 percent | 24 |
| 8.8 | P255, D255, T0: full high-side request | 24 |
| 8.9 | Measured P255 duty sweep | 24 |
| 8.10 | Integrated A/B interval counts | 24 |
| 9.1 | Real RX-valid/read-clear/TX-busy sequence | 25 |
| 9.2 | Standard timer clear/enable/count/disable | 26 |
| 12.1 | Memory store/readback at the real top | 29 |
| 12.2 | Complete extended-system completion | 29 |
| 12.3 | Live browser view: recorded LDI/ADD execution | 30 |
| 12.4 | Live browser view: actual peripheral evidence | 30 |
| 13.1 | Yosys CPU: ALU instance and real ports | 31 |
| 13.2 | Yosys ALU: shared-arithmetic operator detail | 32 |
| 13.3 | Yosys RF: asynchronous memory-read port detail | 32 |
| 13.4 | Yosys PWM: channel-A instance detail | 33 |
| 13.5 | Yosys UART: TX-busy net detail | 33 |
| 14.1 | Multiply and popcount results | 34 |
| 14.2 | Yosys 0.71 resources | 34 |
<!-- figure-list:end -->

<!-- pagebreak -->

### List of Tables

<!-- table-list:start -->
| Table | Title | Page |
| --- | --- | ---: |
| 2.1 | Recorded team roles and confirmation status | 6 |
| 3.1 | Development tools and evidence limitations | 8 |
| 4.1 | As-built processor and programmer model | 9 |
| 5.1 | Frozen instruction-set summary | 10 |
| 5.2 | Branch-condition encoding | 10 |
| 5.3 | Assembler source and emitted instruction words | 10 |
| 6.1 | Per-edge LDI and ADD execution | 11 |
| 6.2 | Per-edge compare and branch execution | 12 |
| 6.3 | Per-edge RAM and delayed-I/O execution | 13 |
| 8.1 | PWM register map and programmed values | 19 |
| 8.2 | CPU issue, acceptance and retirement edges | 20 |
| 8.3 | Integrated PWM output widths measured from the VCD | 20 |
| 8.4 | Period-255 duty sweep measurements | 23 |
| 9.1 | Standard and optional I/O port contracts | 26 |
| 10.1 | Progressive integration checkpoints | 27 |
| 11.1 | Verification oracles and scope | 28 |
| 14.1 | Measured processor execution performance | 34 |
| 14.2 | Generic synthesis resources, not FPGA utilization | 34 |
| 15.1 | Observed defects and verified corrections | 35 |
| 16.1 | Demonstration programs and measured results | 36 |
| 17.1 | Verification conclusions and evidence limits | 37 |
| 20.1 | Primary project and technical sources | 40 |
| 20.2 | Human confirmation and assessment status | 41 |
<!-- table-list:end -->

<!-- pagebreak -->

## 1. Introduction

Digital systems combine state-holding elements with combinational functions. A microprocessor makes that combination programmable: a binary instruction selects operands and actions, while clocked control determines when results become architectural state. DSD-8 is small enough to inspect at each edge but rich enough to demonstrate arithmetic, memory, conditional control and peripheral handshakes.

The course project connects architectural intent to actual Verilog behavior. An assembler's bits must agree with decoder slices; ALU carry conventions must agree with branch software; RAM latency must agree with writeback; and an I/O responder must supply data at the edge the CPU accepts. These interface relationships motivate a layered verification strategy instead of relying on a final LED value alone.

### Motivation and objectives

The objectives are to preserve the frozen sixteen-opcode programmer model; explain every baseline hardware block; verify modules and complete instruction traces; demonstrate RAM, delayed I/O, serial echo and CPU-programmed PWM; and compare synthesized functional behavior with RTL. A reproducible evidence chain is as important as an attractive report.

Academic significance comes from reasoning about state, control, encoding, arithmetic flags and verification oracles. Employer-facing value comes from diagnosable failures, source-backed claims and executable reproduction steps. Neither audience benefits from unsupported hardware statements or inflated test totals.

### Scope and reading sequence

The baseline is a serialized multi-cycle Harvard CPU. Extensions use ordinary port transactions and do not change opcodes. Event handling is polling, not CPU interrupt entry. This report follows introduction/team/objectives/tools/requirements, baseline architecture/ISA/encoding, clock-level execution, modules, PWM/standard I/O, integration/tests/waves, synthesis/performance/bugs/results and limitations.

The deliverable includes digital RTL and functional netlist evidence. The [Artix-7 guide](../docs/ARTIX7_FPGA.md) supplies a Basys 3 pinout and a simulated LED smoke test; Vivado timing and board validation remain pending. The group leader confirmed the contribution and learning summaries on 28 December 2026. Individual signatures, private grading, independent video content review and oral defence require separate confirmation. Chapter 18 lists remaining technical questions.

<!-- pagebreak -->

## 2. Team and Project Planning

The team members are Abdul Wasia (Group Leader), Farooq Ahmed and Muhammad Zuhaib, all of Sukkur IBA University. The baseline processor was provided by the instructor. The group leader confirmed the responsibilities and learning summaries below on 28 December 2026. Git history records change provenance and AI assistance without establishing exclusive authorship.

**Table 2.1 — Recorded team roles and confirmation status.**

| Member | Department and role | Confirmed contribution |
| --- | --- | --- |
| Abdul Wasia | Department of Computer Systems Engineering — Group Leader | Project coordination, system integration, PWM implementation, verification, engineering documentation, dashboard development and GitHub publication. |
| Farooq Ahmed | Department of Computer Systems Engineering | PWM and timer analysis, complementary waveform verification, duty-cycle calculations and peripheral operation. |
| Muhammad Zuhaib | Department of Electrical Engineering | Analysis of the instructor-provided processor architecture, instruction execution, datapath, ALU and control FSM. |

### Individual learning reflections

**Abdul Wasia.** I learned how hardware integration, RTL verification and Yosys synthesis work together. I also developed an understanding of why accurate test accounting and reproducible evidence are essential in engineering.

**Farooq Ahmed.** I learned how counters, comparators and dead-time logic generate complementary PWM signals and prevent output overlap in digital simulation.

**Muhammad Zuhaib.** I learned how assembly instructions travel through the processor's fetch, execute and writeback stages, and how timing diagrams demonstrate correct hardware operation.

The [team record](../docs/TEAM.md) provides role descriptions and supporting evidence. AI-assisted work is acknowledged. Individual signatures and oral-defence completion remain separate confirmation items.

As shown in Figure 2.1, The points are actual delivered Git milestones; they do not reconstruct labour durations, member allocation or an original Gantt schedule.

![Recorded milestone timeline](../docs/assets/engineering/timeline.svg)

**Figure 2.1 — Recorded milestone timeline.** The points are actual delivered Git milestones; they do not reconstruct labour durations, member allocation or an original Gantt schedule.

**Source:** [source-derived architecture and diagram provenance](../docs/assets/engineering/manifest.json) · [RTL](../rtl/dsd8_cpu.v).



### Dependencies and integration strategy

Decoder/ALU/RF/flags/PC/RAM tests precede core integration. Trace-verified CPU behavior precedes real ROM/bus tests. Peripheral unit contracts precede CPU programming/readback. Serial wires and full-system side effects precede documentation claims. Generic netlist execution follows synthesis, because structural success alone cannot establish correct ROM initialization.

The specification's W11–W16 milestones are relative weeks; absolute planning dates and historical task durations are unrecorded. A genuine Gantt can be completed only from team records. This evidence-backed milestone view is the honest available substitute. Individual signatures and final oral-defence completion remain to be confirmed.

<!-- pagebreak -->

## 3. Tools and Development Platforms

The local workflow uses Windows, VS Code, Python, Icarus, GTKWave, Git and Yosys. The team repository hosts GitHub Actions and the public site; the instructor review is separate. Recorded command logs and source hashes identify the verification environment.

**Table 3.1 — Development tools and evidence limitations.**
| Tool / status | Licensing and accessibility | Debugging / performance / learning trade-off |
| --- | --- | --- |
| Icarus — used | Open-source GPL toolchain; lightweight local install | Event-driven simulation and VCD support; straightforward student benches; not the fastest large-design simulator |
| GTKWave — used | Open-source GPL viewer; local GUI | Hierarchical signals, hex buses and edge inspection; requires meaningful layouts/time windows |
| Yosys — used | Open-source ISC framework; optional YoWASP distribution | Inspectable synthesis passes/JSON/DOT; generic flow is not vendor timing or FPGA mapping |
| Python — used | PSF/open-source; standard library for runners/server | Readable automation, golden tools and evidence measurement; not a hardware execution engine |
| VS Code — environment | Code-OSS MIT; Microsoft distribution has separate product terms | Editing/integration aids; does not itself simulate RTL |
| Git / GitHub — used | Git GPLv2; GitHub hosted service terms | Versioned provenance and CI; Git authorship alone does not prove personal effort |
| OpenCode / AI — used | Harness/provider terms depend on installation | Assists implementation/documentation; outputs require source review and real tests |
| ModelSim / Questa — alternative | Commercial tool, educational editions depend on availability | Rich simulator/debug coverage; licensing/setup heavier; not used for these results |
| Verilator — alternative | Open source LGPL/Artistic options | Fast compiled simulation/style diagnostics; different timing/model workflow; no local Verilator pass claimed |
| EDA Playground — alternative | Hosted service; simulator availability/terms vary | Useful small shared examples; network/session dependence; no campaign here |

Icarus fits the supplied event-driven benches and golden traces. GTKWave gives direct VCD inspection without a commercial GUI. Yosys makes synthesis transformations and initialized-ROM failures visible. Python minimizes setup and keeps commands reproducible. Alternatives are discussed for trade-offs, not claimed as tools used by students without evidence.

The project's Icarus “lint” is syntax/elaboration, not Verilator -Wall. Retained source-verified Yosys show graphs are rendered with Graphviz WebAssembly from exact emitted DOT. PDF rendering is optional ReportLab/PyMuPDF; it is independent of RTL verification.

<!-- pagebreak -->

## 4. Baseline DSD-8 Architecture

### System requirements and programmer model

Requirements come from the original specification, especially R1–R25 [R1]. The [clause matrix](../docs/FINAL_SPEC_COMPLIANCE_MATRIX.md) retains interface exceptions instead of claiming unconditional compliance.

The instructor-provided course baseline defines the DSD-8 ISA, required processor contract and reference tools; the RTL preserves that contract. Repository-level project extensions add complementary PWM, event/timer integration and serial-capable wrappers. This scope distinction describes repository features, not individual authorship; see the [team record](../docs/TEAM.md).

**Table 4.1 — As-built processor and programmer model.**
| Property | As-built contract |
| --- | --- |
| Data / instruction / PC | 8 / 16 / 9 bits |
| Register file | Eight writable 8-bit registers, including R0 |
| Instruction memory | 512×16 ROM, word addresses 000–1FF |
| Data RAM | 256×8 bytes, addresses 00–FF |
| I/O | Separate 256-port byte address space, request/ready acceptance |
| Flags | Z, N, C, V; subtraction carry 1 means no borrow |
| Controller/reset | FETCH, EXECUTE, IO_WAIT, WRITEBACK, HALTED; synchronous active-low reset |

As shown in Figure 4.1, ROM feeds the CPU instruction input; RAM is inside the core, while standard and optional devices occupy separate port windows.

![Complete system and wrapper boundaries](../docs/assets/engineering/system.svg)

**Figure 4.1 — Complete system and wrapper boundaries.** ROM feeds the CPU instruction input; RAM is inside the core, while standard and optional devices occupy separate port windows.

**Source:** [source-derived architecture and diagram provenance](../docs/assets/engineering/manifest.json) · [RTL](../rtl/dsd8_cpu.v).



PC selects a ROM word. FETCH captures IR and a PC tag. Decoder slices select register operands and immediate/branch fields. The ALU, RAM or accepted I/O byte feeds writeback. Controller enables commit RF/flags/RAM/PC at the correct edge. IN/OUT address ports, not RAM, so address 40 has different meanings in the two spaces.

`dsd8_top` combines ROM/CPU/standard I/O. `dsd8_interrupt_top` adds events/PWM. `dsd8_uart_top` exposes real serial pins because the frozen original top has none. These are distinct existing shells, not an asserted all-feature physical board. Nominal instructions consume three active edges; waits add edges without retirement.

<!-- pagebreak -->

## 5. Instruction Set Architecture

The ISA is explained before any timing figure. Instruction words are 16 bits; opcode[15:12] selects one of 16 values. Decoder fields overlap: rd/cond[11:9], rs1[8:6], rs2[5:3], imm8/port[7:0], addr9[8:0], direction[8]. The opcode determines which slices have meaning; reserved bits are emitted as zero by the assembler.

**Table 5.1 — Frozen instruction-set summary.**
| Opcode | Mnemonic / category | Effect |
| --- | --- | --- |
| 0 | NOP | Advance PC; preserve flags |
| 1 | LDI | imm8→rd; preserve flags |
| 2 / 3 | LD / ST | RAM[rs1]→rd / rd→RAM[rs1] |
| 4 / 5 | ADD / SUB | Byte arithmetic result and ZNCV |
| 6 / 7 / 8 | AND / OR / XOR | Logic result; flags update, C/V clear |
| 9 / A | SHL / SHR | Logical shift; shifted bit→C |
| B | CMP | Subtract for flags; no RF write |
| C / D | JMP / Bcc | Absolute addr9; branch condition selects one flag |
| E | IN / OUT | dir 0 read, dir 1 write; flags preserved |
| F | HLT | Retire once, hold PC, suppress later CPU writes |

**Table 5.2 — Branch-condition encoding.**
| cond | Branch predicate |
| --- | --- |
| 000 / 001 | BEQ Z / BNE not Z |
| 010 / 011 | BCS C / BCC not C |
| 100 / 101 | BMI N / BPL not N |
| 110 / 111 | BVS V / BVC not V |

C and V are different: SUB/CMP carry denotes no unsigned borrow; signed less-than requires N xor V. CMP cannot be treated as an RF write. R0 is writable, SHR zero-fills, and there is no hardware multiply/call/IRQ. MOV is an assembler convenience expanding to OR and changes flags.

### Actual assembler example

**Table 5.3 — Assembler source and emitted instruction words.**
| Address | Source from sim/ldi_add.asm | Actual word |
| --- | --- | --- |
| 000 | LDI R1, 5 | 1205 |
| 001 | LDI R2, 3 | 1403 |
| 002 | ADD R3, R1, R2 | 4650 |
| 003 | HLT | F000 |

`1205=(1<<12)|(1<<9)|05`; `4650=(4<<12)|(3<<9)|(1<<6)|(2<<3)`. The words are checked against the project assembler and fresh VCD fetch records, not typed into a decorative waveform. Assembly source/image links and the frozen reference tools are in Appendix B.

<!-- pagebreak -->

## 6. Clock-Level Instruction Execution

### 6.1. LDI and ADD: from source to committed state

The exact program is `LDI R1,5; LDI R2,3; ADD R3,R1,R2; HLT`, encoded 1205/1403/4650/F000. PC 000 selects 1205; decoder chooses opcode 1, rd 1, imm 05. FETCH latches IR, EXECUTE advances, and WRITEBACK selects immediate mux2. ADD later selects RF operands 05/03, result 08 and ZNCV 0000. The table contains every active edge, derived from the fresh VCD rather than an idealized three-box sketch.

**Table 6.1 — Per-edge LDI and ADD execution.**
| Clock / ns | PC / HEX | FSM | Register / flags | Memory or I/O | Observed result |
| --- | --- | --- | --- | --- | --- |
| 1 / 35 | 000 / 1205 | FETCH | -; 0000->0000 | - | → EXECUTE |
| 2 / 45 | 000 / 1205 | EXECUTE | -; 0000->0000 | - | → WRITEBACK |
| 3 / 55 | 000 / 1205 | WRITEBACK | R1: 00->05; 0000->0000 | - | commit → 001 |
| 4 / 65 | 001 / 1403 | FETCH | -; 0000->0000 | - | → EXECUTE |
| 5 / 75 | 001 / 1403 | EXECUTE | -; 0000->0000 | - | → WRITEBACK |
| 6 / 85 | 001 / 1403 | WRITEBACK | R2: 00->03; 0000->0000 | - | commit → 002 |
| 7 / 95 | 002 / 4650 | FETCH | -; 0000->0000 | - | → EXECUTE |
| 8 / 105 | 002 / 4650 | EXECUTE | -; 0000->0000 | - | → WRITEBACK |
| 9 / 115 | 002 / 4650 | WRITEBACK | R3: 00->08; 0000->0000 | - | commit → 003 |
| 10 / 125 | 003 / F000 | FETCH | -; 0000->0000 | - | → EXECUTE |
| 11 / 135 | 003 / F000 | EXECUTE | -; 0000->0000 | - | → WRITEBACK |
| 12 / 145 | 003 / F000 | WRITEBACK | -; 0000->0000 | - | commit → 003 |

Register state shown is after the edge; FSM is the state sampled before that edge. LDI R1 commits at 55 ns, R2 at 85 ns, ADD R3 at 115 ns, HLT at 145 ns. The nominal three-edge cost gives 12 clocks / 4 retirements = CPI 3. Reset/drain edges are excluded.

As shown in Figure 6.1, 05 and 03 reach the combinational ALU before the 115 ns edge; only the write-enable/retire edge makes 08 architectural state.

![ADD instruction operand/result/writeback](../docs/assets/screenshots/add-detail.png)

**Figure 6.1 — ADD instruction operand/result/writeback.** 05 and 03 reach the combinational ALU before the 115 ns edge; only the write-enable/retire edge makes 08 architectural state.

**Source:** [tb/tb_dsd8_top.v](../tb/tb_dsd8_top.v) · [actual VCD](../docs/evidence/final-session/waves/tb_dsd8_top_ldi_add.vcd.gz) · [run/signals/hashes](../docs/assets/screenshots/manifest.json).

<!-- pagebreak -->

### 6.2. CMP, conditional branch and loop

The loop loads R1=3, R2=0, R3=1. Each iteration increments R2, decrements R1, compares R1 with reset-zero R0, then executes BNE 003. Its actual words at 003–006 are 4498, 5258, B040, D203. CMP's ALU result changes ZNCV but never writes an RF destination. BNE uses Z from that committed comparison and preserves flags.

**Table 6.2 — Per-edge compare and branch execution.**
| Clock / ns | PC / HEX | FSM | Register / flags | Memory or I/O | Observed result |
| --- | --- | --- | --- | --- | --- |
| 16 / 185 | 005 / B040 | FETCH | -; 0010->0010 | - | → EXECUTE |
| 17 / 195 | 005 / B040 | EXECUTE | -; 0010->0010 | - | → WRITEBACK |
| 18 / 205 | 005 / B040 | WRITEBACK | -; 0010->0010 | - | commit → 006 |
| 19 / 215 | 006 / D203 | FETCH | -; 0010->0010 | - | → EXECUTE |
| 20 / 225 | 006 / D203 | EXECUTE | -; 0010->0010 | - | → WRITEBACK |
| 21 / 235 | 006 / D203 | WRITEBACK | -; 0010->0010 | - | commit → 003 |
| 28 / 305 | 005 / B040 | FETCH | -; 0010->0010 | - | → EXECUTE |
| 29 / 315 | 005 / B040 | EXECUTE | -; 0010->0010 | - | → WRITEBACK |
| 30 / 325 | 005 / B040 | WRITEBACK | -; 0010->0010 | - | commit → 006 |
| 31 / 335 | 006 / D203 | FETCH | -; 0010->0010 | - | → EXECUTE |
| 32 / 345 | 006 / D203 | EXECUTE | -; 0010->0010 | - | → WRITEBACK |
| 33 / 355 | 006 / D203 | WRITEBACK | -; 0010->0010 | - | commit → 003 |
| 40 / 425 | 005 / B040 | FETCH | -; 1010->1010 | - | → EXECUTE |
| 41 / 435 | 005 / B040 | EXECUTE | -; 1010->1010 | - | → WRITEBACK |
| 42 / 445 | 005 / B040 | WRITEBACK | -; 1010->1010 | - | commit → 006 |
| 43 / 455 | 006 / D203 | FETCH | -; 1010->1010 | - | → EXECUTE |
| 44 / 465 | 006 / D203 | EXECUTE | -; 1010->1010 | - | → WRITEBACK |
| 45 / 475 | 006 / D203 | WRITEBACK | -; 1010->1010 | - | commit → 007 |

The three CMP/BNE pairs above include all their FETCH/EXECUTE/WRITEBACK edges. PC loads 003 twice and advances 007 after the final zero comparison. Final R1=00, R2=03 follows 16 retirements / 48 edges. Flags at compare writeback are forwarded into the retirement record before nonblocking storage updates settle.

As shown in Figure 6.2, The last two iterations expose the control dependency from comparison flags to pc_load and the final loop exit.

![CMP/BNE: taken, taken, fall-through](../docs/assets/screenshots/branch-detail.png)

**Figure 6.2 — CMP/BNE: taken, taken, fall-through.** The last two iterations expose the control dependency from comparison flags to pc_load and the final loop exit.

**Source:** [tb/tb_dsd8_top.v](../tb/tb_dsd8_top.v) · [actual VCD](../docs/evidence/final-session/waves/tb_dsd8_top_compare_loop.vcd.gz) · [run/signals/hashes](../docs/assets/screenshots/manifest.json).

<!-- pagebreak -->

### 6.3. RAM, I/O and SLOW_ECHO

Walkthrough ST uses word 3800: address from R0=2A and data from rd=R4=05. The 205 ns edge writes RAM 2A. Word 2A00 then selects LD R5, [R0] and commits 05 at 235 ns. Opcode E uses rd as the OUT source and a separate direction bit; RAM and port 40 cannot alias.

**Table 6.3 — Per-edge RAM and delayed-I/O execution.**
| Clock / ns | PC / HEX | FSM | Register / flags | Memory or I/O | Observed result |
| --- | --- | --- | --- | --- | --- |
| 16 / 185 | 005 / 3800 | FETCH | -; 0010->0010 | - | → EXECUTE |
| 17 / 195 | 005 / 3800 | EXECUTE | -; 0010->0010 | - | → WRITEBACK |
| 18 / 205 | 005 / 3800 | WRITEBACK | -; 0010->0010 | [2A]=05 | commit → 006 |
| 19 / 215 | 006 / 2A00 | FETCH | -; 0010->0010 | - | → EXECUTE |
| 20 / 225 | 006 / 2A00 | EXECUTE | -; 0010->0010 | - | → WRITEBACK |
| 21 / 235 | 006 / 2A00 | WRITEBACK | R5: 00->05; 0010->0010 | - | commit → 007 |
| 29 / 315 | 00A / EB40 | EXECUTE | -; 1010->1010 | OUT 40=05 ready=0 | → IO_WAIT |
| 30 / 325 | 00A / EB40 | IO_WAIT | -; 1010->1010 | OUT 40=05 ready=1 | → WRITEBACK |
| 31 / 335 | 00A / EB40 | WRITEBACK | -; 1010->1010 | - | commit → 00B |
| 33 / 355 | 00B / EC40 | EXECUTE | -; 1010->1010 | IN 40=05 ready=0 | → IO_WAIT |
| 34 / 365 | 00B / EC40 | IO_WAIT | -; 1010->1010 | IN 40=05 ready=0 | → IO_WAIT |
| 35 / 375 | 00B / EC40 | IO_WAIT | -; 1010->1010 | IN 40=05 ready=1 | → WRITEBACK |
| 36 / 385 | 00B / EC40 | WRITEBACK | R6: 00->05; 1010->1010 | - | commit → 00C |

Requests are the actual io_rd/io_wr signals. IO_WAIT retains PC/IR and direction/port/data while ready is 0. The accepting IN edge captures io_rdata into io_sample; RF writeback occurs later. A read-to-clear responder may change data immediately after acceptance, so live bus data is not valid writeback storage. Current walkthrough totals 45 edges / 14 retirements / 3 stalls, distinct from the historical 47/5 capture.

As shown in Figure 6.3, Wait edges perform no architectural write, while the accepted byte is held for later writeback.

![Pre-ack delayed I/O acceptance](../docs/assets/screenshots/handshake-detail.png)

**Figure 6.3 — Pre-ack delayed I/O acceptance.** Wait edges perform no architectural write, while the accepted byte is held for later writeback.

**Source:** [tb/tb_dsd8_top.v](../tb/tb_dsd8_top.v) · [actual VCD](../docs/evidence/final-session/waves/tb_dsd8_top_walkthrough.vcd.gz) · [run/signals/hashes](../docs/assets/screenshots/manifest.json).

<!-- pagebreak -->

## 7. CPU Hardware Modules

### Program counter

Inputs clk/rst_n, pc_en/pc_load and 9-bit target drive the 9-bit PC output. Synchronous reset clears PC; enable selects hold versus update, and load selects target versus increment. The unit waveform includes load/hold and 1FF wrap

**Verilog source:** [rtl/prog_counter.v, lines 19–26](../rtl/prog_counter.v#L19).

```verilog
19:     always @(posedge clk) begin
20:         if (!rst_n) begin
21:             pc <= 9'b0;
22:         end else if (pc_en) begin
23:             if (pc_load)
24:                 pc <= branch_addr;
25:             else
26:                 pc <= pc + 9'b1;
```

**Check:** [tb_prog_counter](../tb/tb_prog_counter.v). As shown in Figure 7.1, The unit waveform includes load/hold and 1FF wrap.

![Program counter hardware behavior](../docs/assets/screenshots/pc-detail.png)

**Figure 7.1 — Program counter hardware behavior.** The unit waveform includes load/hold and 1FF wrap.

**Source:** [tb/tb_prog_counter.v](../tb/tb_prog_counter.v) · [actual VCD](../docs/evidence/final-session/waves/tb_prog_counter.vcd.gz) · [run/signals/hashes](../docs/assets/screenshots/manifest.json).

### Instruction memory

Inputs clk compatibility and 9-bit address produce a 16-bit combinational ROM word. IMAGE initializes 512 words; there is no CPU write or runtime reset port. The sparse endpoint bench shows data changing without a clock edge

**Verilog source:** [rtl/instr_memory.v, lines 23–28](../rtl/instr_memory.v#L23).

```verilog
23:     initial begin
24: `ifdef SYNTHESIS
25:         // FPGA/generic synthesis consumes a fixed image at elaboration.
26:         // Use a padded 512-word image: procedural zero-fill can override
27:         // readmemh initialization during memory lowering in synthesis.
28:         $readmemh(IMAGE, mem);
```

**Check:** [tb_instr_memory](../tb/tb_instr_memory.v). As shown in Figure 7.2, The sparse endpoint bench shows data changing without a clock edge.

![Instruction memory hardware behavior](../docs/assets/screenshots/rom-detail.png)

**Figure 7.2 — Instruction memory hardware behavior.** The sparse endpoint bench shows data changing without a clock edge.

**Source:** [tb/tb_instr_memory.v](../tb/tb_instr_memory.v) · [actual VCD](../docs/evidence/final-session/waves/tb_instr_memory.vcd.gz) · [run/signals/hashes](../docs/assets/screenshots/manifest.json).

<!-- pagebreak -->

### Instruction decoder

The 16-bit IR input is sliced into opcode/register/immediate/branch/condition/port fields; combinational logic has no reset state. Overlapping fields are meaningful only under the selected opcode. The waveform checks actual worked encodings

**Verilog source:** [rtl/instr_decoder.v, lines 24–30](../rtl/instr_decoder.v#L24).

```verilog
24:     assign opcode = instr[15:12];
25:     assign rd     = instr[11:9];
26:     assign rs1    = instr[8:6];
27:     assign rs2    = instr[5:3];
28:     assign imm8   = instr[7:0];
29:     assign addr9  = instr[8:0];
30:     assign cond   = instr[11:9];
```

**Check:** [tb_instr_decoder](../tb/tb_instr_decoder.v). As shown in Figure 7.3, The waveform checks actual worked encodings.

![Instruction decoder hardware behavior](../docs/assets/screenshots/decode-detail.png)

**Figure 7.3 — Instruction decoder hardware behavior.** The waveform checks actual worked encodings.

**Source:** [tb/tb_instr_decoder.v](../tb/tb_instr_decoder.v) · [actual VCD](../docs/evidence/final-session/waves/tb_instr_decoder.vcd.gz) · [run/signals/hashes](../docs/assets/screenshots/manifest.json).

### Register file

Two 3-bit read selectors produce byte outputs; one wa/wd/we port writes on the edge. Reset clears all eight registers, including writable R0. Before an edge reads show old data; settled outputs show the new stored byte

**Verilog source:** [rtl/register_file.v, lines 25–27](../rtl/register_file.v#L25).

```verilog
25:     // Combinational reads — return OLD value on simultaneous read/write
26:     assign rd1 = regs[ra1];
27:     assign rd2 = regs[ra2];
```

**Check:** [tb_register_file](../tb/tb_register_file.v). As shown in Figure 7.4, Before an edge reads show old data; settled outputs show the new stored byte.

![Register file hardware behavior](../docs/assets/screenshots/rf-detail.png)

**Figure 7.4 — Register file hardware behavior.** Before an edge reads show old data; settled outputs show the new stored byte.

**Source:** [tb/tb_register_file.v](../tb/tb_register_file.v) · [actual VCD](../docs/evidence/final-session/waves/tb_register_file.vcd.gz) · [run/signals/hashes](../docs/assets/screenshots/manifest.json).

<!-- pagebreak -->

### Arithmetic logic unit

Byte inputs a/b and opcode select a byte result and ZNCV. Combinational defaults prevent inferred state; the shared widened expression handles ADD/SUB/CMP. No clock/reset input is needed. Carry and signed overflow are checked independently

**Verilog source:** [rtl/alu.v, lines 25–28](../rtl/alu.v#L25).

```verilog
25:     // Single 9-bit adder for ADD, SUB, and CMP (Requirement R15)
26:     wire       is_sub = (op == 4'h5 || op == 4'hB);
27:     wire [7:0] b_mux  = is_sub ? ~b : b;
28:     wire [8:0] adder_sum = {1'b0, a} + {1'b0, b_mux} + {8'b0, is_sub};
```

**Check:** [tb_alu](../tb/tb_alu.v). As shown in Figure 7.5, Carry and signed overflow are checked independently.

![Arithmetic logic unit hardware behavior](../docs/assets/screenshots/alu-detail.png)

**Figure 7.5 — Arithmetic logic unit hardware behavior.** Carry and signed overflow are checked independently.

**Source:** [tb/tb_alu.v](../tb/tb_alu.v) · [actual VCD](../docs/evidence/final-session/waves/tb_alu.vcd.gz) · [run/signals/hashes](../docs/assets/screenshots/manifest.json).

### Flags register

Clock/rst_n, flags_we and 4-bit flags_in control ZNCV storage. Reset wins, disabled cycles hold state, and only the eight flag-setting opcode classes assert its enable. The waveform distinguishes hold from capture

**Verilog source:** [rtl/flags_reg.v, lines 18–23](../rtl/flags_reg.v#L18).

```verilog
18:     always @(posedge clk) begin
19:         if (!rst_n) begin
20:             flags_out <= 4'b0000;
21:         end else if (flags_we) begin
22:             flags_out <= flags_in;
23:         end
```

**Check:** [tb_flags_reg](../tb/tb_flags_reg.v). As shown in Figure 7.6, The waveform distinguishes hold from capture.

![Flags register hardware behavior](../docs/assets/screenshots/flags-detail.png)

**Figure 7.6 — Flags register hardware behavior.** The waveform distinguishes hold from capture.

**Source:** [tb/tb_flags_reg.v](../tb/tb_flags_reg.v) · [actual VCD](../docs/evidence/final-session/waves/tb_flags_reg.vcd.gz) · [run/signals/hashes](../docs/assets/screenshots/manifest.json).

<!-- pagebreak -->

### Control unit

Latched opcode/condition, ZNCV and io_ready select state and write enables. Active-low synchronous reset returns FETCH. States 0/1/2/3/4 mean FETCH/EXECUTE/IO_WAIT/WRITEBACK/HALTED. Requests persist through wait; HLT retires once

**Verilog source:** [rtl/control_unit.v, lines 51–56](../rtl/control_unit.v#L51).

```verilog
51:     // FSM states
52:     localparam S_FETCH     = 3'd0;
53:     localparam S_EXECUTE   = 3'd1;
54:     localparam S_IO_WAIT   = 3'd2;
55:     localparam S_WRITEBACK = 3'd3;
56:     localparam S_HALTED    = 3'd4;
```

**Check:** [tb_control_unit](../tb/tb_control_unit.v). As shown in Figure 7.7, Requests persist through wait; HLT retires once.

![Control unit hardware behavior](../docs/assets/screenshots/control-detail.png)

**Figure 7.7 — Control unit hardware behavior.** Requests persist through wait; HLT retires once.

**Source:** [tb/tb_control_unit.v](../tb/tb_control_unit.v) · [actual VCD](../docs/evidence/final-session/waves/tb_control_unit.vcd.gz) · [run/signals/hashes](../docs/assets/screenshots/manifest.json).

### Data memory

Byte address/wdata and we feed 256 bytes with combinational rdata. Reset clears every byte; an enabled edge writes only the selected location. This reset extension resolves functional clearing but still needs instructor interface confirmation

**Verilog source:** [rtl/data_memory.v, lines 25–31](../rtl/data_memory.v#L25).

```verilog
25:     always @(posedge clk) begin
26:         if (!rst_n) begin
27:             for (i = 0; i < 256; i = i + 1)
28:                 mem[i] <= 8'b0;
29:         end else if (we) begin
30:             mem[addr] <= wdata;
31:         end
```

**Check:** [tb_data_memory](../tb/tb_data_memory.v). As shown in Figure 7.8, This reset extension resolves functional clearing but still needs instructor interface confirmation.

![Data memory hardware behavior](../docs/assets/screenshots/unit-ram-detail.png)

**Figure 7.8 — Data memory hardware behavior.** This reset extension resolves functional clearing but still needs instructor interface confirmation.

**Source:** [tb/tb_data_memory.v](../tb/tb_data_memory.v) · [actual VCD](../docs/evidence/final-session/waves/tb_data_memory.vcd.gz) · [run/signals/hashes](../docs/assets/screenshots/manifest.json).

<!-- pagebreak -->

### CPU integration and I/O bus

The CPU joins PC/IR/decoder/RF/ALU/flags/RAM/control. RF operand 2 selects rd for ST/OUT; ordinary ALU operations select rs2. The four-way writeback mux selects ALU, RAM, immediate, accepted-I/O. The exact accepting-data logic below is the regression-protected fix for B05.

**Verilog source:** [rtl/dsd8_cpu.v, lines 182–186](../rtl/dsd8_cpu.v#L182).

```verilog
182:     reg [7:0] io_sample;
183:     always @(posedge clk) begin
184:         if (!rst_n) io_sample <= 8'h00;
185:         else if (io_rd && io_ready) io_sample <= io_rdata;
186:     end
```

As shown in Figure 7.9, The handshake bench supplies A6 at acceptance and DE later; the accepted byte must survive through writeback.

![CPU accepts volatile input exactly once](../docs/assets/screenshots/response-detail.png)

**Figure 7.9 — CPU accepts volatile input exactly once.** The handshake bench supplies A6 at acceptance and DE later; the accepted byte must survive through writeback.

**Source:** [tb/tb_cpu_handshake.v](../tb/tb_cpu_handshake.v) · [actual VCD](../docs/evidence/final-session/waves/tb_cpu_handshake.vcd.gz) · [run/signals/hashes](../docs/assets/screenshots/manifest.json).



The bus takes address/write data/requests and returns read data/ready; physical-style inputs/outputs include switches, buttons, LEDs, segments and serial pins. Reset clears its storage and blanks display. Its combinational ready expression is request-qualified; the volatile byte is stored in the CPU rather than requiring every peripheral to hold it longer.

**Verilog source:** [rtl/io_bus.v, lines 53–56](../rtl/io_bus.v#L53).

```verilog
53:     // Delay is selected before acknowledgment, isolated to port 40. Zero
54:     // accepts immediately; each other transfer has exactly 1..7 wait edges.
55:     assign io_ready = request && (!slow_selected ||
56:         (slow_busy ? slow_delay_counter == 0 : echo_prng[2:0] == 0));
```

**Checks:** [bus bench](../tb/tb_io_bus.v), [standard bench](../tb/tb_standard_io.v), [top bench](../tb/tb_dsd8_top.v). [Actual bus waveform](../docs/assets/screenshots/io-detail.png) and Chapter 6 demonstrate request/response timing.

### Top-level contracts

The core exposes instruction address/data and I/O plus an ordered retirement interface. Baseline/serial/extended wrappers reset synchronously but instantiate different peripherals/pins. A low request gap is not required by the bus. Leaf optional blocks advertise readiness; wrapper selection prevents unrelated leaf data from becoming an acknowledgment. None of the wrappers adds a CPU interrupt pin or changes the ISA.

### State machines and sequential control

The CPU and UART RX have explicit five-state and four-state FSMs. UART TX, PWM phase/dead-time, event timers and SLOW_ECHO use counters, shift registers or flags, not additional enum FSMs. Moore outputs depend on state; Mealy outputs may also depend on inputs. CPU outputs decode state and latched instruction fields, with branch control also using flags.

The eight [source-linked diagrams](../dashboard/analysis.html#moore-mealy) distinguish these controls and document transitions/resets: [Moore/Mealy](../docs/assets/fsm/moore-mealy.svg), [CPU](../docs/assets/fsm/cpu-controller.svg), [UART RX](../docs/assets/fsm/uart-rx.svg), [UART TX](../docs/assets/fsm/uart-tx.svg), [PWM phase](../docs/assets/fsm/pwm-phase.svg), [PWM dead-time](../docs/assets/fsm/pwm-deadtime.svg), [event timers](../docs/assets/fsm/event-timers.svg), and [SLOW_ECHO](../docs/assets/fsm/slow-echo.svg). Synchronous active-low reset returns the CPU to FETCH, resets serial/peripheral outputs and counters, clears event state, and seeds the echo PRNG to 1.

<!-- pagebreak -->

## 8. PWM Add-On: From ISA Instruction to Two Timed Outputs

The end-to-end question is simple: how does the unchanged DSD-8 execute a short program that configures two independent complementary PWM outputs? The path is visible at each layer: source assembly, checked-in HEX, the `OUT` request/acceptance edge, decoded port registers, the two phase counters, comparator decisions, dead-time blanking and the resulting pins. No new CPU instruction is introduced.

The block diagram below is a conventional explanatory model, not a waveform, synthesis graph or power-stage design. It defines the counter/comparator vocabulary used to explain the measured implementation.

As shown in Figure 8.1, The explanatory path separates period counting, the duty comparison and complementary break-before-make logic; the following evidence checks the actual implementation rather than assuming the model is the RTL.

![Conventional counter/comparator PWM model](../docs/assets/engineering/pwm-model.svg)

**Figure 8.1 — Conventional counter/comparator PWM model.** The explanatory path separates period counting, the duty comparison and complementary break-before-make logic; the following evidence checks the actual implementation rather than assuming the model is the RTL.

**Source:** [author-drawn conventional digital model](../docs/assets/engineering/pwm-model.svg) · [implemented RTL for comparison](../rtl/pwm_controller.v) · [diagram source/hash provenance](../docs/assets/engineering/manifest.json); explanatory only, not simulation evidence.



### CPU program and configuration

The CPU programs both channels while disabled, then enables them together. These source lines are from the actual integration program. The words are verified against its checked-in HEX: PC 001 contains `E161` (`OUT 0x61,R0`), and PC 013 contains `ED60` (`OUT 0x60,R6`).

**Assembly source:** [sim/interrupt_smoke.asm, lines 5–25](../sim/interrupt_smoke.asm#L5).

```asm
5: LDI R0, 0x10
6: OUT 0x61, R0
7: LDI R0, 6
8: OUT 0x63, R0
9: LDI R0, 0
10: OUT 0x62, R0
11: OUT 0x64, R0
12: LDI R0, 1
13: OUT 0x65, R0
14:
15: LDI R0, 0x18
16: OUT 0x66, R0
17: LDI R0, 9
18: OUT 0x68, R0
19: LDI R0, 0
20: OUT 0x67, R0
21: OUT 0x69, R0
22: LDI R0, 2
23: OUT 0x6A, R0
24: LDI R6, 3
25: OUT 0x60, R6
```

**Table 8.1 — PWM register map and programmed values.**
| Port(s) | Field | Programmed value |
| --- | --- | --- |
| 60 | Enable mask: bit 0 A, bit 1 B | 03 (both enabled) |
| 61/62 | A period, low/high | 10 00 = 16 clocks |
| 63/64 | A duty, low/high | 06 00 = 6 clocks |
| 65 | A dead-time | 01 clock |
| 66/67 | B period, low/high | 18 00 = 24 clocks |
| 68/69 | B duty, low/high | 09 00 = 9 clocks |
| 6A | B dead-time | 02 clocks |

The eleven-byte readback at RAM F0–FA is `10 00 06 00 01 18 00 09 00 02 03`. It establishes that the CPU can program and read both configurations; it is not, by itself, proof of PWM output timing.

### A bus write is not the same event as instruction retirement

The VCD shows `OUT 0x61,R0` request asserted from 65 ns and accepted at the 75 ns active edge (`io_port=61`, `io_wdata=10`, `io_wr=1`, `io_ready=1` immediately before sampling). That instruction retires at 85 ns. The enable write `OUT 0x60,R6` is similarly accepted at 615 ns and retires at 625 ns. The table records the clock-ledger state at each edge; request acceptance and CPU retirement are distinct events.

**Table 8.2 — CPU issue, acceptance and retirement edges.**
| Clock / ns | PC / HEX | FSM | Register / flags | Memory or I/O | Observed result |
| --- | --- | --- | --- | --- | --- |
| 4 / 65 | 001 / E161 | FETCH | -; 0000->0000 | - | → EXECUTE |
| 5 / 75 | 001 / E161 | EXECUTE | -; 0000->0000 | OUT 61=10 ready=1 | → WRITEBACK |
| 6 / 85 | 001 / E161 | WRITEBACK | -; 0000->0000 | - | commit → 002 |
| 58 / 605 | 013 / ED60 | FETCH | -; 0000->0000 | - | → EXECUTE |
| 59 / 615 | 013 / ED60 | EXECUTE | -; 0000->0000 | OUT 60=03 ready=1 | → WRITEBACK |
| 60 / 625 | 013 / ED60 | WRITEBACK | -; 0000->0000 | - | commit → 014 |

The same captured CPU sequence reads all eleven bytes back, stores them in RAM F0–FA and later uses the timer's sticky status while both phase engines continue to run. The table below counts complete output intervals directly from the integrated raw VCD, not from requested duty alone.

**Table 8.3 — Integrated PWM output widths measured from the VCD.**
| Channel | P / D / T (clocks) | Measured high | Measured low | Both off | Period |
| --- | --- | --- | --- | --- | --- |
| A | 16 / 6 / 1 | 5 clocks | 9 clocks | 2 clocks | 160 ns |
| B | 24 / 9 / 2 | 7 clocks | 13 clocks | 4 clocks | 240 ns |

The raw waveform shows A high for 50 ns, low for 90 ns, and both-off gaps of 10 ns at each transition. B is high for 70 ns, low for 130 ns, with 20 ns both-off at each transition. These observations match the corresponding whole-clock counts and the stable-intermediate-duty relation. Source: the [integrated VCD](../docs/evidence/final-session/waves/tb_dsd8_interrupt_top.vcd.gz), independently checked by the documentation validator.

As shown in Figure 8.2, Ordinary OUT writes port 60 with 03 and later IN retrieves configuration while registered PWM outputs run.

![CPU writes enables and reads PWM settings](../docs/assets/screenshots/configure-detail.png)

**Figure 8.2 — CPU writes enables and reads PWM settings.** Ordinary OUT writes port 60 with 03 and later IN retrieves configuration while registered PWM outputs run.

**Source:** [tb/tb_dsd8_interrupt_top.v](../tb/tb_dsd8_interrupt_top.v) · [actual VCD](../docs/evidence/final-session/waves/tb_dsd8_interrupt_top.vcd.gz) · [run/signals/hashes](../docs/assets/screenshots/manifest.json).

<!-- pagebreak -->

### 8.1. Counter/comparator, blanking and autonomous operation

The conventional edge-aligned model assumes a stable period P, a counter that advances once per clock and wraps at the period boundary, and a comparator that requests the active side while phase < D. Its ideal single-ended duty fraction is D/P and its frequency is f_clk/P. This mathematical model does not describe analog voltage, a load, a gate driver or switching safety.

The implementation adds registered complementary outputs and a break-before-make interval. A zero period, zero duty or disabled channel holds both outputs low; D≥P requests the high side after startup blanking. When the desired side changes, the controller first drives both pins low, remembers the requested side and waits for the dead-time counter. For stable 0<D<P and T<min(D, P−D), the measured active widths follow high=D−T, low=P−D−T, with two T-clock blank intervals per period.

The RTL's actual desired-side comparison is:

**Verilog source:** [rtl/pwm_controller.v, lines 123–124](../rtl/pwm_controller.v#L123).

```verilog
123:     wire desired_high = (duty != 16'h0000) &&
124:                         ((duty >= period) || (phase_count < duty));
```

The phase counter wraps when it reaches period−1 (source lines 142–145); the stateful blanking and output selection follow in lines 147–172 of [`pwm_controller.v`](../rtl/pwm_controller.v). In the integrated run, B's P24/D9/T2 setting therefore gives seven high, thirteen low and four both-off clocks, as independently recounted from the raw VCD. Long dead-time can suppress short pulses; live register writes are not atomic.

As shown in Figure 8.3, The real registered B outputs show two both-off gaps; programmed high request 5 becomes active width 3.

![Actual complementary dead-time](../docs/assets/screenshots/pwm-detail.png)

**Figure 8.3 — Actual complementary dead-time.** The real registered B outputs show two both-off gaps; programmed high request 5 becomes active width 3.

**Source:** [tb/tb_pwm_demo.v](../tb/tb_pwm_demo.v) · [actual VCD](../docs/evidence/final-session/waves/tb_pwm_demo.vcd.gz) · [run/signals/hashes](../docs/assets/screenshots/manifest.json).



The integrated capture has 52 edges / 17 retirements during timer servicing with no PWM writes. A/B retain 16/24-clock periods and 1/2-clock gaps. Live period reductions recover on `phase_count>=period−1`; duty writes affect the next sample. No shadow commit exists. Bench checks cover independent settings, readback, reset/disable, 65535 wrap, live changes and non-overlap.

Non-overlap is a synchronous digital assertion, not an analog gate-driver guarantee. The design has no physical power stage, emergency shutdown characterization or pin measurement. The distinction matters when using PWM terminology associated with real inverters.

For wider engineering context, [R9]–[R11] are authoritative guides for enhanced PWM peripherals. They cover features such as shadowed or buffered updates, trip-zone or break protection, choppers and configurable dead-time generators. Those features are outside this teaching RTL and are not claimed here; these references are background only, not evidence that this implementation has them or meets analog switching margins.

<!-- pagebreak -->

### 8.2. Period 255 duty sweep: zero, quarter and half

The selected period is 255 counter clocks, not 256. The bench measures a full settled period per setting with zero dead-time; counter endpoints and actual output counts are checked from the VCD. Requested zero holds both outputs off in this design.

**Table 8.4 — Period-255 duty sweep measurements.**
| Requested D | Measured high/low/off | High fraction |
| --- | --- | --- |
| 0 | 0/0/255 | 0.000% |
| 64 | 64/191/0 | 25.098% |
| 128 | 128/127/0 | 50.196% |
| 191 | 191/64/0 | 74.902% |
| 255 | 255/0/0 | 100.000% |

As shown in Figure 8.4, All 255 observed clocks are both-off, rather than low-side complementary switching.

![P255, D0, T0: zero active output](../docs/assets/screenshots/pwm-duty-0-detail.png)

**Figure 8.4 — P255, D0, T0: zero active output.** All 255 observed clocks are both-off, rather than low-side complementary switching.

**Source:** [tb/tb_pwm_duty_sweep.v](../tb/tb_pwm_duty_sweep.v) · [actual VCD](../docs/evidence/final-session/waves/tb_pwm_duty_sweep.vcd.gz) · [run/signals/hashes](../docs/assets/screenshots/manifest.json).

As shown in Figure 8.5, 64 high clocks and 191 low clocks span one 255-clock period.

![P255, D64, T0: approximately 25 percent](../docs/assets/screenshots/pwm-duty-64-detail.png)

**Figure 8.5 — P255, D64, T0: approximately 25 percent.** 64 high clocks and 191 low clocks span one 255-clock period.

**Source:** [tb/tb_pwm_duty_sweep.v](../tb/tb_pwm_duty_sweep.v) · [actual VCD](../docs/evidence/final-session/waves/tb_pwm_duty_sweep.vcd.gz) · [run/signals/hashes](../docs/assets/screenshots/manifest.json).

As shown in Figure 8.6, 128 high and 127 low clocks expose the odd-period quantization.

![P255, D128, T0: approximately 50 percent](../docs/assets/screenshots/pwm-duty-128-detail.png)

**Figure 8.6 — P255, D128, T0: approximately 50 percent.** 128 high and 127 low clocks expose the odd-period quantization.

**Source:** [tb/tb_pwm_duty_sweep.v](../tb/tb_pwm_duty_sweep.v) · [actual VCD](../docs/evidence/final-session/waves/tb_pwm_duty_sweep.vcd.gz) · [run/signals/hashes](../docs/assets/screenshots/manifest.json).

<!-- pagebreak -->

### 8.3. Three-quarter and full duty; interpretation

As shown in Figure 8.7, 191 high and 64 low clocks give 74.902 percent, not an exact 75 percent fraction.

![P255, D191, T0: approximately 75 percent](../docs/assets/screenshots/pwm-duty-191-detail.png)

**Figure 8.7 — P255, D191, T0: approximately 75 percent.** 191 high and 64 low clocks give 74.902 percent, not an exact 75 percent fraction.

**Source:** [tb/tb_pwm_duty_sweep.v](../tb/tb_pwm_duty_sweep.v) · [actual VCD](../docs/evidence/final-session/waves/tb_pwm_duty_sweep.vcd.gz) · [run/signals/hashes](../docs/assets/screenshots/manifest.json).

As shown in Figure 8.8, D≥P produces 255 high clocks and no low/blank clocks in the selected settled interval.

![P255, D255, T0: full high-side request](../docs/assets/screenshots/pwm-duty-255-detail.png)

**Figure 8.8 — P255, D255, T0: full high-side request.** D≥P produces 255 high clocks and no low/blank clocks in the selected settled interval.

**Source:** [tb/tb_pwm_duty_sweep.v](../tb/tb_pwm_duty_sweep.v) · [actual VCD](../docs/evidence/final-session/waves/tb_pwm_duty_sweep.vcd.gz) · [run/signals/hashes](../docs/assets/screenshots/manifest.json).



The five GUI screenshots show actual signals; the settled VCD measurements are 0, 25.098, 50.196, 74.902 and 100 percent. These T=0 fractions do not describe nonzero-dead-time operation; the separate P12/D5/T2 and integrated P16/D6/T1, P24/D9/T2 runs verify blanking. Simulation clocks do not establish FPGA frequency. Fresh values and source hashes are in [measurements.json](../docs/evidence/final-session/measurements.json); RTL and benches are unchanged.

### 8.4. Measured sweep and integrated channel intervals

<!-- figure-pair:start -->
As shown in Figure 8.9, Measured high-time follows all five requested settings, including zero and full-high boundaries.

![Measured P255 duty sweep](../docs/assets/results/pwm-duty-sweep.svg)

**Figure 8.9 — Measured P255 duty sweep.** Measured high-time follows all five requested settings, including zero and full-high boundaries.

**Source:** [measured source files, values and hashes](../docs/evidence/visual-evidence.json).

<!-- figure-pair:second -->
As shown in Figure 8.10, VCD-measured high, low and both-off cycles sum to each channel period; complementary pins do not overlap.

![Integrated A/B interval counts](../docs/assets/results/integrated-pwm-periods.svg)

**Figure 8.10 — Integrated A/B interval counts.** VCD-measured high, low and both-off cycles sum to each channel period; complementary pins do not overlap.

**Source:** [measured source files, values and hashes](../docs/evidence/visual-evidence.json).

<!-- figure-pair:end -->

<!-- pagebreak -->

## 9. Standard I/O Hardware

### UART transmitter, receiver and CPU integration

UART uses 8N1: idle high, start low, eight LSB-first data bits, stop high. CLKS_PER_BIT sets an integer clock division, minimum 4; no board/baud is assumed. TX loads a 10-bit frame and shifts at bit intervals. Busy writes acknowledge but do not overwrite an active frame. RX uses two synchronization registers, start-center validation, eight samples and a stop check.

**Verilog source:** [rtl/uart.v, lines 29–38](../rtl/uart.v#L29).

```verilog
29:             rx_meta <= rx; rx_sync <= rx_meta;
30:             if (tx_busy) begin
31:                 if (tx_count == 0) begin
32:                     tx_shift <= {1'b1, tx_shift[9:1]};
33:                     tx_bits <= tx_bits - 1'b1;
34:                     tx_count <= CLKS_PER_BIT-1;
35:                 end else tx_count <= tx_count - 1'b1;
36:             end else if (tx_write) begin
37:                 tx_shift <= {1'b1, tx_data, 1'b0};
38:                 tx_bits <= 10; tx_count <= CLKS_PER_BIT-1;
```

RX states 0/1/2/3 represent idle/start/data/stop. A false start returns idle; invalid stop discards. A one-byte mailbox retains unread data on overrun; a simultaneously consumed/new valid frame keeps the new byte. These are explicit decisions for unspecified framing/overrun behavior, not private grading requirements.

Ports 20W/21R/22R mean TX data, RX mailbox, status. Status bit 0 is TX busy, bit 1 RX valid. An accepting RX read clears valid; empty reads return 00. The CPU io_sample register preserves the byte despite read-clear. The frozen original top ties RX idle; real serial input uses the separate dsd8_uart_top.

As shown in Figure 9.1, Serial H enters the mailbox, is consumed through port 21 and is echoed through 20; the complete decoder observes Hi!.

![Real RX-valid/read-clear/TX-busy sequence](../docs/assets/screenshots/uart-detail.png)

**Figure 9.1 — Real RX-valid/read-clear/TX-busy sequence.** Serial H enters the mailbox, is consumed through port 21 and is echoed through 20; the complete decoder observes Hi!.

**Source:** [tb/tb_uart_echo.v](../tb/tb_uart_echo.v) · [actual VCD](../docs/evidence/final-session/waves/tb_uart_echo.vcd.gz) · [run/signals/hashes](../docs/assets/screenshots/manifest.json).



The unit independently decodes all 256 TX values and loops through real RX. System stimulus 48/69/21 yields exactly 3 frames, 3 RX reads, 60 polls and 246 retirements; watchdog expiry is failure, not success. Digital synchronizers do not establish measured metastability MTBF, physical baud drift or adapter reliability.

<!-- pagebreak -->

### 9.1. Standard decoder, display, timer and echo

**Table 9.1 — Standard and optional I/O port contracts.**
| Port(hex) | Access | Actual hardware contract |
| --- | --- | --- |
| 00 / 01 / 02 | R / R / W | Switches / five debounced buttons / LED latch |
| 10 / 11 | W | Hex byte shown 00HH / digit-enable mask |
| 20 / 21 / 22 | W / R / R | TX / RX read-clear / status busy-valid |
| 30 / 31 | R / W | Byte counter / bit 0 enable, bit 1 clear |
| 40 | R/W | Stored echo byte with 0–7 pre-ack wait edges |
| 50–5F | Optional | Two 16-bit event timers, gated sticky flags, masks, W1C, priority |
| 60–6A | Optional | PWM read/write configuration |

Unmapped/wrong-direction standard reads return 00; writes are discarded. Display hardware converts nibbles to active-low abcdefg and scans active-low digit selects. Enabled digits 0/1 show low/high nibbles; 2/3 show zero. Scan division/polarity are documented choices, not physical board measurements. All 16 glyphs/masks are tested.

As shown in Figure 9.2, Accepted 31←03 clears/enables; increments follow and a later disable preserves count.

![Standard timer clear/enable/count/disable](../docs/assets/screenshots/timer-detail.png)

**Figure 9.2 — Standard timer clear/enable/count/disable.** Accepted 31←03 clears/enables; increments follow and a later disable preserves count.

**Source:** [tb/tb_standard_io.v](../tb/tb_standard_io.v) · [actual VCD](../docs/evidence/final-session/waves/tb_standard_io.vcd.gz) · [run/signals/hashes](../docs/assets/screenshots/manifest.json).



Counter clear wins increment; enabled count wraps modulo 256. This is distinct from optional A/B 16-bit timers. Those use 50/51 and 54/55 counts, 52/53 and 56/57 thresholds, 58 status, 59 W1C, 5A masks/vector storage, 5B priority, 5C enable/mode/load, 5D/5E triggers. Up-match/down-to-zero flags are source-gated; down mode disables at zero. Masking latched flags hides pending/priority but does not erase raw status. No CPU IRQ or automatic vector entry exists.

SLOW_ECHO selects an LFSR-derived 0–7 delay before the selected transfer accepts. Its busy state is port-local, so LEDs/timers/PWM are not delayed. Continuous accepted accesses need no low request gap. Standard tests cover 1085 accesses and all eight delay bins across 512 echo transfers.

<!-- pagebreak -->

## 10. Development Process and Gradual Integration

The record supports delivered milestones and reproduced defects, not invented personal diaries. Interfaces and starter tools precede the processor upload. Unit fixes and runner corrections precede the accepted-input/coverage audit, optional PWM integration, synthesis correction and standard-I/O completion. Chapter 2's milestone chart establishes dates without inventing labour intervals.

**Table 10.1 — Progressive integration checkpoints.**
| Stage | What integration establishes | Actual check |
| --- | --- | --- |
| Primitive modules | Arithmetic, field slicing, reset/read/write/hold | Individual self-checking benches |
| Core | Mux wiring, PC/flags and ordered completion | T01–T40 ten-field traces |
| Volatile I/O | Read/write waits and accepted data retention | tb_cpu_handshake |
| Baseline wrapper | Actual ROM/ST/LD/echo/LED/halt | tb_dsd8_top |
| Optional units | Register programming and autonomous timing | PWM/event benches |
| Extended CPU | Writes/readback, poll/clear, LED, disable | tb_dsd8_interrupt_top |
| Coexistence | Standard and optional address isolation | tb_standard_optional |
| Serial shell | Actual bit-level RX/TX and mailbox software | tb_uart_echo |
| Mapped logic | Synthesis preserves instructions and side effects | 40 trace matches + 6 netlist benches |

Development progressed through testable invariants. Local arithmetic success does not establish operand mux wiring. Register readback does not establish actual PWM pulse widths. An in-order trace does not encode every OUT side effect. A structurally clean netlist does not establish correct fixed ROM contents. Gradual integration adds the missing observation at each level.

Fresh integration smoke writes/readbacks eleven PWM bytes, polls 58, clears 59, displays A5, disables PWM and halts in 225 edges. The separate coexistence bench exercises standard timer/echo while optional PWM/events run. The non-halting serial loop terminates its test only on correct three-frame results and state assertions.

No RTL or ISA change was needed in this session. Dashboard reorganization fixed presentation/service limitations locally while keeping the old launcher/model route. Measurements and teaching engines are labeled separately, so UI convenience cannot masquerade as a hardware result.

<!-- pagebreak -->

## 11. Testbench Design

Automatic checks decide verdicts; figures explain them. The suite combines independent oracles with different sensitivities, then preserves failing historical examples that show the checks can detect relevant bugs.

**Table 11.1 — Verification oracles and scope.**
| Test class | Stimulus / oracle | Scope and limit |
| --- | --- | --- |
| Unit directed/boundary | Reset, hold, all-address storage, opcode enables | Local digital contracts; not analog timing |
| ALU random | 200 directed + 12000 random independent model | Exact bin sum/unknown rejection; not all 65536 pairs/op |
| Controller | 8 conditions×16 flag words | All single-flag predicates in bounded test |
| Golden traces | All 10 retirement fields versus unchanged gold | Architectural behavior; OUT side effects need extra checks |
| Public bounded | Generated programs/model expectations, all RAM/output | 40 overlapping runs; C26 interpretation remains partial |
| PWM assertions | Counts, limits, independent channels, non-overlap | Synchronous pins; not power-stage safety |
| UART serial | Real RX bits, independent TX decode, mailbox checks | No physical baud/CDC reliability measurement |
| External flags bench | Pinned HAQ source: 5 directed + 3000 random | Module scope, not signed reciprocal review |
| Post-synthesis | Retained mapped logic on 40 traces + 6 benches | Fresh functional rerun; no SDF/routed delays |

New benches release reset away from the sampling edge; measurements distinguish setup from settled nonblocking values. Unknown arithmetic stimulus is fatal. All eight random opcode bins must be nonzero and sum 12000. Marginal A/B boundary bins do not establish every pair, so the directed 5×5×8 matrix separately covers selected corners.

Busy UART overwrite, unread RX overrun retention, empty/read-clear semantics, timer clear/wrap, all 16 glyphs/masks and all 8 echo wait bins are explicit tests. Compilation failure, missing gold/verdict and watchdog timeout are failure/blockage, not pass.

Fresh commands confirm 62 unique baseline, two duplicate pipeline executions and 40 public bounded runs. These are separate from 46 netlist executions and the external bench. Private stimulus remains unavailable; no private grade follows. See [test strategy](../docs/TESTBENCH_STRATEGY.md), [actual command logs](../docs/evidence/final-session/verification.json) and [public trace archive](../docs/evidence/spec/contracts.zip).

<!-- pagebreak -->

## 12. Simulation and Waveform Analysis

The fresh gallery follows the earlier ISA/encoding and clock-level chapters. It includes 26 actual GTKWave GUI captures, rather than redrawing ideal square waves. Each source VCD is retained losslessly with exact bench/run command, revision plus RTL hashes, signal names, timescale/window and image hashes. Crops remove empty workspace only; full images are preserved.

As shown in Figure 12.1, Address 2A, data 05 and actual store/RF enables distinguish RAM activity from a mnemonic label.

![Memory store/readback at the real top](../docs/assets/screenshots/ram-detail.png)

**Figure 12.1 — Memory store/readback at the real top.** Address 2A, data 05 and actual store/RF enables distinguish RAM activity from a mnemonic label.

**Source:** [tb/tb_dsd8_top.v](../tb/tb_dsd8_top.v) · [actual VCD](../docs/evidence/final-session/waves/tb_dsd8_top_walkthrough.vcd.gz) · [run/signals/hashes](../docs/assets/screenshots/manifest.json).

As shown in Figure 12.2, Timer servicing drives LED A5, then PWM is disabled before the final HLT; CPU and peripheral signals share one actual capture.

![Complete extended-system completion](../docs/assets/screenshots/system-detail.png)

**Figure 12.2 — Complete extended-system completion.** Timer servicing drives LED A5, then PWM is disabled before the final HLT; CPU and peripheral signals share one actual capture.

**Source:** [tb/tb_dsd8_interrupt_top.v](../tb/tb_dsd8_interrupt_top.v) · [actual VCD](../docs/evidence/final-session/waves/tb_dsd8_interrupt_top.vcd.gz) · [run/signals/hashes](../docs/assets/screenshots/manifest.json).



Interpret the state at the sampling edge and settled architectural changes separately. Numeric states 0/1/2/3/4 mean FETCH/EXECUTE/IO_WAIT/WRITEBACK/HALTED. A visible ALU result is not a write unless its enable commits. Sampling only rising edges can miss output-change overlap, so PWM non-overlap is also checked at every relevant change timestamp.

Unit captures cover PC, ROM, decoder, RF, ALU, flags, control, RAM, bus and volatile CPU input. The integrated configure capture shows CPU register writes/readback; duty-sweep captures cover five fractions. The [complete manifest](../docs/assets/screenshots/manifest.json) links all raw sources and readable SVG companions.

<!-- pagebreak -->

### 12.1. Genuine engineering-dashboard views

The dashboard is a browser view of actual captured edges. Moving its slider does not run Verilog; it replays the selected VCD-derived record. The separate JS teaching model remains labeled and available, while a real server button executes Icarus regression and returns actual output.

As shown in Figure 12.3, The actual HTTP dashboard shows R1=05, R2=03, R3=08 after the four-instruction replay and retains the original program/edge history.

![Live browser view: recorded LDI/ADD execution](../dashboard/screenshots/processor-add.png)

**Figure 12.3 — Live browser view: recorded LDI/ADD execution.** The actual HTTP dashboard shows R1=05, R2=03, R3=08 after the four-instruction replay and retains the original program/edge history.

**Source:** [actual browser URL/state/source hashes](../dashboard/screenshots/manifest.json) · [dashboard source and launch](../dashboard/README.md).

As shown in Figure 12.4, The actual dashboard displays measured PWM counts, independently decoded UART console and real GTKWave captures.

![Live browser view: actual peripheral evidence](../dashboard/screenshots/peripherals.png)

**Figure 12.4 — Live browser view: actual peripheral evidence.** The actual dashboard displays measured PWM counts, independently decoded UART console and real GTKWave captures.

**Source:** [actual browser URL/state/source hashes](../dashboard/screenshots/manifest.json) · [dashboard source and launch](../dashboard/README.md).



Ten dashboard unit tests and a browser automation run started the supported Python service on a loopback port, checked clock/retirement controls, RAM[2A] readback, eleven PWM configuration bytes, the live 62-case RTL button and legacy teaching route, and captured 18 retained browser views. The automation then shut down its server and browser. URL, viewport, revision and dirty-source hashes are recorded. Mobile 390 px and desktop 1600 px checks reject page-width overflow.

Launch with `python run_dashboard.py --no-browser --port 8080`, then open the printed URL. The original no-argument command opens a browser. [Dashboard guide](../dashboard/README.md) explains source organization, limitations and capture reproduction.

<!-- pagebreak -->

## 13. Yosys RTL Synthesis

Synthesis translates behavior into hardware structures; it is not a waveform screenshot or a decorative block diagram. The retained synthesis procedure selects actual RTL, binds the optional complete-system ROM image, checks hierarchy, converts processes, optimizes, checks connectivity and emits JSON/DOT. Exact scripts/logs are retained.

```text
read_verilog -sv -defer rtl/*.v
hierarchy -check -top dsd8_cpu
proc; opt; check -assert
write_json <target>.json
show -format dot -prefix <target> -notitle dsd8_cpu
```

The actual Yosys `show` DOT is rendered by Graphviz WebAssembly without invented edges. Retained source-verified targets cover CPU, ALU, RF, PWM controller/channel, event timer, UART and extended system. These RTL-level process/optimization graphs are different from the retained seven-target `synth -noabc` mapped-cell campaign used for resource counts.

As shown in Figure 13.1, the enlarged actual u_alu instance exposes its operand, result and flag ports; the full connected graph is linked below.

![Yosys CPU: ALU instance and real ports](../docs/assets/schematics/print/dsd8_cpu-detail.png)

**Figure 13.1 — Yosys CPU: ALU instance and real ports.** the enlarged actual u_alu instance exposes its operand, result and flag ports; the full connected graph is linked below.

**Source:** Yosys dsd8_cpu: [full signal-connected SVG](../docs/assets/schematics/dsd8_cpu.svg) · [actual DOT](../docs/evidence/final-session/schematics/dsd8_cpu.dot) · [JSON](../docs/evidence/final-session/schematics/dsd8_cpu.json) · [executed script](../docs/evidence/final-session/schematics/dsd8_cpu.ys) · [log](../docs/evidence/final-session/schematics/dsd8_cpu.log) · [exact crop provenance](../docs/assets/schematics/print/manifest.json).



PC/IR/state storage, decoder and operand/writeback muxes remain visible at the selected abstraction. Synchronous resets become explicit data/control structures; combinational defaults prevent unwanted storage. Large complete graphs must be opened as vector files to inspect tiny generated labels. No vendor placement/routing or FPGA LUT percentage is implied.

The separate generic flow continues through technology-independent bit mapping and `stat -json`. It counts instantiated children, not just definitions, including both PWM channels. Latch checks and functional netlist tests answer different questions.

<!-- pagebreak -->

### 13.1. Arithmetic and register storage structures

As shown in Figure 13.2, the enlarged $add region is taken directly from Yosys output, with surrounding original connections retained.

![Yosys ALU: shared-arithmetic operator detail](../docs/assets/schematics/print/alu-detail.png)

**Figure 13.2 — Yosys ALU: shared-arithmetic operator detail.** the enlarged $add region is taken directly from Yosys output, with surrounding original connections retained.

**Source:** Yosys alu: [full signal-connected SVG](../docs/assets/schematics/alu.svg) · [actual DOT](../docs/evidence/final-session/schematics/alu.dot) · [JSON](../docs/evidence/final-session/schematics/alu.json) · [executed script](../docs/evidence/final-session/schematics/alu.ys) · [log](../docs/evidence/final-session/schematics/alu.log) · [exact crop provenance](../docs/assets/schematics/print/manifest.json).

As shown in Figure 13.3, the actual $memrd operator exposes address/data ports; the full RF graph contains both read paths and write/reset logic.

![Yosys RF: asynchronous memory-read port detail](../docs/assets/schematics/print/register_file-detail.png)

**Figure 13.3 — Yosys RF: asynchronous memory-read port detail.** the actual $memrd operator exposes address/data ports; the full RF graph contains both read paths and write/reset logic.

**Source:** Yosys register_file: [full signal-connected SVG](../docs/assets/schematics/register_file.svg) · [actual DOT](../docs/evidence/final-session/schematics/register_file.dot) · [JSON](../docs/evidence/final-session/schematics/register_file.json) · [executed script](../docs/evidence/final-session/schematics/register_file.ys) · [log](../docs/evidence/final-session/schematics/register_file.log) · [exact crop provenance](../docs/assets/schematics/print/manifest.json).



The ALU source complements B for SUB/CMP and adds the subtract carry-in. Its widened carry supports no-borrow semantics, while overflow uses sign relationships. The graph may contain more than one arithmetic operator for the RTL expression; a source requirement for shared arithmetic must not be embellished into an unevidenced physical adder count.

The RF has 64 storage bits; the 256×8 RAM adds 2048 bits. In the mapped generic campaign memory lowering turns storage into flip-flops and muxes, explaining much of the CPU's 2169 FF bits. This is not evidence of vendor BRAM inference. Reset/read semantics favor clarity; changing memory latency for block RAM would require control redesign and renewed traces.

The RTL-level RF graph may retain memory cells before later lowering. The mapped-resource report is the authority for primitive totals. Comparing diagrams from different passes without naming that abstraction would be misleading.

<!-- pagebreak -->

### 13.2. Peripheral and full-system structures; netlist testing

As shown in Figure 13.4, this exact crop enlarges u_pwm_a and its ports; the full controller graph contains the second independent channel as well.

![Yosys PWM: channel-A instance detail](../docs/assets/schematics/print/pwm_controller-detail.png)

**Figure 13.4 — Yosys PWM: channel-A instance detail.** this exact crop enlarges u_pwm_a and its ports; the full controller graph contains the second independent channel as well.

**Source:** Yosys pwm_controller: [full signal-connected SVG](../docs/assets/schematics/pwm_controller.svg) · [actual DOT](../docs/evidence/final-session/schematics/pwm_controller.dot) · [JSON](../docs/evidence/final-session/schematics/pwm_controller.json) · [executed script](../docs/evidence/final-session/schematics/pwm_controller.ys) · [log](../docs/evidence/final-session/schematics/pwm_controller.log) · [exact crop provenance](../docs/assets/schematics/print/manifest.json).

As shown in Figure 13.5, the actual tx_busy output and neighboring signal geometry are enlarged; the full vector retains TX/RX/mailbox logic.

![Yosys UART: TX-busy net detail](../docs/assets/schematics/print/uart-detail.png)

**Figure 13.5 — Yosys UART: TX-busy net detail.** the actual tx_busy output and neighboring signal geometry are enlarged; the full vector retains TX/RX/mailbox logic.

**Source:** Yosys uart: [full signal-connected SVG](../docs/assets/schematics/uart.svg) · [actual DOT](../docs/evidence/final-session/schematics/uart.dot) · [JSON](../docs/evidence/final-session/schematics/uart.json) · [executed script](../docs/evidence/final-session/schematics/uart.ys) · [log](../docs/evidence/final-session/schematics/uart.log) · [exact crop provenance](../docs/assets/schematics/print/manifest.json).



The [PWM channel graph](../docs/assets/schematics/pwm_channel.svg) shows comparator, phase increment/wrap, pending side and blanking selection. The [event graph](../docs/assets/schematics/interrupt_controller.svg) shows independent counters/thresholds, sticky flags, mask/priority and W1C. The [full extended graph](../docs/assets/schematics/dsd8_interrupt_top.svg) connects CPU, ROM, bus and optional blocks. Their DOT/JSON/logs are in the schematic manifest.

Two genuine ROM failures motivate post-synthesis execution: unresolved $fopen prevented original elaboration; an intermediate correction synthesized zero instructions despite clean structure, failing after 300 clocks / LED 00. The final synthesis path uses only padded $readmemh. Fresh reruns of retained mapped netlists pass 40 CPU traces + 6 benches, including volatile IN, PWM demo/sweep, events, 225-clock LED A5 smoke and public-pin serial Hi!.

This is functional zero-delay post-synthesis verification, not SDF timing. The original diagnostics are preserved, not counted as current failures. Reproduction uses `python scripts/run_synthesis.py --check` for hashes/counts and `python scripts/build_final_evidence.py --gate` for fresh functional execution.

<!-- pagebreak -->

## 14. Performance

CPI is active execution edges/retired instructions. It includes stalls and retiring HLT but excludes reset/drain. Polling instructions count as executed work, not I/O stall cycles. Fresh VCD measurement reproduces the retained current numbers.

    | Program | Retired | Clocks | Stalls | CPI | Image words / RAM bytes touched |
**Table 14.1 — Measured processor execution performance.**
| --- | --- | --- | --- | --- | --- |
| multiply | 51 | 153 | 0 | 3.000000 | 12 / 0 |
| popcount | 44 | 132 | 0 | 3.000000 | 11 / 0 |
| bubblesort | 478 | 1434 | 0 | 3.000000 | 46 / 8 |
| walkthrough | 14 | 45 | 3 | 3.214286 | 16 / 1 |
| tests/T34 | 4 | 15 | 3 | 3.750000 | 4 / 0 |
| interrupt_smoke | 75 | 225 | 0 | 3.000000 | 71 / 11 |


Walkthrough satisfies 3×14 + 3 = 45; T34 satisfies 3×4 + 3 = 15. Ready-only programs observe CPI 3 because fetch, execute and writeback are serialized. Integer period quantizes PWM fractions, while nonzero dead-time reduces active width. Simulated nanoseconds do not establish FPGA frequency or Fmax.

**Table 14.2 — Generic synthesis resources, not FPGA utilization.**
| Generic target | Cells | FF bits | Latches |
| --- | --- | --- | --- |
| dsd8_cpu | 5713 | 2169 | 0 |
| dsd8_interrupt_top | 9101 | 2499 | 0 |
| dsd8_uart_top | 6493 | 2279 | 0 |
| interrupt_controller | 980 | 80 | 0 |
| io_bus | 687 | 110 | 0 |
| pwm_controller | 1426 | 140 | 0 |
| uart | 266 | 45 | 0 |


Seven targets have zero inferred latches. These generic `synth -noabc` counts are not LUT/BRAM utilization, routed timing or power. Extended counts increased 540 cells / 79 FF bits after standard-I/O completion; fixed-ROM image changes can alter optimized resources.

Sort needs 24 preload plus 454 algorithm instructions; polling limits throughput.

<!-- figure-pair:start -->
As shown in Figure 14.1, Multiply: 51 retirements/153 clocks, CPI 3.00, LED 5B; popcount: 44/132, CPI 3.00, LED 06.

![Multiply and popcount results](../docs/assets/results/processor-performance.svg)

**Figure 14.1 — Multiply and popcount results.** Multiply: 51 retirements/153 clocks, CPI 3.00, LED 5B; popcount: 44/132, CPI 3.00, LED 06.

**Source:** [measured source files, values and hashes](../docs/evidence/visual-evidence.json).

<!-- figure-pair:second -->
As shown in Figure 14.2, Seven generic targets; zero inferred latches. Counts are not FPGA utilization..

![Yosys 0.71 resources](../docs/assets/results/yosys-generic-resources.svg)

**Figure 14.2 — Yosys 0.71 resources.** Seven generic targets; zero inferred latches. Counts are not FPGA utilization..

**Source:** [Yosys summary](../docs/evidence/synthesis/summary.json) · [measured source files, values and hashes](../docs/evidence/visual-evidence.json).

<!-- figure-pair:end -->

<!-- pagebreak -->

## 15. Bugs and Resolutions

The identified register links real symptoms to causes, fixes and verification. Unknown discovery identities and historical durations remain unknown. Full before/after narratives and negative controls are preserved in the [bug history](../docs/BUG_HISTORY.md).

**Table 15.1 — Observed defects and verified corrections.**
| ID / module | Observed symptom / cause | Correction / evidence / revision | Lesson |
| --- | --- | --- | --- |
| B01 / bench | Icarus rejected function-result bit-select | Local byte then select; 66f8789; retained replay | Compile before claiming behavioral coverage |
| B02 / Windows | Spaced child-tool path split | Temporary alias; c14e089/073d18b | Inspect child process paths |
| B03 / totals | Two identical pipelines double-counted | Canonical image + trace; c14e089 | Executions ≠ unique coverage |
| B04 / timer docs | Stored vector mistaken for IRQ entry | Polled wording; 073d18b; actual status | Trace the wire before naming feature |
| B05 / CPU IN | Accepted A6 became DE at WB; live bus | io_sample; 6328113; volatile bench | Specify accepting edge |
| B06 / bus | Idle ready asserted without request | Request qualification; 6328113 | Availability ≠ acknowledgment |
| B07 / random | Only 6718 valid hits/12000; signed index | Bounded random/X reject/bins; 6328113 | Check stimulus itself |
| B08 / browser | Canned traces/green API error | Actual logs/error state; report series | UI must preserve evidence integrity |
| B09 / ROM | Synthesis $fopen unresolved | Separate simulation path; 5978aad | Simulation init need not synthesize |
| B10 / ROM | Zero ROM, NOPs, LED 00 after 300 edges | Padded readmemh; 5978aad; 225 edge gate pass | Structural success ≠ function |
| B11 / I/O | Missing UART/timer/raw segments | Real UART/counter/hex; f17de7a | Audit full reserved map |
| B12 / echo | Post-ack delay/global blocking | Port-local pre-ack; f17de7a; all bins/C34 | Delay the actual transaction |

B05 is reproduced by a responder changing after acknowledgment; stable echo had masked it. B07 shows why model and DUT can agree on invalid/default behavior. B10 shows why a clean cell report needs a program-executing netlist bench. These are evidence-supported fault mechanisms, not invented success stories.

The dashboard's new routing/command tests also reject false PASS and concurrent shared builds; browser tests exercise actual supported paths. This session did not change working RTL to improve images or alter golden traces to make a mismatch disappear. Member finder identities and time-to-fix cannot be reconstructed from file timestamps.

<!-- pagebreak -->

## 16. Final Demonstrations

The central integration demonstration is `interrupt_smoke`: it links the unchanged CPU ISA to both programmed PWM channels, readback in RAM, concurrent event polling, LED A5 and HLT. The separate required T6 programs are multiply and popcount; further tests expose memory, looping, delayed I/O and serial. Exact source, image, VCD and console links are retained in the [demonstration guide](../docs/DEMONSTRATIONS.md).

**Table 16.1 — Demonstration programs and measured results.**
| Program | Input / algorithm | Actual observed result |
| --- | --- | --- |
| Multiply | 13×7, repeated addition | R3=5B, LED 5B; 51 retirements/153 clocks |
| Popcount | B7, six set bits | R2=06, LED 06; 44/132 |
| Sort | Eight bytes in RAM | 1, 2, 3, 4, 5, 7, 8, 9; 478/1434 |
| LDI/ADD | 1205, 1403, 4650, F000 | R1=05, R2=03, R3=08; 4/12 |
| Compare loop | Three countdown iterations | R1=00, R2=03; 16/48 |
| Walkthrough | Store/load, echo, LED | RAM 2A=05, LED 05; 14/45/3 stalls |
| PWM/events | CPU config/readback, poll/clear | F0–FA verified, LED A5; 75/225 |
| UART | Actual RX 48/69/21 | Decoded Hi!, 3 RX reads / 3 TX frames; 246 retirements |

Walkthrough and minimal ADD have different leading instructions, so their ADD commit edges differ: 145 ns in walkthrough versus 115 ns in minimal. A presentation must name the program before quoting a timestamp. Old echo 47-clock/5-stall captures remain historical; fresh current walkthrough is 45/3.

### Reproduce and explain

```powershell
python scripts/run_wave.py tb_dsd8_top --asm multiply --no-view
python scripts/run_wave.py tb_dsd8_top --asm popcount --no-view
python scripts/run_wave.py tb_uart_echo --no-view
python scripts/run_wave.py tb_dsd8_interrupt_top --no-view
python run_dashboard.py --no-browser --port 8080
```

A meaningful viva follows source→HEX→PC/IR→decode→enable→edge→state/output. First show the minimal instruction, then loop/RAM/handshake, then PWM and serial. The dashboard is useful for reviewing real edges but does not replace independent test verdicts. The storyboard and presentation are preparation and do not replace an oral defence; no human signature or professor approval is generated.

The team supplied a [project demonstration video](https://youtu.be/VkzEDX9iVrg), *From Code to Signal | 8-Bit CPU Design with Timer & PWM in Verilog | DSD-8 Final Project* (title and author verified through YouTube oEmbed; supplied runtime 13:41). The group leader confirmed signed-out YouTube playback. Independent technical-content review remains pending. The video supplements the source-linked simulation evidence.

<!-- pagebreak -->

## 17. Results and Discussion

The strongest result is a complementary closure argument rather than one aggregate score. Source inspection ties requirements to hardware, unit models isolate behavior, traces test every architectural completion, side-effect scoreboards inspect ports/RAM, serial decoding checks real wires, VCD recounts validate timing, and netlist execution catches synthesis divergence.

**Table 17.1 — Verification conclusions and evidence limits.**
| Requirement/result class | Fresh or retained evidence | Conclusion |
| --- | --- | --- |
| Baseline ISA/storage/control | 22 benches + 40 traces rerun | 62 unique passes; frozen ISA and gold retained |
| Public contracts | 40 bounded runs rerun with --ci | Pass within bounds; overlaps baseline |
| Accepted I/O/standard peripherals | Volatile bench, all ports/delays/glyphs, serial | Digital contracts verified for selected stimulus |
| PWM | Five fraction counts, dead-time, independence/readback | Programmed and actual width distinguished |
| Synthesis | 7 retained generic counts checked; 8 retained source-verified show graphs | No FPGA utilization claim |
| Post-synthesis | 40 trace + 6 bench fresh mapped executions | 46 functional passes; zero delay |
| Dashboard | Real HTTP/browser control/API and compatibility tests | Replay and teaching engines separated |
| Human/private/physical | Not available | No approval/grade/board claim |

Lessons are engineering conclusions, not invented personal reflections. Sampling must name an edge; random stimulus must be accounted; side effects need more than traces; synthesis needs functional validation; documentation must preserve historic/current distinctions. Requested PWM duty is not necessarily active width, and a module called interrupt_controller is not necessarily a CPU interrupt architecture.

The actual external HAQ flags bench supplies useful module-level comparison, not reciprocal signed review. The public ISA model has no wall-clock UART, so C40's accepted-input adapter is explicit and wire decoding is independent. These qualifications prevent model convenience from becoming an unsupported assertion.

The rebuilt report, README, dashboard and website use this verified session dataset. The repository presentation remains a 31-slide snapshot; the matching PowerPoint for the separate 34-slide speaking script was not found, so exact slide-by-slide parity is unverified. Team contribution/hours, physical hardware results, video and professor approval remain subject to authentic evidence. Old reports/decks remain inspectable snapshots with their dates. This avoids rewriting history while giving the professor one coherent current review path.

<!-- pagebreak -->

## 18. Limitations and Future Work

### Technical boundaries

No board part/pins/clock constraints, vendor mapping/place-route/timing or physical measurements are available. Generic latch-free counts and zero-delay functional netlists establish neither Fmax nor LUT/BRAM utilization, power, analog PWM margin or serial reliability. The RX synchronizer is not an MTBF measurement.

Verification is bounded rather than exhaustive/formal. Arbitrary reset/traffic sequences, all ALU pairs, unbounded I/O waits and correlated model misunderstandings may escape. The CPU can wait indefinitely for an external unready device; finite implemented peripherals are tested.

The original baseline top has no serial pins. A separate serial shell proves actual RX/TX without changing frozen pins; it is not an assertion that serial and optional PWM are combined in one board wrapper. The RAM reset extension versus omitted PDF reset pin, and the taken-self-loop escape wording, require instructor clarification. Public C26 execution does not close every interpretation.

The core is serialized, with no hardware multiply/call/IRQ. Events are polled. UART receives one unread byte; PWM register writes are live and non-atomic. Software should configure disabled channels. No asynchronous shutdown or safety interlock is claimed.

### Human and assessment boundaries

The group leader confirmed contribution and learning summaries; individual signatures and course section/session still require confirmation. Git identity does not prove personal implementation or hours. Private grading, reciprocal review, the individual 10-minute defence and technical review of the uploaded video remain pending. The 7:30 storyboard is separate from the upload. The original professor audio and LMS announcement are unavailable.

### Future work

Candidate improvements are atomic/shadow PWM commit, UART FIFO, software optimization and verified synchronous-memory inference. Pipeline or CPU interrupt entry would require approval and new architectural verification. A future board effort needs a specific device/clock/pins/constraints, actual implementation reports and bench measurements. None is counted as implemented.

This local session does not commit, push, merge, open PRs or change instructor remote history. The workspace is left for review with an exact Git status record.

<!-- pagebreak -->

## 19. Conclusion

TriSync DSD-8 is a complete small-processor engineering exercise whose behavior can be followed from source instruction to committed state. The fixed architecture remains unchanged while timer/events, PWM and standard serial/I/O demonstrate useful hardware composition through ordinary port transactions.

The final teaching sequence begins with the programmer model and encoding before timing. Cycle-by-cycle tables show why LDI/ADD normally take three edges, why CMP affects flags without RF writes, how branch decisions use committed flags, how ST/LD route address/data, and why IN acceptance precedes writeback. Per-module code, reset/interface explanations and real waveforms connect the abstract architecture to Verilog.

Fresh local results support 62 unique baseline passes, 40 overlapping public bounded runs and 46 passing functional netlist executions. Retained source-verified Yosys signal graphs explain hardware connections, while the separate generic count campaign retains zero-inferred-latch results for seven targets. No FPGA utilization, timing closure or physical operation is inferred.

The PWM extension demonstrates independent counter/comparator/blanking hardware and CPU programming. Period-255 measurements reveal integer duty quantization; nonzero dead-time reduces actual active width. Actual serial stimulus and independent output decoding produce Hi! through the UART shell. These are verified digital functions, not illustrative images.

The project's strongest lesson is that credible verification must challenge assumptions. Volatile input exposed late sampling, bin accounting exposed invalid random trials, and netlist execution exposed zero ROM after clean structural checks. Preserving those faults and the checks closing them is part of the submission's engineering value.

The dashboard and website provide clear entry points without confusing recorded RTL replay with software teaching or physical hardware. Source-hashed figures, run commands, PDF bounds checks and browser captures make the documentation reproducible. The remaining work requires genuine human assessment and confirmation, not more invented automation results.

<!-- pagebreak -->

## 20. References and Appendices

### References

**Table 20.1 — Primary project and technical sources.**
| ID | Primary source and purpose |
| --- | --- |
| R1 | [Original specification](../DSD8-Processor-Project-Specification.pdf), §§2–9 and Appendices A–C: architecture/interfaces/verification/deliverables |
| R2 | [Kickoff](../DSD-8%20Processor%20Project%20Kickoff.pdf): workflow, milestones, review/defence expectations |
| R3 | [CPU RTL](../rtl/dsd8_cpu.v), [bench catalog](../tb/README.md), unchanged tools `dsd8asm.py` and `dsd8sim.py` |
| R4 | [Verification record](../docs/evidence/final-session/verification.json), [clock ledger](../docs/evidence/final-session/clock-level.json), [measurements](../docs/evidence/final-session/measurements.json), [screenshot manifest](../docs/assets/screenshots/manifest.json) |
| R5 | [Synthesis](../docs/SYNTHESIS.md), [generic manifest](../docs/evidence/synthesis/summary.json), [gate rerun](../docs/evidence/final-session/gate-rerun.json), [schematic manifest](../docs/assets/schematics/manifest.json) |
| R6 | [Team](../docs/TEAM.md), [bug history](../docs/BUG_HISTORY.md), [video](../docs/VIDEO.md), [viva prompts](../docs/viva/SYSTEM_ANSWERS.md), [professor feedback compliance](../docs/PROFESSOR_FEEDBACK_COMPLIANCE.md) |
| R7 | [Dashboard](../dashboard/README.md), [browser capture manifest](../dashboard/screenshots/manifest.json), [31-slide viva presentation](../docs/assets/presentation/TriSync_DSD8_Final_Viva.pptx) |
| R8 | [Icarus Verilog](https://steveicarus.github.io/iverilog/), [Yosys](https://yosys.readthedocs.io/), [GTKWave](https://gtkwave.sourceforge.net/) |
| R9 | [Texas Instruments SPRU791F, TMS320x280x/2801x/2804x ePWM Reference Guide](https://www.ti.com/lit/ug/spru791f/spru791f.pdf) — enhanced-PWM context |
| R10 | [Microchip DS70000323H, dsPIC33/PIC24 High-Speed PWM Family Reference Manual](https://ww1.microchip.com/downloads/en/DeviceDoc/70000323h.pdf) — high-speed PWM context |
| R11 | [STMicroelectronics RM0008, STM32F10xxx Reference Manual](https://www.st.com/resource/en/reference_manual/rm0008-stm32f101xx-stm32f102xx-stm32f103xx-stm32f105xx-and-stm32f107xx-advanced-armbased-32bit-mcus-stmicroelectronics.pdf) — advanced-control timer context |

### Appendix A — Figure source register

The [figure inventory](../docs/FINAL_FIGURE_INVENTORY.md) lists every chapter-local figure, title, asset, source and provenance class. The [complete asset inventory](../docs/ASSET_INVENTORY.md) includes reports, HTML, PDFs, logs, VCDs, scripts, images and four original decks extracted from real OOXML. Local build artifacts are identified rather than assumed published.

Full GTKWave captures are preserved beside print crops. VCD-derived SVG companions are distinct from GUI images. Yosys DOT comes from show and Graphviz only renders that graph. Dashboard images are actual HTTP browser captures with state/URL/source hashes. No AI-generated illustrative image is used as execution evidence.

<!-- pagebreak -->

### Appendix B — Reproduction commands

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

**Table 20.2 — Human confirmation and assessment status.**
| Item | Truthful current status |
| --- | --- |
| Instructor and section | To be confirmed by team |
| Personal ownership/reflection | Group-leader-confirmed summaries; individual signatures pending |
| Reciprocal review/private grade | No authenticated approval/result supplied |
| Video/oral defence | Group leader confirmed signed-out playback; independent content review and defence attendance pending |
| Artix-7 | Basys 3 wrapper simulated; implementation and board validation pending |

Do not regenerate expected gold to repair a DUT failure. Do not sum overlapping executions into a coverage headline. No Git publication is part of this local build.
