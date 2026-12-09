# TrySync / TriSync DSD-8 — Archived 32-chapter documentation draft

## 1. Title page

**Sukkur IBA University**

**Digital System Design course**

**DSD-8 processor, standard I/O, timer/event controller and complementary PWM**

Muhammad Zuhaib · Farooq Ahmed · Abdul Wasia

Documentation edition: **9 December 2026**. Measurements refer to the retained current specification and synthesis snapshots, not a newly claimed hardware campaign.

| Submission detail | Record |
| --- | --- |
| Project names | TrySync / TriSync, as used in repository and presentation |
| Student IDs | **To be confirmed by team** |
| Instructor, section and academic session | **To be confirmed by team** |
| Implementation scope | Synthesizable Verilog RTL, simulation, generic synthesis and zero-delay netlist verification |
| Main editable source | `doc/ENGINEERING_REPORT.md` |
| Browser edition | [Engineering website](../docs/engineering.html) |
| Rendered report | [Engineering PDF](../docs/reports/TrySync_Engineering_Report.pdf) |

### Document control and reading guide

The report develops the complete argument from requirements to implementation, fault discovery and measured results. Chapters 7–16 explain the hardware; Chapters 17–23 explain development and verification; Chapters 24–27 connect real waveforms, netlists and demonstration outcomes. Chapters 28–32 discuss lessons, limits, references and reproduction.

Figures are either clearly identified source-derived explanations, authentic GTKWave captures, VCD-derived plots, actual synthesis hierarchies, or verbatim log renderings. Source-derived diagrams are not measurements. The figure inventory and machine-readable provenance are linked in Appendix A.

The original [design](DESIGN_REPORT.md) and [verification](VERIFICATION_REPORT.md) deliverables remain useful focused reports. This comprehensive volume supplements them with technical explanation, development history, real screenshots and a navigable browser edition. The existing editable viva deck is inspected as a presentation artifact; its earlier measurements do not supersede current logs.

<!-- pagebreak -->

## Report contents

The PDF bookmarks and browser contents provide chapter navigation. Page references correspond to this rendered edition and are checked against the actual PDF text.

| Chapter | Title | Page |
| --- | --- | ---: |
| 1 | Title page | 1 |
| — | Report contents | 2 |
| 2 | Abstract | 3 |
| 3 | Introduction | 4 |
| 4 | Team and delegation of tasks | 5 |
| 5 | Gantt chart / project timeline | 6 |
| 6 | Tools and environment | 7 |
| 7 | DSD-8 overview | 8 |
| 8 | System requirements | 9 |
| 9 | Hardware architecture | 10 |
| 10 | CPU datapath and control | 11 |
| 11 | Instruction format and execution flow | 12 |
| 12 | Module-by-module implementation | 13–14 |
| 13 | Additional add-on introduction | 15 |
| 14 | PWM design and implementation | 16–17 |
| 15 | Timer and standard I/O design | 18 |
| 16 | UART implementation | 19 |
| 17 | Process of development | 20 |
| 18 | Gradual module integration | 21 |
| 19 | Reported bugs and fixes | 22 |
| 20 | Testbench design strategy | 23 |
| 21 | Unit verification results | 24 |
| 22 | Integration verification results | 25 |
| 23 | Conformance testing | 26 |
| 24 | Real waveform evidence | 27–30 |
| 25 | Synthesis and post-synthesis testing | 31 |
| 26 | Performance analysis | 32 |
| 27 | Demonstration programs | 33 |
| 28 | Discussion and lessons learned | 34 |
| 29 | Limitations | 35 |
| 30 | Conclusion | 36 |
| 31 | References | 37 |
| 32 | Appendices | 38–39 |

<!-- pagebreak -->

## 2. Abstract

This project implements and verifies the course-defined DSD-8 processor, an eight-bit Harvard architecture with sixteen-bit instruction words, a nine-bit program counter, eight writable byte registers and 256 bytes of data RAM. A serialized controller coordinates fetch, execute and writeback, with an explicit wait state for peripheral transactions. An in-order retirement interface exposes instruction identity, register and memory writes, and post-instruction flags for comparison with the course reference model.

The system includes switches, buttons, LEDs, a hexadecimal display, a synthesizable 8N1 UART, a byte-wide standard timer and delayed SLOW_ECHO. Separate optional address windows implement two sixteen-bit event timers and two complementary PWM channels with independent period, duty and dead-time settings. Optional events are handled by software polling. No automatic interrupt entry or ISA extension is claimed.

The retained current campaign records 22 self-checking unit/integration benches and 40 repository trace cases, giving 62 unique baseline passes. Forty additional public bounded contract executions pass, with overlapping coverage and an explicitly partial interpretation of the taken-self-loop requirement. Seven generic synthesis targets contain zero inferred latches. Forty netlist trace comparisons and six netlist benches pass. A real serial stimulus/decoder exchanges `Hi!`; the extended smoke program completes in 225 active clocks and drives LEDs to `A5`.

The engineering findings are as important as the pass counts. A volatile responder revealed that input data must be sampled on acceptance rather than at later writeback. Random-bin accounting revealed invalid stimulus indices despite an earlier PASS. Functional netlist testing exposed a synthesized all-zero ROM after structural checks had succeeded. These failures motivated stronger edge-aware tests and evidence integrity controls.

Results support bounded digital functional behavior and reproducibility. They do not establish a private grade, physical FPGA operation, routed timing, analog serial tolerance or a power-stage guarantee. Signed contributions, individual defence and a recorded video remain human completion items.

**Keywords:** multi-cycle CPU; Harvard architecture; RTL verification; I/O handshake; UART; complementary PWM; dead-time; generic synthesis; trace comparison.

<!-- pagebreak -->

## 3. Introduction

A small processor is a useful digital-design exercise because errors often arise at interfaces rather than within an isolated arithmetic expression. The instruction decoder must agree with the assembler; memory timing must agree with control; flag updates must agree with branches; and a peripheral must deliver data on the edge at which the CPU actually accepts it. DSD-8 makes these relationships inspectable without requiring a large commercial instruction set.

The project goal is a credible engineering implementation of the frozen course contract. Its principal deliverable is not a decorative interface: it is a chain of evidence from assembly and RTL through automatic checks, recorded waveforms and synthesized functional behavior. This report makes that chain understandable to a professor reviewing requirements, a beginner learning clocked systems and an employer assessing engineering judgment.

### Scope and terminology

“Eight-bit” describes register and arithmetic width, not instruction or address width. “Harvard” means separate instruction and data storage. Here, port I/O is a third address space: `IN 0x40` does not read RAM location `0x40`. “Retirement” denotes completion of one architectural instruction. “Acceptance” denotes an I/O transfer at a rising edge with request and ready; it precedes IN retirement.

The project name appears as both TrySync and TriSync in existing assets. This report retains both spellings rather than implying two designs. The module named `interrupt_controller` is a polled event peripheral: its name alone is not evidence of a CPU interrupt architecture.

### Evidence method

Requirements come from the original specification and kickoff [R1–R2]. Implementation claims are checked against RTL and benches [R3]. Current counts and timing come from recorded logs, VCDs and manifests [R4–R6]. The repository also contains older captures; these remain historical evidence, particularly for pre-correction echo timing. Chapter 24 uses new actual GTKWave captures opened from the current retained dumps. Human roles and unpublished grades are never inferred from filenames, ownership placeholders or a screenshot.

<!-- pagebreak -->

## 4. Team and delegation of tasks

The named team consists of Muhammad Zuhaib, Farooq Ahmed and Abdul Wasia. The current repository does not support assigning all RTL modules to these individuals. Source comments such as “Member A” and “Shared” are starter role labels, not signed delegation. Git authorship establishes a recorded publication identity, not sole authorship, hours worked or personal understanding.

| Member | Repository-supported observation | Required confirmation |
| --- | --- | --- |
| Muhammad Zuhaib | No identifiable author entry in the inspected team record | Personal files, tests/reviews, decisions and reflection: **to be confirmed by team** |
| Farooq Ahmed | No identifiable author entry in the inspected team record | Personal files, tests/reviews, decisions and reflection: **to be confirmed by team** |
| Abdul Wasia | Named records include accounting, PWM/deliverables and showcase commits | Distinguish personal implementation, integration, review and AI-assisted changes |

The [editable team record](../docs/TEAM.md) documents the available commit references. It also records AI assistance: `Copilot` is an attribution, not a fourth student. The 4-Dec implementation record identifies authorized publication provenance but cannot demonstrate that a student independently implemented every change.

### Delegation record to complete

Each member should identify a concrete artifact, explain one technical decision, name a test personally run or reviewed, and sign/date that account. A useful contribution statement links a commit, log or dated review and states the member's actual participation. Non-Git work can be recorded honestly with its evidence rather than excluded or guessed.

