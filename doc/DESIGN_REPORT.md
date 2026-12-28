# TrySync DSD-8 — Design Report

Sukkur IBA University · Digital System Design · 4 December 2026

Abdul Wasia (Group Leader) and Farooq Ahmed · Department of Computer Systems Engineering

Muhammad Zuhaib · Department of Electrical Engineering

## 1. Objectives, authority and frozen requirements

The objective is a reproducible byte-wide Harvard processor implementing the course's fixed programmer model and sixteen opcodes. The primary authority is the original DSD-8 Processor Design and Verification Specification v1.0, §§2–8 and Appendix A/B [1]. The kickoff [2] establishes milestone and Git workflow expectations. This report follows the original design-report template [3]. It describes the actual multi-cycle RTL and the 4-Dec standard-I/O correction. It does not attribute unsupplied module ownership or replace an individual defence.

The data path and eight registers are8bits wide; instruction words are16bits and the PC is9bits. Eight-bit naming follows the arithmetic/register width, not the address width. Program memory has512 words and separate data memory has256 bytes. IN/OUT reach a third address space of256ports. R0 is writable. No stack, hardware call, interrupt vector entry, multiplication opcode or signed-less-than opcode is added. Only ADD,SUB,AND,OR,XOR,SHL,SHR,CMP change flags. All other instructions preserve ZNCV [1, §§2–3].

The processor was already operational at instructor main1338f029. The audit found missing UART ports20–22, standard timer30/31, and hex display conversion. The previous echo delayed subsequent requests rather than its own acknowledgment. These are corrected in the bus without replacing the CPU. The optional event counters and PWM retain their separate address windows.

Two source contradictions are explicit. Section5.9 omits a RAM reset pin while R16 requires clearing; the current RAM retains its reset extension, also acknowledged by the supplied report template. The frozen top has no UART pins. An additional serial system shell therefore exposes RX/TX while the original top's RX remains idle. Instructor acceptance of these interface interpretations remains open. Neither original PDF explicitly mandates a PCB or physical FPGA implementation.

This report's evidence is [4] source hashes, current VCDs, generated expected/actual traces and synthesis statistics. Simulation, generic synthesis and zero-delay netlist execution are distinguished from FPGA mapping, routed timing and physical measurements. No such physical results are asserted.

<!-- pagebreak -->

## 2. Microarchitecture and source-derived system diagram

The chosen machine serializes fetch, execute and writeback. It has a single active instruction, no pipeline hazard logic, and commits instructions in program order. Each ready instruction normally takes three active clock edges. I/O inserts as many IO_WAIT edges as the addressed peripheral requires. The chosen structure is explicitly permitted in §6.1 [1].

![Implemented CPU datapath, derived from RTL](../docs/assets/datapath.svg)

PC addresses combinational instruction ROM. FETCH latches IR and its PC tag and samples opcode/condition into the control unit. The decoder unconditionally slices overlapping fields. Two RF read ports feed the ALU; operand1 also supplies data-RAM address. The writeback mux selects ALU, RAM, immediate or accepted I/O byte. The controller determines the committing enables. Branch targets return from IR[8:0] to the PC load input.

The complete baseline system is instr_memory + dsd8_cpu + io_bus. The CPU contains prog_counter,instr_decoder,register_file,alu,flags_reg,data_memory and control_unit. The serial wrapper adds serial pins, not new ISA behavior. The extended wrapper adds interrupt_controller at50–5F and pwm_controller at60–6A. Each PWM channel contains its own phase/dead-time state. These are hardware register/logic modules, not Python co-processors. Host Python assembles programs and verifies results.

The ROM is loaded at elaboration and never written by the CPU. The RAM has combinational read, edge-triggered writes and a parallel reset clear. This favors transparent behavior over block-RAM inference. A vendor implementation could use a different internal RAM strategy only if externally visible reset/read semantics remain conforming. A changed memory latency would require corresponding control verification.

The diagram is a logical RTL signal-flow explanation. The separately generated synthesis diagrams show real module containment and generic cell counts; they are not PCB schematics or placed/routed FPGA layouts.

<!-- pagebreak -->

## 3. FSM, retirement and accepting edges

![Actual control FSM derived from control_unit](../docs/assets/fsm.svg)

FETCH captures the instruction and tag. EXECUTE drives read/write requests for opcodeE. If ready is low, IO_WAIT retains the instruction and all architectural state. The accepting rising edge captures IN into io_sample; an OUT side effect occurs in the selected peripheral on that edge. The next WRITEBACK edge commits the RF/flags/RAM/PC and emits one trace record. IN does not reread the live bus at WRITEBACK. This distinction is essential for UART read-to-clear and volatile responders.