The existing individual viva packets prepare a ten-minute no-notes defence. Speaking order in the 31-slide deck and recording storyboard is separate from design ownership. No packet proves attendance or approval. Until genuine confirmation arrives, all allocation and personal-reflection fields remain **to be confirmed by team**. This preserves an assessable project without inventing student testimony.

<!-- pagebreak -->

## 5. Gantt chart / project timeline

Figure 1 presents actual dated deliveries. A conventional Gantt chart implies task start/end intervals and allocation; no time logs or signed historical plan support reconstructing those intervals. The milestone chart therefore shows verified delivery points and leaves work durations unknown.

![Recorded delivery milestones](../docs/assets/engineering/timeline.svg)

**Figure 1 — Evidence-backed project timeline.** Dates and revision identifiers come from the recorded team milestones and Git history. The chart does not claim continuous work across intervals, individual ownership or effort estimates.

| Phase | Actual delivery evidence | Engineering significance |
| --- | --- | --- |
| Starter, 20 Oct | `86b8c02` | Common interfaces and course tools |
| Processor, 27 Oct | `a684414` | CPU and event integration baseline |
| Test corrections, 3 Nov | `66f8789` | Compile/runner behavior distinguished from functional failures |
| Accounting, 19 Nov | `c14e089` | Duplicate sample pipelines separated |
| Protocol correction, 1 Dec | `6328113` | Accepted IN byte retained correctly |
| Synthesis correction, 3 Dec | `5978aad` | Padded ROM initialization and passing netlist behavior |
| Standard I/O, 4 Dec | `f17de7a` | UART, timer, display and pre-ack echo completed |

Course milestones use relative weeks W11–W16. They are not evidence of absolute student planning dates. The team record's proposed recording windows remain proposals, not completed work. This documentation edition records the later presentation/report work without backdating it into those delivery phases.

<!-- pagebreak -->

## 6. Tools and environment

The functional workflow uses Python 3.10+ with Icarus Verilog (`iverilog`, `vvp`). The regression, VCD parser and original static evidence builder use the Python standard library. GTKWave provides interactive waveform inspection. The current retained manifests record exact tool/platform strings rather than relying on the reader's installed version.

| Tool or artifact | Role | Scope qualification |
| --- | --- | --- |
| Course assembler and simulator | Instruction encoding and expected retirement traces | Unmodified starter tools used by public contract generation |
| Icarus Verilog | Compile and run actual RTL/testbenches | Digital event simulation |
| GTKWave | Inspect actual VCD signal histories | New screenshots are real application-window captures |
| Yosys 0.71, `synth -noabc` | Generic mapped netlists and structural checks | No FPGA vendor mapping or routed delay |
| Python scripts | Runners, scoreboards, VCD measurements and reports | Source and evidence paths remain inspectable |
| ReportLab / PyMuPDF / Markdown | Optional comprehensive PDF/browser build | Documentation tools, not CPU execution models |
| PowerPoint OOXML | Editable 31-slide viva deck with 31 note records | Earlier presentation snapshot, not fresh measurements |

Windows paths containing spaces exposed a bundled Icarus child-process issue. The project runner uses a temporary drive alias and compiles/runs within the same alias so embedded tool paths remain valid. Quoting the outer executable alone had not solved the child invocation problem.

Reproduction starts with `python scripts/run_all.py`, followed by the public contracts and offline evidence validator. Optional document dependencies and exact build commands are in [DOCUMENTATION_BUILD](../docs/DOCUMENTATION_BUILD.md). The new documentation generator reads retained artifacts and does not silently rerun or replace the measurement campaign.

The GUI captures require an interactive Windows desktop and Pillow. Their full window images are retained; print crops remove unused blank space only, and record crop coordinates and hashes. No artificial waveform trace is drawn into a screenshot.

<!-- pagebreak -->

## 7. DSD-8 overview

The architecture combines a small programmer model with enough control and peripheral behavior to expose realistic design issues. The fixed instruction word is sixteen bits. A nine-bit PC selects one of 512 instruction words. Eight general-purpose registers and the ALU are byte-wide. Data RAM contains 256 independently addressed bytes. R0 is writable; software must not assume it is a hard-wired zero register.

| Architectural property | Implemented contract |
| --- | --- |
| Program memory | 512 × 16, combinational instruction output |
| Data memory | 256 × 8, combinational read, synchronous write/reset clear |
| Register file | Eight × 8, two combinational reads, one synchronous write |
| Condition state | Z, N, C, V |
| Instruction classes | Immediate, memory, register ALU, control flow, port I/O, halt |
| Port space | 256 byte addresses with byte data |
| Completion | In-order ten-field trace, HLT retires once |

The sixteen opcode values include a shared I/O opcode, whose direction bit distinguishes IN from OUT. Conditional branches select one of eight predicates over Z/N/C/V. Signed less-than is not an independent condition; software must combine sign and overflow correctly. There is no hardware multiply, call stack, pipeline or automatic interrupt entry.

At normal readiness, one instruction takes FETCH, EXECUTE and WRITEBACK edges. An unready I/O responder adds wait edges while the current instruction remains active. This simple sequencing avoids pipeline hazards and makes retirement precise, at the cost of a minimum measured CPI of three for the retained ready-only programs.

The complete baseline top adds instruction ROM and standard I/O to the CPU. Optional PWM/events are selected in the extended wrapper. Actual serial pins are exposed by the separate UART wrapper. Figure 3 in Chapter 9 makes these boundaries explicit; they must not be collapsed into an unevidenced all-feature board shell.

<!-- pagebreak -->

## 8. System requirements

The course specification is authoritative [R1]. The detailed [compliance matrix](../docs/FINAL_SPEC_COMPLIANCE_MATRIX.md) tracks R1–R25, milestones and deliverables. This chapter groups the most consequential engineering contracts and identifies their observable proof.

| Requirement group | Implemented interpretation | Evidence |
| --- | --- | --- |
| Programmer model | Fixed widths, encodings and writable R0 | Decoder/RF benches and T/C traces |
| Arithmetic and flags | ADD/SUB/logic/shifts/CMP update ZNCV; other instructions preserve | Directed/random ALU and public flag contracts |
| Storage | PC wrap, initialized/reset RAM and separate ROM/RAM/ports | Memory/PC benches and all-RAM scoreboards |
| I/O completion | Request held until ready; IN sampled on accepting edge | Volatile responder bench, C34 and waveforms |
| Standard peripheral map | All required ports implemented with direction semantics | Standard-I/O and UART tests |
| Reporting | One ordered retirement per instruction, including HLT | Ten-field comparisons, halt observation |
| Additional functions | Disjoint optional port ranges; unchanged ISA | Extended integration and isolation bench |

Two interface interpretations require instructor confirmation. The RAM interface section omits a reset input while reset requirements require clearing; the implementation retains its documented reset extension. The frozen top has no UART pins, so the serial wrapper provides genuine RX/TX while the original top holds RX idle. Neither ambiguity is concealed by a blanket “100% compliant” statement.

Public C26 also retains a taken-self-loop escape qualification. A branch that preserves flags cannot spontaneously escape its own taken self-loop without state changes elsewhere. Executing the bounded public harness is therefore not the same as proving every interpretation of that wording.

![Source-derived standard port contract](../docs/assets/engineering/io-map.svg)

**Figure 2 — Standard I/O requirement map.** The diagram summarizes the implemented decode and access directions from `io_bus.v`. Full edge semantics and implementation-defined display/serial choices appear in Chapter 15 and the standard-I/O reference.

<!-- pagebreak -->

## 9. Hardware architecture

Figure 3 compares the original baseline with the implemented extension. The upper diagram is the existing `dsd8_top`: instruction ROM, unchanged CPU core, standard I/O, and the byte timer/counter at `30/31`. The lower diagram is `dsd8_interrupt_top`; it retains that baseline while adding polled event timers at `50–5F` and two-channel complementary PWM at `60–6A`. The CPU and instruction set are unchanged.

![Baseline and implemented DSD-8 block diagrams](../docs/assets/engineering/architecture-comparison.svg)

**Figure 3 — Baseline and implemented DSD-8 architecture.** Baseline standard ports remain separate from the optional event-timer and PWM windows. The event controller is software-polled; it does not provide CPU interrupt vectoring or an ISR. The separate `dsd8_uart_top` shell exposes physical serial pins. Connections describe logical RTL, not placed/routed wiring.

The standard bus acknowledges only an active request. The optional controller leaves can report constant readiness because the wrapper qualifies their use through address selection and CPU request behavior. A leaf's availability and a top-level transaction acknowledgment are different concepts; Chapter 19 documents the idle-ready defect that exposed this distinction.

`dsd8_interrupt_top` preserves the CPU's existing instruction set and uses disjoint `50–5F` and `60–6A` windows. The timer/event block has no wire causing CPU context save or vector entry. The UART shell does not add an instruction either; it connects the synthesizable UART already present in the bus to actual digital serial pins.

The design keeps memory latency transparent. ROM and RAM reads are combinational, while RAM writes commit on the clock edge. Changing to synchronous-read block RAM would require control changes and renewed verification, not merely a resource-report substitution. The current architecture favors straightforward contractual behavior and observability.

<!-- pagebreak -->

## 10. CPU datapath and control

The datapath in Figure 4 follows the actual RTL connectivity. PC selects ROM; FETCH latches the instruction and its PC tag. Decoder fields select register operands. One operand supplies the RAM address; the second operand mux selects `rd` for ST/OUT and `rs2` for register ALU operations. This is why a store can fail even when LD and arithmetic independently pass.

![Actual CPU datapath explanation](../docs/assets/datapath.svg)

**Figure 4 — Source-derived CPU datapath.** The writeback mux selects ALU, RAM, immediate or the accepted I/O sample. Control enables determine which architectural state changes; a combinational value alone is not a committed result.

![Actual five-state control flow](../docs/assets/fsm.svg)

**Figure 5 — Five-state execution flow.** FETCH and EXECUTE lead to WRITEBACK for ready instructions. I/O repeats IO_WAIT until acceptance; HLT retires once before HALTED suppresses later CPU writes.

The controller encodes FETCH=0, EXECUTE=1, IO_WAIT=2, WRITEBACK=3 and HALTED=4. These values explain the numeric state rows in GTKWave. In WRITEBACK, LDI/LD/IN and ordinary ALU operations write the RF; ST writes RAM; CMP writes only flags; JMP/Bcc choose PC load; HLT holds PC. I/O requests occur in EXECUTE/IO_WAIT rather than WRITEBACK.

The CPU's `io_sample` captures only on `io_rd && io_ready`. The later writeback mux reads that register, not the live responder. Retirement flags forward newly computed ALU flags at the committing edge so the trace represents post-instruction state even before nonblocking assignments settle. This is an observation convention, not pipelined forwarding.

<!-- pagebreak -->

## 11. Instruction format and execution flow

The decoder slices overlapping fields unconditionally. Opcode occupies bits 15:12; `rd` and branch condition share 11:9; `rs1` is 8:6; `rs2` is 5:3; immediate/port is 7:0; branch address is 8:0; I/O direction is bit 8. The opcode determines which slices matter. Reserved patterns remain undefined rather than becoming undocumented extensions.

| Opcode | Instruction | Architectural writeback |
| --- | --- | --- |
| 0 / 1 | NOP / LDI | None / immediate to RF |
| 2 / 3 | LD / ST | RAM to RF / RF byte to RAM |
| 4 / 5 | ADD / SUB | RF result and flags |
| 6 / 7 / 8 | AND / OR / XOR | RF result and flags |
| 9 / A | SHL / SHR | RF result and flags; SHR zero-fills |
| B | CMP | Flags only |
| C / D | JMP / conditional branch | PC load, conditional for D |
| E | IN / OUT | Accepted byte to RF / peripheral side effect |
| F | HLT | One retirement, then halt |

The minimal sequence `1205 1403 4650 F000` encodes LDI R1,5; LDI R2,3; ADD R3,R1,R2; HLT. The first load commits at 55 ns, the second at 85 ns, ADD at 115 ns and HLT at 145 ns. Twelve active clocks retire four instructions. Chapter 24 shows the actual signal histories.

Carry and overflow answer different questions. For SUB/CMP, C=1 means no unsigned borrow. Signed ordering depends on N and V together, not N alone. Branch predicates are Z/~Z, C/~C, N/~N and V/~V. Instructions not in the flag-setting group preserve flags, including I/O. A MOV pseudo-instruction expands to OR and therefore changes flags; it is not an extra opcode or flag-preserving move.

<!-- pagebreak -->

## 12. Module-by-module implementation

### Core and storage modules

The implementation is divided so that local invariants can be checked before complete programs are run. The [RTL atlas](../docs/modules.html) supplies additional signal-level commentary. The table below records as-built behavior rather than assigning starter ownership labels to students.

| Module | Behavior and interface boundary | Verification focus |
| --- | --- | --- |
| `prog_counter` | Nine-bit synchronous reset/enable/load; wrap at 1FF | Hold, branch load, reset and wrap |
| `instr_memory` | IMAGE-bound 512-word combinational ROM; separate simulation/synthesis initialization | Sparse endpoints, image contents and synthesized execution |
| `instr_decoder` | Pure instruction-field slices | Worked encodings and all formats |
| `register_file` | Eight byte registers, two async reads, one clocked write | Every register, R0, reset and old/new edge behavior |
| `alu` | Shared add/sub arithmetic, logic, shifts and flags | Independent model, boundary pairs and random bins |
| `flags_reg` | Enabled ZNCV storage; reset priority | Hold/capture/order and reset |
| `data_memory` | Async read, edge write, parallel reset clear | All 256 bytes, walking patterns and readback |
| `control_unit` | Five-state controller with quiet defaults | Opcode enables, stalls, branch predicates and halt |
| `dsd8_cpu` | Datapath integration and ordered trace | Accepted-data preservation and full programs |

The ALU uses byte results but widened intermediate arithmetic for carry. The RF and RAM expose current addressed data combinationally, allowing writeback without an extra memory-read state. PC update occurs at instruction completion, while the latched PC tag preserves the identity of the retiring instruction.

RAM reset behavior is intentionally visible and expensive in a generic flip-flop mapping. Its 2,048 storage bits dominate much of the CPU's 2,169 FF-bit count. The report does not claim that this maps to efficient FPGA block RAM. An alternative inferred memory style must retain the required reset/read contract or be explicitly approved and reverified.

Module boundaries are verification boundaries, not proof of correctness by themselves. A locally correct RAM and decoder can still be connected incorrectly, which is why integration scoreboards inspect actual writes and complete memory state.

<!-- pagebreak -->

### 12.1. Peripheral and system modules

| Module | Behavior and integration | Important limitation |
| --- | --- | --- |
| `io_bus` | Standard decode, display scan, timer, delayed echo and UART instance | Original top has no external RX pin |
| `uart` | 8N1 TX shift/count and synchronized RX sampler/mailbox | One receive byte; baud drift uncharacterized |
| `interrupt_controller` | Two counters, thresholds, sticky events, masking, W1C and source priority | Polled peripheral, no CPU IRQ |
| `pwm_controller` | Byte register interface and two channel instances | Live multi-byte updates are non-atomic |
| `pwm_channel` | Phase count, desired-side compare and blanking sequence | Digital synchronous outputs only |
| `dsd8_top` | ROM, CPU and standard I/O with frozen original pins | RX tied idle |
| `dsd8_interrupt_top` | Standard I/O plus address-selected event/PWM blocks | Separate from serial wrapper |
| `dsd8_uart_top` | ROM/CPU/bus with actual RX/TX ports | Does not add the optional PWM/event shell |

Sixteen RTL files contain seventeen module definitions because the PWM channel is defined with its controller. The original atlas predates the UART additions; the source tree is authoritative for the current inventory.

The I/O bus distinguishes a selected peripheral's transaction from global availability. Standard requests acknowledge immediately except SLOW_ECHO, whose chosen delay precedes acceptance and remains local to port `40`. Writes update selected state only at the accepting edge. UART TX busy does not stall an OUT: a busy write is acknowledged and ignored according to the contract.

Display scanning converts the stored byte into hexadecimal glyphs; it is not a raw-segment register. Digit enables select active-low scan outputs. This behavior is verified with all sixteen glyphs and masks, while board-specific polarity/scan choices remain documented integration decisions.

The wrapper hierarchy also matters in synthesis. The fixed-ROM system is image-bound and its logic count can change with program contents. The core-only netlist instead accepts external instruction data, allowing all forty program traces to run without resynthesizing each image. These are different experimental setups, not contradictory resource results.

<!-- pagebreak -->

## 13. Additional add-on introduction

The optional functions demonstrate that a stable processor can control useful concurrent hardware through a small port contract. They are genuine Verilog modules, not Python services or scripted browser behavior. Host scripts assemble and measure; clocked RTL performs counting, event capture and pulse generation.

Two sixteen-bit timers and event/status logic occupy `50–5F`. Two PWM channels occupy `60–6A`. These windows do not collide with standard UART `20–22`, standard timer `30/31` or delayed echo `40`. Figure 3 shows how the extended wrapper selects them while preserving the original CPU interface.

### Integration invariants