WRITEBACK advances the PC except for HLT; JMP always loads addr9 and Bcc loads only when its predicate is true. HLT itself retires once with its own PC held, then enters HALTED. HALTED suppresses subsequent retirements and CPU writes until synchronous reset. Peripheral counters and PWM can continue independently of CPU halt. Reset must span at least two rising edges; the new contract harness uses three and releases on a falling edge to avoid stimulus races.

Retire fields are the committing PC/IR, RF write enable/address/data, memory write enable/address/data and post-instruction ZNCV. Unused address/data fields are zero. Flag-setting instructions forward their newly computed flags to the trace on the committing edge before nonblocking updates settle. This is a trace timing convention, not a bypass pipeline. The original local harness is retained for comparison; the new harness measures actual top-level execution and side effects with race-free reset.

The accepted-read defect had been fixed in6328113: accepted A6 previously became idle-bus DE at writeback. The compliance bus now additionally delays the selected echo transaction before acceptance and does not impose its busy state on unrelated ports. The CPU has no architectural I/O timeout: a deliberately unready external device can stall indefinitely, as R11/R19 permit. All implemented standard peripherals complete their transactions finitely.

<!-- pagebreak -->

## 4. Complete implemented control-signal table

Enables below are asserted in WRITEBACK (W), except io_rd/io_wr which are asserted in EXECUTE/IO_WAIT (E/I) until one accepting edge. FETCH has no architectural writes. All unused control outputs default zero; unused WB selection defaults0. pc_en=1 in W except HLT. Direction is IR[8], presented to the controller as cond[0] only for opcodeE. Bcc uses the original cond[2:0] [1, §§3.3,6.2–6.3].

| Opcode / instruction | RF W | RAM W | IO E/I | Flags W | WB mux | PC W |
| --- | --- | --- | --- | --- | --- | --- |
| 0 NOP | 0 | 0 | none | 0 | unused0 | increment |
| 1 LDI | 1 | 0 | none | 0 | 2 immediate | increment |
| 2 LD | 1 | 0 | none | 0 | 1 RAM | increment |
| 3 ST | 0 | 1 | none | 0 | unused0 | increment |
| 4 ADD | 1 | 0 | none | 1 | 0 ALU | increment |
| 5 SUB | 1 | 0 | none | 1 | 0 ALU | increment |
| 6 AND | 1 | 0 | none | 1 | 0 ALU | increment |
| 7 OR | 1 | 0 | none | 1 | 0 ALU | increment |
| 8 XOR | 1 | 0 | none | 1 | 0 ALU | increment |
| 9 SHL | 1 | 0 | none | 1 | 0 ALU | increment |
| A SHR | 1 | 0 | none | 1 | 0 ALU | increment |
| B CMP | 0 | 0 | none | 1 | unused0 | increment |
| C JMP | 0 | 0 | none | 0 | unused0 | load addr9 |
| D Bcc | 0 | 0 | none | 0 | unused0 | load if taken |
| E IN | 1 | 0 | read | 0 | 3 io_sample | increment |
| E OUT | 0 | 0 | write | 0 | unused0 | increment |
| F HLT | 0 | 0 | none | 0 | unused0 | hold |

The two opcodeE rows are directions of one opcode, not additional instructions. CMP enables flags but never RF. ST takes its address from rs1 and its data from rd, since FormatM stores the source in bits11:9. OUT likewise reads rd. Other R operations use rs1 and rs2. SHR shifts zero into bit7; carry receives the old bit0. ADD/SUB/CMP share a nine-bit sum; SUB carry1 means no borrow. Signed ordering must combine N and V in software. A taken conditional self-loop cannot escape without changing state externally, because branches preserve flags; this ambiguity in T26 is reported rather than hidden.

<!-- pagebreak -->

## 5. Module interfaces, memories and complete standard I/O