Only the addressed peripheral should observe a write. Read data must correspond to the selected port. Delayed echo must not block unrelated standard or optional accesses. Autonomous counters/PWM must continue while the CPU polls, waits or halts unless software disables them. Add-ons must not change instruction encodings, flags or retirement ordering.

The event block exposes status and priority for ordinary software dispatch. The stored vector-base nibble is readback state; it does not push PC, save registers or transfer control. A real interrupt mechanism would require a defined CPU request, entry/return and context convention. None is inferred from `irq_*` signal names.

The PWM block exposes period, requested duty and dead-time. Its actual output duty is affected by blanking and may differ materially from the programmed fraction. Chapter 14 derives that relationship and shows measured examples. Register readback tests verify programming separately from pin timing tests, so a correct register map cannot conceal incorrect pulse generation.

The combined smoke reads all configuration bytes into RAM, polls an event, drives a visible LED result, clears the event and disables PWM before HLT. A separate coexistence bench exercises standard timer/echo while optional functions run. Together they test decode isolation and software-to-hardware behavior rather than merely instantiating modules.

<!-- pagebreak -->

## 14. PWM design and implementation

Each channel has independent sixteen-bit period P and duty D, plus eight-bit dead-time T. The common control byte enables A/B independently. Figure 6 summarizes the exact port map; full low/high-byte behavior is in [interrupt_addon](interrupt_addon.md).

![PWM register map from RTL](../docs/assets/engineering/pwm-map.svg)

**Figure 6 — PWM programming contract.** All listed bytes support readback. Sixteen-bit values are written through separate low/high accesses, with no shadow register or atomic commit. Configure disabled channels before enabling to avoid intermediate settings.

For P > 0, phase runs through 0 to P−1 and the nominal repetition frequency is `f_clk / P`. For zero dead-time and an intermediate duty, the high request lasts D clocks. A side change first drives both outputs low, stores the pending side and counts blanking clocks before activating the new side.

For stable settings satisfying `0 < D < P` and `T < min(D, P−D)`, steady-state widths are:

| Quantity | Clocks per period |
| --- | --- |
| High-side active | D − T |
| Low-side active | P − D − T |
| Both outputs off | 2T |
| Total | P |

This formula explains why a five-clock requested high interval can produce only three high-side clocks with T=2. Complementary output does not mean simple logical inversion: dead-time deliberately creates intervals where both pins are low. Figure 15 shows the actual waveform.

The phase wrap uses `phase_count >= period−1`, allowing a reduced live period to recover on the next PWM edge. Live duty takes effect on the next comparator sample. These behaviors are explicitly exercised by the controller bench; they should not be assumed from a static formula alone.

<!-- pagebreak -->

### 14.1. PWM boundaries, programming and measured behavior

Reset or disable clears phase/blanking state and drives both outputs low synchronously. P=0 or D=0 also holds both sides low. D≥P requests continuous high-side activity after startup dead-time. If T is as long as a requested side interval, a pulse can be suppressed; the intermediate-duty width formula is not valid for every setting.

| Retained experiment | Settings | Measured result |
| --- | --- | --- |
| Compact channel-B demo | P12 / D5 / T2 | High 3, low 5, blank 4 clocks |
| Integrated channel A | P16 / D6 / T1 | High 5, low 9, blank 2 clocks |
| Integrated channel B | P24 / D9 / T2 | High 7, low 13, blank 4 clocks |
| Period-255 sweep | T0; D=0,64,128,191,255 | High counts exactly 0,64,128,191,255 |

The zero-duty sweep confirms this design's deliberate both-off behavior rather than assuming that low-side activity fills the whole period. Boundary benches additionally test independent channels, readback, maximum period/wrap, reset, disable and live changes.

The CPU smoke uses ordinary LDI/OUT to write period/duty/dead-time, enables both channels and reads ports `61–6A` plus `60`. Bytes are stored in RAM `F0–FA` as `10 00 06 00 01 18 00 09 00 02 03`. These readbacks prove the configuration path; output-change measurements prove the waveform path.

During a retained 52-edge interval, the CPU retires seventeen instructions while making no PWM configuration writes. Both channels continue at 16/24-clock periods with 1/2-clock blanking. This demonstrates autonomous digital operation while software services events, not a CPU toggling each PWM edge.

The outputs are synchronous logic signals. No gate driver, power stage, analog dead-time margin, emergency shutdown, physical non-overlap guarantee or FPGA pin measurement follows from the RTL result. Chapter 29 records these scope limits without treating speculative hardware as a completed feature.

<!-- pagebreak -->

## 15. Timer and standard I/O design

The standard byte timer at `30/31` is distinct from the optional sixteen-bit event timers. When enabled, it increments each clock and wraps modulo 256. Writing control bit0 sets enable; bit1 clears with priority over the same edge's increment. Disabling preserves the count; clearing while disabled is supported. Figure 16 shows actual enable/count behavior, and the bench checks wrap and disabled clear.

| Optional port | Access | Exact function |
| --- | --- | --- |
| 50/51; 54/55 | R/W | A/B count low/high |
| 52/53; 56/57 | W | A/B threshold low/high |
| 58 | R | Raw sticky flags [3:0]; enabled-pending OR in bit4 |
| 59 | W | Write-one-to-clear flags [3:0] |
| 5A | R/W | Source enables [3:0], stored vector nibble [7:4] |
| 5B | R | Highest-priority enabled source ID |
| 5C | W | A enable/mode/load bits 0/1/2; B bits 3/4/5 |
| 5D/5E; 5F | W | Event/manual trigger bit 0; reserved |

Up mode flags a threshold match on the next count. Down mode counts to zero, sets the enabled source's flag and disables that timer. Load strobes copy threshold to count; they are not reset. Source enable gates event latching. Masking an already latched source preserves its visible flag but removes it from pending and priority selection. W1C can clear one flag without destroying others.

Standard switches/buttons, LED latch and hexadecimal display use Figure 2's map. Inputs are assumed debounced as specified. Display segment order/polarity and scan division are documented choices, not measured board properties.

SLOW_ECHO selects a deterministic pseudo-random delay of zero to seven wait edges before acknowledgment. Its LFSR advances on acceptance; delay state is local to port `40`. The standard bench observes all eight bins across 512 transfers. Holding request across successive accepted accesses is supported, and idle ready remains low. These details distinguish a correct handshake from a test that merely reads back a stable stored byte.

<!-- pagebreak -->

## 16. UART implementation

The UART transmits and receives 8N1 frames: one start bit, eight LSB-first data bits and one stop bit. `CLKS_PER_BIT` sets the integer bit interval; a value of at least four is required by the documented design. No board clock or physical baud rate is assumed. Figure 7 connects the serial engine to its software contract.

![UART registers and real serial path](../docs/assets/engineering/uart-map.svg)

**Figure 7 — UART software/serial interface.** TX writes start only while idle; RX reads consume the one-byte mailbox on acceptance. Status exposes busy and valid separately. Serial reception is demonstrated through `dsd8_uart_top`, because the frozen original top has no RX/TX pins.

TX stores a ten-bit frame and shifts once per bit interval. Busy writes are ignored without stalling the bus, preserving the current frame. RX first passes through two synchronization registers, validates the start center, samples eight data bits and checks the stop bit. Invalid-stop frames are discarded. The mailbox retains an unread byte on overrun; a simultaneous consume/new valid frame retains the new byte.

These framing/overrun policies resolve unspecified behavior explicitly. They are not invented private grading requirements. Two synchronizer registers do not establish a measured metastability MTBF or oscillator-tolerance budget.

The UART unit test independently decodes all 256 transmitted byte values and loops serial data through the real receiver. The standard bus bench checks receive `69`, valid status, overrun retention, read-clear and empty read. The system bench injects `48 69 21` and independently decodes exactly `Hi!`, while checking polling, RAM/flag preservation and continued non-halting execution. Figure 14 and Figure 8 retain the real wires and actual console output. This is materially stronger than a permanently empty scripted RX model.

<!-- pagebreak -->

## 17. Process of development

The repository supports a development narrative built from delivered artifacts and reproducible fixes rather than reconstructed personal diaries. The initial phase established interfaces and starter tools. Processor implementation and local trace comparisons followed. Timer/events and then PWM expanded the system through the existing I/O contract. Later review exposed protocol, coverage, synthesis and standard-peripheral gaps.

![Actual integration-console evidence](../docs/assets/engineering/integration-log.svg)

**Figure 8 — Verbatim serial integration log.** This figure renders the existing console file, including the independently decoded `Hi!` frames and explicit success conditions. It is not a terminal screenshot or a physical serial-console photograph. The source hash appears in the figure and asset manifest.

The implementation process was iterative: identify a contract, isolate it in a bench, observe a concrete failure, correct the responsible logic, then retain regression protection and evidence. Narrow tests reduced diagnosis scope; full trace and integration checks guarded against collateral behavior changes.

The most informative failures challenged assumptions. Stable echo readback had hidden a live-bus-at-writeback error. A PASS message had hidden missing valid random opcode trials. A structurally clean ROM netlist had hidden incorrect image contents. The resulting work strengthened both the implementation and the reliability of its verification claims.

The final standard-I/O pass preserved the existing CPU and ISA while completing missing UART, timer and display behavior and correcting echo acknowledgment timing. This report's new diagrams and screenshots explain those existing changes. They do not imply a new FPGA build, retroactive member ownership or a new private grading result.

<!-- pagebreak -->

## 18. Gradual module integration

Integration should establish progressively larger contracts, not merely successful elaboration. The repository's benches and artifacts support the following sequence. The ordering describes dependency and delivered evidence; exact work hours and personal allocation remain unknown.

| Integration level | Invariant established | Existing proof |
| --- | --- | --- |
| Primitive modules | Arithmetic, field slicing, storage and reset behavior | ALU/decoder/RF/flags/PC/RAM benches |
| CPU with instruction stream | Correct operand/control wiring and retirement | T01–T40 ten-field traces |
| Volatile I/O responder | Request holding and accepting-edge sampling | `tb_cpu_handshake` |
| Real ROM/baseline wrapper | ST/LD, echo, LED and halt at actual top | `tb_dsd8_top` |
| Optional controllers | Register readback plus autonomous output/event behavior | PWM/event benches |
| CPU + optional wrapper | Software programs, reads, polls and clears hardware | Extended smoke |
| Standard/optional coexistence | No decode collision or global echo blockage | `tb_standard_optional` |
| Serial shell | Real line RX/TX and CPU mailbox handling | `tb_uart_echo` |
| Generic mapped design | Synthesis preserves instruction and peripheral behavior | Forty netlist traces plus six benches |

This layering separates a bad arithmetic expression from bad mux wiring, a bad port decoder from a bad software sequence, and an RTL success from a synthesis initialization failure. Figure 3's wrapper boundaries and Figure 8's integration outcome should be read together: the former explains connectivity, while the latter records an observed execution.

The extended smoke configures channels, stores eleven readback bytes, observes an event through port `58`, clears port `59`, displays A5 and disables outputs before halt. The coexistence run separately obtains a standard count, observes/clears optional status and sees PWM rising edges. No single case is represented as proving all possible traffic interleavings.

<!-- pagebreak -->

## 19. Reported bugs and fixes

The compact register below links to the full symptom/cause/fix/evidence records [R7]. Bug IDs follow the existing graded log. Durations and unrecorded personal finders remain unknown.

| ID / module | Symptom and cause | Fix and evidence |
| --- | --- | --- |
| B01 / ALU example bench | Compiler rejected direct bit-select of function result | Local byte then select; `66f8789`, retained diagnosis |
| B02 / Windows runner | Spaced path split in tool child process | Temporary drive alias; `c14e089` / `073d18b` |
| B03 / accounting | Duplicate sample pipelines inflated distinct coverage | Compare canonical image and trace; separate totals |
| B04 / timer docs | Polled block described as automatic vectoring | Correct source-backed wording; `073d18b` |
| B05 / CPU IN | Accepted A6 became idle DE at writeback | Latch accepted data; `6328113`, volatile responder bench |
| B06 / bus | Idle acknowledged without request | Request-qualified ready; `6328113`, idle assertion |
| B07 / random bench | Only 6,718 valid opcode hits in 12,000 iterations | Bounded indices, unknown rejection, exact bin sum |
| B08 / browser | Canned trace and success after API failure | Real per-case records and error state |
| B09 / ROM synthesis | Yosys could not resolve `$fopen` | Separate simulation initialization; `5978aad` |
| B10 / ROM netlist | Zero-filled ROM executed NOPs; LED=00 after 300 clocks | Padded synthesis `$readmemh` only; passing 225-clock smoke |
| B11 / standard bus | Missing UART/timer; raw segments instead of hex | Synthesizable implementations; `f17de7a`, new standard/serial benches |
| B12 / SLOW_ECHO | Delay followed acceptance and blocked other ports | Port-local pre-ack wait; `f17de7a`, all delay bins/C34 |

B05 demonstrates an edge contract: data is owed on acknowledgment, not indefinitely. B07 demonstrates a verification defect: matching unknown/default behavior can produce a misleading PASS. B10 demonstrates why cell counts and structural checks need functional netlist testing.

Historical negative controls remain in `negative-controls.txt`; original ROM failure logs remain under synthesis evidence. They are intentional retained failures, not failures in the current regression. Fixing revisions are identified where recorded; B08's exact individual fixing commit and all historical time-to-fix estimates are not invented.

<!-- pagebreak -->

## 20. Testbench design strategy

The strategy combines independent checks with different failure sensitivities. Automatic scoreboards and trace comparison decide pass/fail; screenshots help humans explain a result but do not determine it. The full runnable cross-reference is in [TESTBENCH_STRATEGY](../docs/TESTBENCH_STRATEGY.md).

| Class | Stimulus and oracle | Faults it targets |
| --- | --- | --- |
| Unit directed | Reset, boundaries, holds, read/write directions; explicit expected values | Local logic and interface semantics |
| ALU constrained-random | Independent byte/flag model; counted bins | Broad operand/opcode combinations and invalid stimulus |
| Instruction trace | Course expected trace against all retirement fields | Decode, sequencing, writes and post-instruction flags |
| Integration scoreboard | Actual ROM/CPU/bus; RAM and output checks | Wiring and peripheral side effects absent from trace |
| Serial wire decode | Drive RX bits; independently decode TX bits | Real serializer/receiver behavior |
| Public bounded contracts | Generated expected/actual artifacts, finite watchdogs | Stronger specification-oriented programs |
| VCD measurement | Count actual active edges, waits and output widths | Timing/count discrepancies in reported results |
| Generic netlist | Reuse behavioral contracts on mapped logic | Synthesis divergence, especially initialized ROM |

New benches drive/reset away from sampling edges and distinguish setup values from settled nonblocking updates. The VCD parser can query values before a timestamp for synchronous consumers and after it for settled state. Unknown arithmetic stimuli are fatal rather than tolerated as coincident model/DUT unknowns.

Watchdogs bound failures; timeout is not a pass. Missing verdicts, failed compilation or missing golden files produce failure or explicit blockage. The non-halting UART loop ends only after correct frame counts, mailbox behavior and state checks.

Coverage limits include unbounded I/O waits, arbitrary traffic/reset sequences, exhaustive ALU operand pairs, physical CDC behavior and vendor timing. Independent-looking checks can still share a correlated misunderstanding, so source review and preserved failure reproduction complement positive tests.

<!-- pagebreak -->

## 21. Unit verification results

The current console records 22 passing self-checking unit/integration benches. The label is a runner grouping; not all 22 are isolated units. Full filenames and verdicts are retained in `command-1.log` and `current.json`.

| Block/class | Current check | Scope of observed pass |
| --- | --- | --- |
| ALU | Three benches including random model | 12,200 directed/random vectors; zero mismatches |
| PC/decoder/ROM | Individual benches | Wrap, slices, sparse endpoints and image read |
| RF/flags/RAM | Individual benches | Reset, hold, dual reads, all bytes and writes |
| Controller | Opcode/branch combinations | All eight conditions × sixteen flag words |
| CPU protocol | Volatile read and stalled accesses | A6 retained after responder returns DE |
| Standard bus | 1,085 accesses | All addresses/directions, glyphs, masks and waits |
| UART | All 256 byte values | Independent TX decode and real RX loopback |
| PWM | Controller/demo/duty sweep | Register limits, periods, widths, dead-time and reconfiguration |
| Events | Counter/status bench | Threshold, downcount, mask, priority and W1C |

The ALU's 200 directed checks are `5 × 5 × 8`: operands 00,01,7F,80,FF crossed for eight operations. The additional 12,000 random checks must sum to exactly 12,000 valid opcode hits. Current raw counts are ADD=1535, SUB=1457, AND=1477, OR=1548, XOR=1535, SHL=1513, SHR=1462 and CMP=1473. Boundary operand bins are also positive. These counts support bounded coverage, not all 65,536 input pairs per operation.

The echo wait bins 0–7 contain 62,65,65,64,64,64,64,64 observations, summing to 512. Busy TX overwrite, unread RX retention, empty reads and accepting read-clear are explicitly exercised. All sixteen display glyphs and digit masks are checked.

Original negative-control results show that these checks can reject relevant old defects. A modern PASS alone would not demonstrate sensitivity to a live-input or idle-ready bug; the retained before/after evidence strengthens that argument.

<!-- pagebreak -->

## 22. Integration verification results