| Block | Interface and timing | Important boundary |
| --- | --- | --- |
| prog_counter | clk,rst_n,en,load,9-bit target/PC | 1FF wraps000 |
| instr_memory | clk compatibility,9-bit addr,16-bit data,IMAGE | Combinational ROM; padded image under synthesis |
| instr_decoder | 16-bit IR to opcode/rd/rs1/rs2/imm/addr/cond/port/dir | Pure slices; reserved patterns undefined |
| register_file | Two3-bit read addresses,two8-bit values,one write | Old value before edge,new after NBA; R0 writable |
| alu / flags_reg | Two bytes/op to result/ZNCV;clocked flag enable | Single shared add/sub expression |
| data_memory | 8-bit address/data,sync write,async read | Reset extension documented against §5.9 |
| control_unit / CPU | Frozen control and retire interfaces | Accepting I/O edge differs from retirement |
| io_bus / uart | Frozen CPU-side bus;board outputs;optional serial pins | No simulation-only UART dependency |

The bus now implements switches00, buttons01, LEDs02, hexadecimal value10, digit enables11, UART TX20/RX21/status22, standard timer30/control31 and SLOW_ECHO40. Unmapped and wrong-direction reads return00. Unmapped writes are discarded. Ordinary accesses acknowledge immediately only when requested. Busy UART writes are acknowledged but ignored as specified; they do not hang the CPU.

The byte-wide free-running timer increments once per enabled system clock and wraps modulo256. Control bit0 sets enable; bit1 clears the counter with priority over increment. It is independent of the optional two16-bit event counters. The hexadecimal driver shows00HH using an explicitly documented active-low abcdefg encoding and multiplexed active-low an pins. Each enable bit gates its corresponding digit; zero blanks all. Scan division is configurable for a future actual board clock. Inputs are assumed already debounced, matching the PDF.

UART is an8N1 serializer/receiver with configurable clocks per bit, a two-register RX synchronizer, start-center validation, data/stop sampling and one-byte receive mailbox. Reading RX clears valid on acceptance. Busy writes cannot replace the in-flight frame. Framing-error discard and unread-byte retention on overrun are explicit decisions for behavior not defined by the PDF. The real serial test injects H,i,! and independently decodes the TX wire. This establishes digital RTL behavior, not analog serial quality or board-level baud tolerance.

<!-- pagebreak -->

## 6. Actual clock-level instruction examples

The exact minimal program assembles to1205,1403,4650,F000 at addresses000–003. FETCH first captures1205 at35ns; at55ns the RF accepts immediate05 into R1 without changing flags. LDI R2,3 commits03 at85ns. ADD fields select destination3,source1,source2: ALU inputs05/03 produce08 and ZNCV0000; the115ns writeback edge writes R3 and retires the ADD. HLT retires at145ns. Twelve active clock edges execute four instructions: CPI3, not one instruction per clock [4].

The existing three-iteration program loads R1=3,R2=0,R3=1. Each iteration accumulates one in R2, decrements R1, compares R1 against reset-zero R0, and branches on Z. BNE targets003 twice, then falls through007. Sixteen instructions retire across48active edges; final R1=00,R2=03. The retained per-edge record contains ROM/IR/FSM before/after state, flags, exact PC changes and RF reconstruction, checked against the unchanged course model.

In the walkthrough, ST writes05 to RAM[2A] at205ns. ST's source comes from rd; LD reads the same address through WB mux1. The memory is a separate address space: later IN/OUT cannot corrupt it. The current echo implementation gives45active edges and three stalled request edges for14retirements. Its new accepting-edge timeline is in the current-transfer SVG/VCD [4]. The earlier47-edge capture is preserved as dated history, not quoted as current RTL timing.

![Real current CPU delayed transfer](../docs/evidence/spec/current-transfer.svg)

The UART example is the original seven-word non-halting AppendixB.4 loop. It reads22, masks RX-valid bit1, repeats while clear, reads21 to consume, writes20 to echo, then jumps back. The real serial fixture sends48,69,21 and checks exactly those three output frames, valid clearing, busy transitions, unchanged RAM and preserved I/O flags. It ends after explicit success conditions rather than treating a watchdog timeout as PASS. C40 additionally replays accepted external input/status through the unchanged instruction-level model and compares every retirement.

<!-- pagebreak -->

## 7. Optional PWM and event timers; design-decision record

The event controller uses50–5F, two16-bit counters/thresholds, gated sticky flags, fixed source priority and write-one-to-clear. Software polls58, handles an event through ordinary instructions and clears59. A stored vector nibble does not create a CPU IRQ, stack or automatic handler entry. Standard timer30/31 is a separate peripheral. PWM60–6A has independent16-bit period/duty and8-bit dead-time per channel, low/high byte accesses and readback. Program while disabled for coherent multi-byte settings; live writes are not atomic.