Integration tests execute actual instruction ROM and connected peripherals. They verify effects beyond register retirement, including RAM contents, accepted OUT behavior, serial wires and autonomous PWM. Figure 8 preserves the serial log; Figure 18 shows generic-netlist output behavior later in the report.

| Run | Observed integration result | Recorded execution |
| --- | --- | --- |
| Walkthrough | RAM[2A]=05, delayed echo returns 05, LEDs=05, halt | 14 retired, 45 clocks, 3 stalls |
| Multiply | 13×7=91, LEDs=5B | 51 retired, 153 clocks |
| Popcount | B7 produces 6, LEDs=06 | 44 retired, 132 clocks |
| Sort | RAM bytes1,2,3,4,5,7,8,9 | 478 retired, 1,434 clocks |
| Extended smoke | Eleven PWM readbacks, event poll/clear, LED=A5, disabled final PWM | 75 retired, 225 clocks |
| Standard/optional | Standard count=26, optional status 14→00, LED=A5, eight PWM rises | Independent coexistence scoreboard |
| Serial system | RX=48/69/21; exactly three decoded TX frames `Hi!` | 60 polls, 3 RX reads, 246 retirements |

The serial program intentionally continues polling rather than halting. Its bench requires all success conditions and uses a watchdog only to reject failure. It checks RAM/flag preservation and mailbox semantics alongside wire decode. The frozen baseline top's idle RX is not presented as received-byte coverage.

The original walkthrough capture used 47 clocks and five stalls. After port-local pre-ack echo correction, the current retained run uses 45 and three. Both are genuine, but only the latter describes current bus timing. The documentation preserves the distinction instead of selecting whichever CPI appears preferable.

No integration test proves every combination of concurrent accesses, resets and serial timing. The present evidence demonstrates the recorded software/configuration scenarios and selected boundary behavior. Physical board timing and peripheral analog behavior are outside these scoreboards.

<!-- pagebreak -->

## 23. Conformance testing

Two campaigns must remain distinct. Repository T01–T40 compare the original stored golden retirement traces and remain unchanged. Public C01–C40 strengthen specification-oriented stimulus, generate expected traces with the unmodified course tools and add complete RAM/output checks. The forty C executions overlap baseline/program coverage and are not added to the 62 unique baseline cases.

| Public check category | Strengthened behavior |
| --- | --- |
| Register/memory | All 64 MOV pairs, all 256 unwritten RAM bytes and walking patterns |
| Control flow | Eight branch conditions both ways; jumps forward/back and boundary addresses |
| Signed behavior | Twenty-five ordered boundary pairs, including overflow |
| I/O | Accepted delay, I/O flag preservation and complete echo iteration block |
| Program outputs | Multiply/popcount/sort and full-block min/max |
| UART | Accepted external status/input adapter plus independent actual wire scoreboard |

C01–C39 use the real baseline top and unmodified instruction-level tools. UART C40 needs externally observed accepted input/status because the ISA model has no wall-clock serial engine. That adapter is explicit; it does not replace the reference model with a hidden cycle model. Real RX/TX correctness is separately checked through digital serial stimulus and decoding.

Every case's source/image, expected/actual trace, verdict, first difference and side effects is archived in `contracts.zip` and listed in [CONFORMANCE_REPORT](../docs/CONFORMANCE_REPORT.md). Expected results are generated before DUT execution. Golden files are not rewritten to make a failing DUT pass.

All forty public executions pass within their bounds. C26's taken-self-loop interpretation remains partial, and private images/stimulus are unavailable. A public execution result therefore cannot establish a private-grader score or eliminate instructor interpretation of RAM reset and serial-top interfaces.

Two sample assembly pipelines duplicate T36/T37 by normalized image and trace. They demonstrate the assembler/simulator pipeline but are reported separately. Honest accounting treats a repeated command as another execution, not automatically another independent test.

<!-- pagebreak -->

## 24. Real waveform evidence

### 24.1. Immediate and arithmetic execution

Figures 9–10 are cropped reproductions of actual GTKWave windows opened from `tb_dsd8_top_ldi_add.vcd.gz`. Full unaltered captures and VCD-derived SVGs are linked in the figure manifest [R5]. Cropping removes unused workspace only. State values are FETCH0, EXECUTE1, IO_WAIT2, WRITEBACK3, HALTED4.

![Real GTKWave LDI capture](../docs/assets/engineering/ldi-detail.png)

**Figure 9 — LDI R1,5.** ROM/IR `1205` selects immediate `05` and R1. RF write enable and retirement identify the committing edge at 55 ns; flags do not change. [VCD-derived readable plot](../docs/assets/engineering/ldi.svg).

![Real GTKWave ADD capture](../docs/assets/engineering/add-detail.png)

**Figure 10 — ADD R3,R1,R2.** The real operands `05`/`03` produce `08`; writeback commits R3 at 115 ns with ZNCV=`0000`. This is a three-edge instruction, not single-cycle execution. [Readable plot](../docs/assets/engineering/add.svg).

Inspect enables at the rising edge rather than assuming every visible ALU value is an architectural update. Combinational logic can evaluate during other states while writes remain disabled. The trace fields describe the instruction completing at that edge, whereas the live PC/IR may advance afterward. The retained every-edge records disambiguate setup and settled values.

<!-- pagebreak -->

### 24.2. Branch and RAM behavior

The branch example loads R1=3, R2=0 and R3=1, then accumulates, decrements, compares against reset-zero R0 and repeats. Sixteen instructions retire in 48 active clocks. Figure 11 shows later iterations and termination; the complete source and current VCD remain available.

![Real GTKWave CMP and branch capture](../docs/assets/engineering/branch-detail.png)

**Figure 11 — CMP/BNE loop.** CMP changes flags without RF writes. BNE targets `003` twice, then falls through `007` after Z becomes 1. Final R1=00 and R2=03. [Readable plot](../docs/assets/engineering/branch.svg).

![Real GTKWave RAM write/read capture](../docs/assets/engineering/ram-detail.png)

**Figure 12 — RAM store/readback.** ST writes `05` to RAM[2A] at 205 ns; LD returns `05` through writeback mux 1. The real memory write address/data and RF result are visible. [Readable plot](../docs/assets/engineering/ram.svg).

For ST, the address comes from rs1 but data comes from rd through the operand2 mux. A monitor that assumes the ordinary ALU rs2 field would misinterpret the store. RAM output changes after the accepting write edge; the subsequent LD commits later. This demonstrates why the test checks actual storage and retirement rather than merely displaying a mnemonic.

<!-- pagebreak -->

### 24.3. Delayed input and actual serial echo

The active request is `io_rd` or `io_wr`. Figure 13 shows pre-ack delay and the CPU's retained input sample. The current run is used because the older transfer PNG depicts different echo timing.

![Real GTKWave SLOW_ECHO capture](../docs/assets/engineering/handshake-detail.png)

**Figure 13 — SLOW_ECHO acceptance versus retirement.** During waits, PC/IR and the request remain held. On `io_rd && io_ready`, the byte enters `io_sample`; later RF writeback uses that sample. Current whole-program counts are 45 clocks / 14 retirements / 3 stalls. [Readable plot](../docs/assets/engineering/handshake.svg).

![Real GTKWave UART capture](../docs/assets/engineering/uart-detail.png)

**Figure 14 — UART RX valid, read-clear and TX busy.** Real serial H is received, polled and consumed from port `21`; accepted OUT `20` starts a genuine TX frame and busy asserts. The complete run independently decodes `Hi!`. [Readable plot](../docs/assets/engineering/uart.svg).

The mailbox can clear immediately after acceptance, so using live RX data at later writeback would be incorrect. This connects the UART protocol to B05's volatile-input regression. Neither screenshot alone establishes all 256 byte cases; that result comes from the separate automatic unit bench and its log.

<!-- pagebreak -->

### 24.4. Autonomous PWM and standard timer

Figure 15 observes actual registered high/low outputs and internal blanking count. Figure 16 isolates a real standard timer control sequence, located programmatically from the accepted port `31` write rather than from a guessed time window.

![Real GTKWave PWM capture](../docs/assets/engineering/pwm-detail.png)

**Figure 15 — PWM duty and dead-time.** B uses P=12, D=5, T=2; steady-state counts are 3 high, 5 low, 4 both-off. The blank intervals distinguish programmable dead-time from simple complementary inversion. [Readable plot](../docs/assets/engineering/pwm.svg).

![Real GTKWave timer capture](../docs/assets/engineering/timer-detail.png)

**Figure 16 — Standard timer clear/enable/count/disable.** Accepted control `03` clears and enables, subsequent edges increment, and control `00` disables while retaining the count. The complete bench additionally checks disabled clear and 256-clock wrap. [Readable plot](../docs/assets/engineering/timer.svg).

All eight screenshot records include compressed-source hash, decompressed VCD hash, signal paths, crop box and image hashes. The SVG plots are separately rendered directly from VCD changes; they are labeled as plots rather than GTKWave screenshots. Architecture and register-map figures use different provenance because they explain source structure rather than recording measured signals.

<!-- pagebreak -->

## 25. Synthesis and post-synthesis testing

The recorded Yosys 0.71 flow is `read_verilog` → hierarchy check → process/optimization → structural check → `synth -noabc` → check/stat/JSON/Verilog. Seven targets produce generic primitive netlists with zero inferred latch cells. Figure 17 is an actual generated hierarchy, not a hand-drawn resource claim.

![Actual extended-system synthesis hierarchy](../docs/assets/synthesis/dsd8_interrupt_top.svg)

**Figure 17 — Real synthesized hierarchy.** Edges show module containment from mapped netlist instances, including both PWM channels. Full connectivity and primitive counts remain in compressed JSON/Verilog and statistics. This is not FPGA routing.

![Actual generic-netlist output waveform](../docs/assets/synthesis/system-gate.svg)

**Figure 18 — Post-synthesis functional outputs.** The retained generic-netlist VCD completes 225 active clocks, drives LED=A5 and exercises non-overlapping PWM before final disable/halt. No SDF or routed timing is modeled.

Forty CPU netlist traces and six benches pass, including volatile IN, PWM demo/sweep, events, extended smoke and public-pin serial Hi!. Functional simulation caught the intermediate all-zero-ROM defect that structural checks had missed. Original `$fopen` and zero-init diagnostics remain preserved [R6].

Counts are image/flow dependent and not FPGA LUT/BRAM utilization. Inferred-latch absence establishes one structural property; it does not prove functional completeness or timing closure.

<!-- pagebreak -->

## 26. Performance analysis

CPI is active execution edges divided by retired instructions. Reset/drain edges are excluded; stalls and retiring HLT are included. Polling instructions are useful execution work in this definition, not bus-stall clocks. Testbench nanoseconds are simulation timing, not an achieved board frequency.

| Program | Retired | Active clocks | Stalls | CPI |
| --- | ---: | ---: | ---: | ---: |
| Multiply | 51 | 153 | 0 | 3.000 |
| Popcount | 44 | 132 | 0 | 3.000 |
| Bubble sort | 478 | 1434 | 0 | 3.000 |
| Walkthrough | 14 | 45 | 3 | 3.214286 |
| Local T34 | 4 | 15 | 3 | 3.750 |
| PWM/event smoke | 75 | 225 | 0 | 3.000 |

The walkthrough satisfies `3×14+3=45`; T34 satisfies `3×4+3=15`. These checks connect measured stalls to the serialized machine rather than presenting CPI as an unexplained headline. The minimum observed 3.0 reflects the controller, not a frequency target. UART polling overhead is separate from its serial bit rate.

| Synthesis top | Generic cells | FF bits | Latches |
| --- | ---: | ---: | ---: |
| CPU / PWM / event | 5713 / 1426 / 980 | 2169 / 140 / 80 | 0 / 0 / 0 |
| Extended system | 9101 | 2499 | 0 |
| Serial-enabled I/O / UART | 687 / 266 | 110 / 45 | 0 / 0 |
| Serial system | 6493 | 2279 | 0 |

Standard-I/O completion increased extended resources from 8561/2420 to 9101/2499: 540 cells and 79 FF bits in this exact generic flow. RAM alone contributes 2048 storage bits. No relative FPGA area percentage is inferred.

Sort includes 24 preload and 454 algorithm instructions. Lack of ADDI requires a constant register; software multiply uses repeated addition. Live PWM updates, polling and single-byte RX are further limits. Pipelining, buffering or IRQ would require explicit new design and verification; they are proposals only.

<!-- pagebreak -->

## 27. Demonstration programs

The two required T6 demonstrations are multiply and population count, executed through real ROM/CPU/I/O. Other programs explain control, storage and add-ons. The [demonstration guide](../docs/DEMONSTRATIONS.md) links exact source, image, VCD and logs.

| Demonstration | Input and computation | Actual observable result |
| --- | --- | --- |
| Multiply | 13×7 by repeated addition | R3=5B; LED=5B; 153 clocks |
| Population count | B7 bit count using logical operations/shifts | R2=06; LED=06; 132 clocks |
| Compare loop | Three countdown/accumulation iterations | R1=00,R2=03; 48 clocks |
| Walkthrough | LDI/ALU/ST/LD/CMP/branch/echo | RAM[2A]=05; LED=05; 45 clocks |
| Bubble sort | Eight-byte RAM sorting program | 1,2,3,4,5,7,8,9; 1434 clocks |
| PWM/events | Program/readback/poll/clear/disable | RAM F0–FA verified; LED=A5; 225 clocks |
| UART echo | Receive 48,69,21 while polling | Independent decoder prints Hi!; deliberately non-halting |

A strong live explanation follows one value end to end. First show the assembly and encoded word, then decode the fields, identify operand values, locate the accepting or committing edge, and finally inspect state/output evidence. Figures9–16 supply those links. Simply pointing at a green waveform is insufficient because some visible combinational values never commit.

The recorded seven-and-a-half-minute storyboard allocates architecture, instructions, peripherals, verification and limitations. It is preparation rather than a completed video. The editable 31-slide deck has notes for every slide and three technical backups. Its earlier figures/counts must be contextualized with the current snapshot, especially echo timing and standard-I/O completion.

For reproduction, run `python scripts/run_wave.py tb_dsd8_top --asm multiply --no-view` and the corresponding popcount command. Use `tb_uart_echo` for real serial wires and `tb_dsd8_interrupt_top` for events/PWM. A recording or individual viva remains a human action and cannot be inferred from these passing simulations.

<!-- pagebreak -->

## 28. Discussion and lessons learned

### Engineering conclusions supported by the record

First, timing contracts must identify an edge. B05 arose because input data was treated as valid at writeback, even though the peripheral owed it only at acceptance. The accepted-sample register fixes the mechanism and supports read-to-clear UART behavior. This is a general lesson for bus interfaces, not merely an echo-specific patch.

Second, verification requires checking the stimulus itself. A random loop count is not a coverage count. B07's valid opcode total was only 6,718 for 12,000 iterations; bounded indexing, unknown rejection and exact bin sums made the claimed campaign accountable. Marginal boundary bins still do not prove every operand pair, so the directed cross-product remains valuable.

Third, abstraction layers need complementary evidence. Trace equality checks architectural state but can omit peripheral side effects. Top-level RAM/output scoreboards fill that gap. Structural synthesis checks catch latches/unresolved cells but missed an all-zero ROM. Netlist execution then exposed the functional failure. Each layer answers a different question.

Fourth, documentation is part of engineering integrity. Counting duplicate pipelines, treating an API error as success, describing a stored vector as automatic interrupt entry or quoting an older echo CPI as current can mislead reviewers even when the underlying source is available. Explicit provenance and honest status make the project more useful than inflated totals.

Fifth, the PWM result demonstrates the difference between a setting and an output. Requested duty is reduced by dead-time for intermediate pulses. Measuring actual pin widths with configuration and phase visible prevents a mathematically attractive but incorrect claim about active duty.

### Personal learning statements

The points above are evidence-supported project lessons, not invented first-person accounts. Each member's actual learning, participation and reflection remain **to be confirmed by team** in the team record. A useful reflection explains one observed edge or failure, the original expectation, what changed and the next test the member would propose.

<!-- pagebreak -->

## 29. Limitations

| Limitation | Consequence / honest status |
| --- | --- |
| No physical FPGA/PCB evidence | No board operation, pin measurements or hardware demonstration claimed |
| Generic synthesis only | Counts are not LUT/BRAM utilization, Fmax, timing closure or power |
| Bounded digital verification | No exhaustive proof of all operands, sequences or unbounded stalls |
| Separate wrappers | Original top has no serial pins; serial and optional shells are distinct |
| Frozen ISA/multi-cycle core | Three-edge ready instructions, no hardware multiply/call/IRQ |
| PWM live byte registers | Non-atomic multi-byte updates and possible transients if configured enabled |
| UART single mailbox | Unread retention on overrun; no FIFO or measured baud-drift tolerance |
| Polling events | Software response latency; vector nibble is storage only |
| Interface ambiguities | RAM reset, serial shell and taken-self-loop interpretation need instructor confirmation |
| Missing private inputs | Private-grader result cannot be established |

Human completion is also explicit. Signed member contributions/reflections, IDs and course-section details remain to be confirmed by team. Reciprocal findings/responses/approval are not established by importing a public partner bench. Individual oral defences have preparation material but no attendance evidence. The video has a storyboard but no recorded/uploaded link.