At period255 and zero dead-time, actual high-pin counts are0,64,128,191,255. The zero-duty case holds both sides low. In the nonzero-dead-time demo B usesP12,D5,T2 and measures high3,low5,both-off4clocks. During the original integrated smoke, a52-edge timer-software interval contains17retirements and no PWM configuration writes. Independent A/B periods remain16/24clocks, with1/2-clock blank gaps and no observed overlap. These results are remeasured from fresh VCDs [4].

The following records distinguish existing evidence-supported choices from new choices made in this compliance pass. They are engineering rationale, not claims that an unnamed student personally made a historical decision.

| Decision | Rejected alternative | Reason / evidence |
| --- | --- | --- |
| Retain serialized multi-cycle core | Add pipeline/prefetch | Existing precise traces and simple stalls; no unverified hazards |
| Latch accepted IN byte | Use live bus at WB | Reproduced A6→DE bug;6328113 fix |
| Parallel reset RAM | Leave bytes uninitialized | R6/R16 and all-address readback; block-RAM efficiency deferred |
| Separate optional wrapper | Alter frozen ISA/top | Preserve common grading interfaces and disjoint port decode |
| Registered PWM blanking | Merely invert low output | Complement inversion cannot create both-off dead-time |
| Synthesizable UART plus serial shell | Permanently empty simulation RX | Needed actual received-byte proof without changing frozen top pins |
| Per-transfer pre-ack echo delay | Global post-ack busy | R19/R20 and0–7wait contract; unrelated ports remain available |
| Live byte PWM configuration | Add shadow/atomic commit | Preserve working add-on; transient limit explicitly documented |

<!-- pagebreak -->

## 8. Measured cost, limitations and references

CPI is active execution edges divided by retired instructions, including stalled requests and retiring HLT but excluding reset and post-halt observation. Polling instructions are execution work, not bus-stall cycles. Six fresh profiles use the real top or extended top, with their source hashes and VCDs recorded [4].

| Program | Retired | Active clocks | Stalls | CPI | Observed result |
| --- | --- | --- | --- | --- | --- |
| Multiply | 51 | 153 | 0 | 3.000 | LED5B |
| Popcount | 44 | 132 | 0 | 3.000 | LED06 |
| Bubble sort | 478 | 1434 | 0 | 3.000 | Eight bytes ascending |
| Walkthrough | 14 | 45 | 3 | 3.214286 | RAM2A=05,LED05 |
| Legacy T34 | 4 | 15 | 3 | 3.750 | Echo03 readback |
| PWM/event smoke | 75 | 225 | 0 | 3.000 | LEDA5,readback,clear |

The sort costs24preload instructions plus454algorithm instructions. Lack of ADDI occupies a register holding1 and forces separate constant loads. No hardware multiply means repeated addition consumes51instructions. MOV expands to OR, consumes instruction space and updates flags. There is no call stack for software reuse. These are concrete costs of the frozen ISA, not defects to repair by changing it.

Generic synthesis maps the core to5713generic cells/2169flip-flop bits and the changed extended system to9101/2499, versus8561/2420 before standard-I/O completion. Standalone io_bus uses687/110, UART266/45, and the serial system6493/2279. PWM1426/140 and event controller980/80 remain unchanged. Seven targets have zero inferred latch cells;40CPU netlist traces and six netlist benches pass, including a public-pin serial Hi! test. These counts are not FPGA LUT/BRAM utilization and establish no frequency, power or routed timing.

Remaining requirements include private-suite grading, instructor interpretation of RAM reset/serial pins/self-branch ambiguity, genuine signed ownership, reciprocal partner review, individual oral defence and a real recorded video. No audio or original e-learning announcement was found; no transcript or later board requirement can be authenticated. Future proposals are buffered PWM updates, optimized software and a carefully verified pipeline or IRQ only after permission; none is counted as implemented.

### References

[1] Original DSD8-Processor-Project-Specification.pdf v1.0, §§2–9 and AppendicesA–C, repository root. [2] DSD-8 Processor Project Kickoff.pdf, slides14,24–32. [3] doc/design_report_template.md. [4] docs/evidence/spec/current.json; docs/CONFORMANCE_REPORT.md; docs/evidence/spec/contracts.zip; docs/SYNTHESIS.md and source-hashed synthesis summary. [5] rtl/*.v and self-checking tb/*.v. [6] Icarus Verilog documentation, steveicarus.github.io/iverilog/; Yosys documentation, yosys.readthedocs.io. Sources are course documents and implementation evidence; they do not imply external certification.