The professor audio and original LMS announcement were absent from inspected artifacts. No transcript or later physical-board requirement can be authenticated from them. The original PDFs do not supply evidence of a completed physical build.

Live GitHub Pages hosting is unconfirmed; the site is designed to work from a clone offline. Git history contains merge `e8270c1` for PR #4, while older publication documents preserve their dated open-PR statement. Historical documentation is read with that time context.

Future shadow PWM registers, software optimization, verified pipelining, UART buffering or a CPU interrupt architecture are reasonable proposals. None is counted as an implemented feature or used to conceal present limits.

<!-- pagebreak -->

## 30. Conclusion

TrySync/TriSync DSD-8 demonstrates a complete small processor engineering workflow: fixed architectural requirements, synthesizable modules, integrated software/peripherals, self-checking verification, actual waveform inspection and generic post-synthesis execution. The design remains faithful to the frozen instruction set while optional functions use ordinary port I/O.

The retained evidence supports 62 unique local baseline passes, 40 additional overlapping public bounded executions, seven latch-free generic synthesis targets and 46 post-synthesis checks. Real serial receive/transmit is demonstrated through an added serial shell, and CPU-programmed PWM/events operate in the extended wrapper. These are bounded functional results, not private grading or physical-board claims.

The project's strongest engineering contribution is the relationship between failures and improved methods. Volatile-input stimulus corrected the CPU acceptance contract. Coverage accounting corrected a misleading random campaign. Netlist execution corrected a ROM initialization defect that clean structural reports had not exposed. Documentation now preserves the failure mechanisms and the evidence that closes each issue.

The report also makes the limits assessable. It separates source-derived diagrams from measurement evidence, older timing from current timing, repeated executions from independent coverage, preparation from completed human delivery, and generic resources from FPGA implementation. This enables a reviewer to inspect a claim without relying on a promotional summary.

The remaining submission work requires genuine human confirmation: task ownership and reflections, instructor interpretation of interface ambiguities, reciprocal review, private grading, individual defence and a recorded video. If physical testing is subsequently required, a board, constraints, implementation reports and actual measurements must be supplied. The repository's current artifacts provide a reproducible digital foundation for that work without pretending it has already occurred.

<!-- pagebreak -->

## 31. References

| ID | Source and relevance |
| --- | --- |
| R1 | [DSD-8 Processor Design and Verification Specification v1.0](../DSD8-Processor-Project-Specification.pdf), sections2–9, AppendicesA–C: architecture, interfaces, verification and deliverables |
| R2 | [Project kickoff](../DSD-8%20Processor%20Project%20Kickoff.pdf), especially workflow/milestone/delivery slides cited in focused reports |
| R3 | [CPU RTL](../rtl/dsd8_cpu.v) and [testbench catalog](../tb/README.md): as-built module behavior and automatic checks; `instr_decoder.v`, `control_unit.v`, `io_bus.v`, `uart.v`, PWM/events |
| R4 | [Current specification snapshot](../docs/evidence/spec/current.json), [console](../docs/evidence/spec/command-1.log), [public contracts](../docs/CONFORMANCE_REPORT.md), [archive](../docs/evidence/spec/contracts.zip): recorded results, hashes and expected/actual traces |
| R5 | [Figure provenance](../docs/assets/engineering/manifest.json), [asset inventory](../docs/ASSET_INVENTORY.md), current `.vcd.gz` sources: actual screenshot and waveform inputs |
| R6 | [Synthesis report](../docs/SYNTHESIS.md) and [manifest](../docs/evidence/synthesis/summary.json): exact flow, mapped counts, logs and netlist simulation |
| R7 | [Bug history](../docs/BUG_HISTORY.md), [identified log](BUG_LOG.md), retained negative controls and ROM failures: defect/closure history |
| R8 | [Standard I/O](../docs/STANDARD_IO.md) and [add-on reference](interrupt_addon.md): port contracts, timing and qualifications |
| R9 | [Team record](../docs/TEAM.md), [video status](../docs/VIDEO.md), [handoff](../docs/FINAL_HANDOFF.md): human completion status |
| R10 | [Editable viva PowerPoint](../docs/assets/presentation/TriSync_DSD8_Final_Viva.pptx), [speaking notes](../docs/FINAL_PRESENTATION_NOTES.md), [viva answers](../docs/viva/SYSTEM_ANSWERS.md): presentation artifacts |
| R11 | Icarus documentation: https://steveicarus.github.io/iverilog/ ; Yosys documentation: https://yosys.readthedocs.io/ ; GTKWave: https://gtkwave.sourceforge.net/ |

Repository artifacts are primary sources for implementation claims. Tool documentation explains tool behavior, not external certification. Exact revisions and SHA-256 records are preferred over assuming a filename always contains the same experiment.

<!-- pagebreak -->

## 32. Appendices

### Appendix A — Figure and source register

| Figure | Subject | Primary source |
| --- | --- | --- |
| 1 | Actual delivery timeline | TEAM.md and dated Git revisions |
| 2 | Standard I/O map | rtl/io_bus.v / STANDARD_IO.md |
| 3 | Complete system | Baseline, extended and serial wrapper RTL |
| 4–5 | CPU datapath and FSM | dsd8_cpu.v / control_unit.v; retained diagrams |
| 6–7 | PWM and UART maps | pwm_controller.v / uart.v / io_bus.v |
| 8 | Verbatim serial integration log | evidence/spec/tb_uart_echo.log |
| 9–10 | LDI / ADD GTKWave | tb_dsd8_top_ldi_add.vcd.gz |
| 11 | CMP/BNE GTKWave | tb_dsd8_top_compare_loop.vcd.gz |
| 12–13 | RAM / delayed I/O GTKWave | tb_dsd8_top_walkthrough.vcd.gz |
| 14 | UART GTKWave | tb_uart_echo.vcd.gz |
| 15 | PWM GTKWave | tb_pwm_demo.vcd.gz |
| 16 | Standard timer GTKWave | tb_standard_io.vcd.gz |
| 17–18 | Generic hierarchy / output plot | synthesis JSON/netlists / system-gate.vcd.gz |

The [complete inventory](../docs/ASSET_INVENTORY.md) lists every usable project report, image, log, script, trace, VCD and presentation, including local artifacts that are not assumed published. The [JSON inventory](../docs/evidence/documentation/asset-inventory.json) records sizes/hashes and inspected metadata. Third-party tool distribution and Git internals are excluded from project evidence.

New screenshot provenance is in [manifest.json](../docs/assets/engineering/manifest.json). Full window captures end in `-gtkw.png`; print-only crops end in `-detail.png`. The source-derived system/register/timeline diagrams are separately classified. No screenshot is a hand-drawn substitute for GTKWave.

The actual final deck contains 31 slides and 31 notes records. Text extraction is retained under documentation evidence for inspection; older reference decks are inventoried separately. Their historical counts do not replace the current performance dataset.

<!-- pagebreak -->

### Appendix B — Reproduction and review checklist

Run commands from the repository root. The first group executes functional checks; the second validates published evidence without needing a new synthesis installation.

```powershell
python scripts/run_all.py
python scripts/run_all.py --lint-only
python scripts/run_conformance.py
python scripts/run_spec_contracts.py --ci
python scripts/run_partner.py tests/partner/haq_flags.v --top tb_flags_reg
```

```powershell
python scripts/build_spec_evidence.py --check
python scripts/run_synthesis.py --check
python scripts/validate_report.py
```

Generate local live waveforms with `run_wave.py`; open retained VCDs or use the following documentation workflow to reproduce authenticated figures:

```powershell
python scripts/build_documentation_assets.py --capture
python scripts/build_engineering_report.py
python scripts/build_documentation_assets.py --inventory
python scripts/validate_documentation.py
```

The optional report dependencies and environment setup are in [DOCUMENTATION_BUILD](../docs/DOCUMENTATION_BUILD.md). Existing measured artifacts are preserved; regenerating a measurement campaign is an intentional separate action. `build_spec_evidence.py` without `--check` reruns and replaces its snapshot, so it is not required just to read or render this report.

### Appendix C — Missing human information

| Confirmation required | Current truthful placeholder |
| --- | --- |
| IDs, instructor, section/session | To be confirmed by team |
| Personal delegation and reflection | Each member must sign their actual account |
| Reciprocal partner review | Findings/responses/approval pending |
| Oral defence | Preparation available; attendance/completion unconfirmed |
| Video | Storyboard available; recording/upload/viewing URL pending |
| Private grading | No authenticated result available |
| Board requirement / measurements | Missing later announcement/audio; no physical evidence |

These fields can be completed when genuine evidence is supplied. They must not be filled by extrapolating from successful simulation or from presentation speaking assignments.
