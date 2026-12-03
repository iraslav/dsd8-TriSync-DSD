> **Historical faculty README, preserved from instructor commit `76df730` by the final submission merge.** The text below is retained as published, including its then-current fork links and pending-status claims. Use the [current README](../../README.md), [synthesis record](../SYNTHESIS.md), [cross-team result](../CROSS_TEAM.md) and [publication record](../PUBLICATION.md) for the final source paths and status. Generic synthesis and the external HAQ bench were completed after this snapshot.

# TrySync DSD-8 Processor

> **Faculty review of TrySync's latest submission:** This is the updated engineering report README. The [latest complete team repository](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD) contains the RTL source, real simulator waveforms, integrated PWM, measured performance, tests, and slide deck. The original `iraslav` classroom repository is an earlier snapshot; linked files below explicitly point to the updated team repository so no unavailable files are implied to exist in the classroom snapshot.

### An 8-bit Harvard CPU with software-polled Timer/Counter and dual-channel complementary PWM

**Digital System Design · Sukkur IBA University · Group: Muhammad Zuhaib · Farooq Ahmed · Abdul Wasia**

> **Our engineering question:** Can an 8-bit CPU execute the fixed DSD-8 instruction set, expose every architectural change in a trace, and control independent timer and PWM peripherals through ordinary I/O instructions? This repository contains the Verilog design, actual assembly/HEX examples, measured RTL timing, regression evidence, and a technical report. It is a **simulation-based implementation**, not a claimed FPGA or PCB build.

[**Visual engineering report**](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/index.html) · [**CPU execution notebook**](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/execution.html) · [**14-module RTL atlas**](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/modules.html) · [**Results dashboard**](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/results.html) · [**Final presentation and notes**](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/FINAL_PRESENTATION_NOTES.md) · [**Instructor's specification**](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/DSD8-Processor-Project-Specification.pdf)

**Recorded verification snapshot:** **58 / 58 unique PASS** = **18** self-checking module/integration benches + **40** locally archived reference traces; **0 FAIL, 0 BLOCKED**. Two additional sample pipelines pass but reproduce T36/T37 and are not counted again. RTL syntax/elaboration PASS. These numbers come from [the archived run log](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/evidence/regression.log) and [machine-readable results](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/evidence/results.json), **not** an independent run by a reader or the instructor's private test suite.

![Source-derived DSD-8 CPU datapath: program counter, instruction memory, decoder, registers, ALU, RAM and writeback](https://raw.githubusercontent.com/Abdul-Wasia/dsd8-TriSync-DSD/main/docs/assets/datapath.svg)

*Figure 1 — Architecture derived from the implemented RTL, not a generic microprocessor picture. The CPU stores its data RAM internally; the 16-bit instruction ROM and I/O peripherals are connected at the system-top boundary.* [Inspect the relevant source](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/rtl/dsd8_cpu.v).

## Presentation / report outline

1. [Introduction and project objectives](#1-introduction-and-project-objectives)
2. [Team and task delegation](#2-team-and-task-delegation)
3. [Implementation Gantt and Git milestones](#3-implementation-gantt-and-git-milestones)
4. [Tools used and why](#4-tools-used-and-why)
5. [System requirements and hardware architecture](#5-system-requirements-and-hardware-architecture)
6. [Introduction to the additional part: PWM and Timer](#6-additional-part-pwm-and-timer)
7. [Development process and gradual integration](#7-development-process-and-gradual-integration)
8. [Module-by-module implementation](#8-module-by-module-implementation)
9. [Execution of actual instructions and timing diagrams](#9-actual-instruction-execution-and-waveforms)
10. [Verification and testbench strategy](#10-testbench-strategy-and-verification)
11. [Performance, CPI, bottlenecks and improvement ideas](#11-measured-performance-cpi-and-bottlenecks)
12. [Reported bugs and how they were resolved](#12-engineering-bugs-and-resolutions)
13. [Cross-group testbench comparison](#13-cross-group-testbench-comparison)
14. [Engineering lessons and known limitations](#14-lessons-learned-and-known-limitations)
15. [5–10 minute video and submission handoff](#15-video-demonstration-and-handoff)
16. [Reproduction commands and references](#16-reproduce-the-project-and-references)

## 1. Introduction and project objectives

The DSD-8 is a small **8-bit Harvard-architecture processor**, written in Verilog. A 9-bit program counter addresses a **512 × 16-bit instruction memory**; a separate **256 × 8-bit data RAM** holds data. The processor has **eight writable 8-bit general registers (R0–R7)** and **Z, N, C, V** condition flags. Its fixed 16-opcode instruction set covers loading, storing, arithmetic, logical operations, branches, I/O and halt.

**Learning goals:** explain the path from assembly to encoded instruction, verify the CPU at clock edges rather than just looking for a final LED result, build and integrate a new peripheral without altering the ISA, and create reproducible evidence for another engineer.

| Processor characteristic | Implemented specification |
|---|---|
| Architecture | Harvard; distinct program and data memories |
| Width | 8-bit data, 16-bit instructions, 9-bit PC |
| Memory | 512 × 16 instructions; 256 × 8 data |
| Register/flag state | R0–R7, Z/N/C/V |
| Controller | FETCH → EXECUTE → WRITEBACK; IO_WAIT on stalled I/O; HALTED after HLT |
| Baseline I/O | Switches, buttons, LEDs, seven-segment output, delayed SLOW_ECHO |
| Extended I/O | Timer/event at `0x50–0x5F`; PWM at `0x60–0x6A` |
| Verification | In-order retirement traces, unit and integration benches, reproducible VCD measurements |

**Not part of this design:** a neural-network accelerator, CPU interrupt vectoring, UART, port `0x30–0x31` timer, scanned display, or completed FPGA/PCB implementation. The system's Python tools assemble and verify programs **on the host computer**; they do not make large machine-learning models run on the 256-byte CPU RAM.

## 2. Team and task delegation

The group members are **Muhammad Zuhaib, Farooq Ahmed and Abdul Wasia**. The older RTL's “Member A/B/C” comments are template roles, not proof of which named student implemented a module. To avoid inventing authorship, the table below distinguishes recorded Git evidence from contributions requiring signed confirmation.

| Member | Repository evidence | Actual design / testing responsibility |
|---|---|---|
| **Muhammad Zuhaib** | Named group member | **Pending member-confirmed file, testbench, review and commit links** |
| **Farooq Ahmed** | Named group member | **Pending member-confirmed file, testbench, review and commit links** |
| **Abdul Wasia** | Named Git author on the case-accounting, PWM and faculty-documentation commits | Confirm personally written RTL, integration, tests and reviewed changes; co-author credits alone do not establish sole ownership |

The full, editable [team contribution record](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/TEAM.md) includes evidence links, dated milestones and prompts for *each student's own* technical reflection. **Before assessment, each member should fill and sign their row.** Presentation speaking order is not the same as historical module ownership.

## 3. Implementation Gantt and Git milestones

This is the **evidence-backed milestone timeline**, based on recorded commits. It is **not a fabricated historical schedule**. The course's full planned-versus-actual Gantt cannot be truthfully completed without the team's dated task plan.

| Git delivery | What it made available | Reference |
|---|---|---|
| 20 Oct 2026 | Starter interfaces and supplied toolchain | [Initial upload](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/commit/86b8c02ca8d1fc4ea6bd8494c4cab178c8af51a3) |
| 27 Oct 2026 | CPU source, local conformance and timer/event add-on | [Processor and timer](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/commit/a68441420530bb8a4af2146a9596272cb19d9da8) |
| 3 Nov 2026 | Improved simulator runner and initial bug corrections | [Runner fix](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/commit/66f87898d570a6dea0448be3eaa4d40f26f4f8c1) |
| 19 Nov 2026 | Correct accounting of conformance cases | [Case accounting](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/commit/c14e0898fe05516167fe13d4b6c72b03f5d46cf1) |
| 1 Dec 2026 | New PWM RTL, register integration, tests, deliverables | [PWM implementation](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/commit/073d18be7725d6a26b428fc2b02b7aad4416e020) |
| 1 Dec 2026 | Deeper boundary verification and waveform/report evidence | [CPU protocol correction](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/commit/63281132) · [Verification harness](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/commit/2b1ce1fb) |
| 1 Dec 2026 | Public engineering report, analysis and presentation | [Report implementation](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/commit/83ef846c) |

[The report's timeline and proposed completion Gantt](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/index.html#team) separates documented deliveries from remaining work. The incomplete items are in the [submission checklist](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/FINAL_SUBMISSION_CHECKLIST.md).

## 4. Tools used and why

| Tool | Actual project use | Engineering reason |
|---|---|---|
| **Verilog / Icarus Verilog (iverilog + vvp)** | Elaborate RTL, run benches, emit VCD and traces | Transparent, scriptable and repeatable simulations |
| **GTKWave** | Inspect clock-level signals and screenshots from VCD data | Makes FSM transitions, bus writes, PWM periods and dead-time visible |
| **Python** | DSD-8 assembler, reference simulator, regression, VCD parsing, evidence generation | Automation, machine-checkable results and reproducibility |
| **GNU Make** | Short aliases for regression, conformance, waveform and syntax commands | A predictable single-command workflow |
| **VS Code / PowerShell** | Project editor settings and documented Windows execution workflow | Code navigation and approachable terminal-based development |
| **HTML, CSS, SVG** | Responsive engineering report and waveform/architecture figures | A recruiter can inspect the work without launching a simulator |

The repository does **not** prove that every named member used a particular editor. ModelSim and EDA Playground are legitimate alternatives, **not demonstrated project tools**. Verified simulator versions and OS information are recorded in [testing documentation](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/TESTING_REPORT.md).

## 5. System requirements and hardware architecture

### Datapath and controller

The **PC** selects a program word from ROM. FETCH captures that word in the **instruction register (IR)**. The **decoder** splits it into opcode, source/destination addresses, immediate and I/O port fields. The **register file** supplies two operands; the **ALU** computes arithmetic/logical results and flags. The writeback mux chooses ALU, RAM, immediate or accepted I/O data. The controller updates the PC and commits one retirement record.

![Actual DSD-8 controller finite-state-machine diagram](https://raw.githubusercontent.com/Abdul-Wasia/dsd8-TriSync-DSD/main/docs/assets/fsm.svg)

*Figure 2 — Controller FSM derived from* [`rtl/control_unit.v`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/rtl/control_unit.v)*. A ready instruction normally needs three state cycles (FETCH, EXECUTE, WRITEBACK); delayed I/O can add IO_WAIT cycles. A clock cycle is not automatically a completed instruction.*

### Extended hardware / add-on schematic

![Source-derived extended I/O schematic showing CPU, standard I/O, software-polled timer and two-channel PWM](https://raw.githubusercontent.com/Abdul-Wasia/dsd8-TriSync-DSD/main/docs/assets/peripherals.svg)

*Figure 3 — Two system tops: `dsd8_top` contains the baseline CPU/ROM/I/O; `dsd8_interrupt_top` adds separately decoded Timer and PWM peripherals. The CPU uses its existing* `IN`*/`OUT` *instructions; no PWM-specific opcode is added.* [Extended top RTL](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/rtl/dsd8_interrupt_top.v).

### Hardware requirements and interface notes

- The **PC is 9-bit** (512 addressable instruction words), the register/ALU datapath is 8-bit, and the internal data RAM is 256 bytes.
- **I/O is port-mapped**, selected by an 8-bit `io_port`, with `io_rd`, `io_wr`, `io_ready`, `io_wdata` and `io_rdata`. Stalled requests must remain stable.
- **Reset is active-low and synchronous** in the implemented modules. Repeated instruction fetch and data commit are clocked.
- The public `retire_*` interface records instruction order, PC, HEX word, register/memory writes and final flags for comparison with a reference.
- A logical hardware schematic is provided. **No target FPGA part, pin constraints, physical PCB layout or placed-and-routed implementation has been verified.**

[Explore all module ports and behavior in the RTL atlas](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/modules.html) · [Specification-to-test audit](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/IMPLEMENTATION_AUDIT.md).

## 6. Additional part: PWM and Timer

### Why PWM?

**Pulse-width modulation (PWM)** controls the fraction of each repeated period for which an output is high. It is useful for digital duty-cycle control. Here the DSD-8 CPU **programs registers once**, and the independent PWM hardware keeps counting and generating waveforms on each clock. These are **logic-level outputs**, not measured analog voltage, power gate drives or motor-control hardware.

**Implemented module:** [`rtl/pwm_controller.v`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/rtl/pwm_controller.v) has independent A/B instances, each with 16-bit `period`, 16-bit `duty` and 8-bit `deadtime`. The wrapper exposes `pwm_a_high`, `pwm_a_low`, `pwm_b_high` and `pwm_b_low`.

| I/O address | Register function |
|---|---|
| `0x60` | Channel A enable bit 0; B enable bit 1 |
| `0x61–0x62` | A period, low byte and high byte |
| `0x63–0x64` | A programmed duty count, low and high byte |
| `0x65` | A dead-time in clocks |
| `0x66–0x67` | B period, low and high byte |
| `0x68–0x69` | B programmed duty count, low and high byte |
| `0x6A` | B dead-time in clocks |

For `P > 0`, a PWM channel's phase counter runs through `0..P−1`, giving `f_PWM = f_CLK / P`. With dead-time `T = 0` and `0 < D < P`, the high-output fraction is `D/P`. **Nonzero dead-time inserts both-off intervals:** in steady state when `T < min(D, P−D)`, high-output width = `D−T` clocks, low-output width = `P−D−T` clocks and blank time = `2T` clocks. When `D=0`, **both outputs** are low; this is not a forced-on low-side driver.

### PWM duty sweep — real RTL measurements

The self-checking [duty sweep testbench](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/tb/tb_pwm_duty_sweep.v) used **P=255, T=0** with five programmed duty counts. Each measurement covers an entire PWM period.

| Programmed D | High clocks | Low clocks | Both off | Actual high fraction |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 255 | 0.0% |
| 64 | 64 | 191 | 0 | 25.1% |
| 128 | 128 | 127 | 0 | 50.2% |
| 191 | 191 | 64 | 0 | 74.9% |
| 255 | 255 | 0 | 0 | 100.0% |

![VCD-derived waveform for the period-255 half-duty PWM case](https://raw.githubusercontent.com/Abdul-Wasia/dsd8-TriSync-DSD/main/docs/assets/waveforms/pwm-duty-128.svg)

*Figure 4 — Measured duty count 128 / period 255, rather than a hand-drawn idealized waveform.* [All five machine-measured cases](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/evidence/pwm-duty-sweep.json): [0](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/pwm-duty-0.svg) · [64](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/pwm-duty-64.svg) · [128](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/pwm-duty-128.svg) · [191](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/pwm-duty-191.svg) · [255](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/pwm-duty-255.svg).

### Complementary output + dead-time

![VCD-derived PWM A and B complementary outputs with dead-time](https://raw.githubusercontent.com/Abdul-Wasia/dsd8-TriSync-DSD/main/docs/assets/waveforms/pwm.svg)

*Figure 5 — Unit-demo capture: channel A P=8, D=3, T=0; channel B P=12, D=5, T=2. B's measured steady-state high-side, low-side, and both-off widths are **3, 5, and 4 clocks**, respectively. Neither high-side and low-side output of one channel is asserted together.* [Measured widths](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/evidence/pwm.json) · [Real GTKWave capture](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/pwm-gtkw.png) · [compressed original VCD](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/tb_pwm_demo.vcd.gz).

### How an assembly instruction programs PWM

The checked-in [`sim/interrupt_smoke.asm`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/sim/interrupt_smoke.asm) configures A as **P16/D6/T1** and B as **P24/D9/T2**, then enables both; `IN` reads settings back and `ST` saves them at RAM `F0–FA`.

```asm
LDI R0, 0x10       ; A period low = 16
OUT 0x61, R0       ; write PWM A period register
LDI R0, 6
OUT 0x63, R0       ; A duty low = 6
; ... set both high bytes and dead-times, then channel B registers ...
LDI R6, 3
OUT 0x60, R6       ; enable both A and B (bits 0 and 1)
```

The **actual 16-bit machine words** include `1010` for `LDI R0,0x10`, `E161` for `OUT 0x61,R0`, `1C03` for `LDI R6,3` and `ED60` for `OUT 0x60,R6`. When `ED60` is accepted, the PWM enable byte becomes `03`. The PWM block continues generating outputs while the processor reads back configuration and polls the timer.

![Actual CPU-to-PWM register writes and configuration timing from Verilog capture](https://raw.githubusercontent.com/Abdul-Wasia/dsd8-TriSync-DSD/main/docs/assets/waveforms/configure.svg)

*Figure 6 — Instruction-driven PWM setup from the integrated RTL, not a JavaScript approximation.* [GTKWave screenshot](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/configure-gtkw.png) · [bus readback file](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/evidence/smoke-io.tsv) · [integration testbench](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/tb/tb_dsd8_interrupt_top.v).

### Timer/event: a separate, older peripheral

The [timer/event controller](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/rtl/interrupt_controller.v) occupies **`0x50–0x5F`** and has two 16-bit counters, thresholds, enable/trigger controls, sticky flags and a priority-selected source ID. The CPU polls status at `0x58`, clears at `0x59` and can report an event on LEDs. **There is no CPU IRQ input, automatic interrupt entry, handler stack or hardware vectoring.**

![Actual timer polling and event-status timing](https://raw.githubusercontent.com/Abdul-Wasia/dsd8-TriSync-DSD/main/docs/assets/waveforms/poll.svg)

[Timer register reference](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/doc/interrupt_addon.md) · [Timer GTKWave capture](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/timers-gtkw.png) · [CPU/TIMER integration report](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/results.html).

## 7. Development process and gradual integration

The engineering sequence is documented through sources and reproducible tests, not inferred from a polished diagram:

1. **Instruction set and module interfaces:** agree on PC, decoder, ALU, register, RAM and I/O signal widths.
2. **Block-level development:** build separate RTL modules and tests; check synchronous reset, writes and corner conditions.
3. **CPU integration:** connect datapath/control; assemble programs; compare retirement logs with the course reference model.
4. **Bus handshake fixes:** test stalled volatile reads and idle behavior; reproduce historical failures before the fix.
5. **Timer integration:** decode `0x50–0x5F`, poll source flags and clear them with software.
6. **PWM integration:** decode `0x60–0x6A`, configure two independent channels and verify nonoverlap.
7. **Measured report:** archive real VCD source dumps, derive SVGs, capture GTKWave images, count CPI/stalls and validate links.

[Requirement-to-evidence audit](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/IMPLEMENTATION_AUDIT.md) · [Bug history](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/BUG_HISTORY.md) · [Source-to-output execution notebook](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/execution.html).

## 8. Module-by-module implementation

| RTL block | Job and observable signals | Test / evidence |
|---|---|---|
| [`prog_counter.v`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/rtl/prog_counter.v) | 9-bit PC reset, increment and branch target load | [`pc.svg`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/pc.svg), `tb_prog_counter` |
| [`instr_memory.v`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/rtl/instr_memory.v) | 512-word, 16-bit instruction ROM | [`rom.svg`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/rom.svg), `tb_instr_memory` |
| [`instr_decoder.v`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/rtl/instr_decoder.v) | Decode fields of 16-bit instruction | [`decode.svg`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/decode.svg), `tb_instr_decoder` |
| [`control_unit.v`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/rtl/control_unit.v) | FETCH/EXECUTE/IO_WAIT/WRITEBACK/HALTED, enables and retire | [`control.svg`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/control.svg), `tb_control_unit` |
| [`register_file.v`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/rtl/register_file.v) | R0–R7 read/write ports and writeback | [`rf.svg`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/rf.svg), `tb_register_file` |
| [`alu.v`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/rtl/alu.v) | ADD/SUB, logical ops, shift, compare | [`alu.svg`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/alu.svg), `tb_alu_random` |
| [`flags_reg.v`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/rtl/flags_reg.v) | Latch Z/N/C/V on selected instructions | [`flags.svg`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/flags.svg), `tb_flags_reg` |
| [`data_memory.v`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/rtl/data_memory.v) | 256-byte RAM reset/read/write | [`ram.svg`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/ram.svg), `tb_data_memory` |
| [`io_bus.v`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/rtl/io_bus.v) | Port read/write and delayed ready handshake | [`io.svg`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/io.svg), `tb_io_bus` |
| [`dsd8_cpu.v`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/rtl/dsd8_cpu.v) | Integrated core + retire trace signals | [`fetch.svg`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/fetch.svg), `tb_cpu_handshake` |
| [`dsd8_top.v`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/rtl/dsd8_top.v) | Baseline ROM/CPU/standard-I/O wrapper | [`ldi.svg`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/ldi.svg), `tb_dsd8_top` |
| [`interrupt_controller.v`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/rtl/interrupt_controller.v) | Timer/event counters, status and software polling | [`timers.svg`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/timers.svg), `tb_interrupt_controller` |
| [`pwm_controller.v`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/rtl/pwm_controller.v) | Two independent complementary PWM channels | [`pwm.svg`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/pwm.svg), `tb_pwm_controller` and `tb_pwm_duty_sweep` |
| [`dsd8_interrupt_top.v`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/rtl/dsd8_interrupt_top.v) | Extended wrapper, address decode and read-data mux | [`configure.svg`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/configure.svg), `tb_dsd8_interrupt_top` |

The [interactive module atlas](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/modules.html) gives interface pins, code excerpts, expected behavior, measured signals and current limitations for each block.

## 9. Actual instruction execution and waveforms

Sir's central question is **what changes at each clock**, not just whether LEDs eventually show a value. The checked-in [assembly-to-HEX listing](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/evidence/walkthrough.lst), [per-retirement RTL log](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/evidence/walkthrough.trace), [execution JSON](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/evidence/execution.json) and retained VCD allow the following values to be checked.

| PC | Assembly | 16-bit HEX | Effect in RTL |
|---|---|---|---|
| `001` | `LDI R1,5` | `1205` | R1 becomes `05`; flags held |
| `002` | `LDI R2,3` | `1403` | R2 becomes `03`; flags held |
| `003` | `ADD R3,R1,R2` | `4650` | ALU `05+03→08`; R3=`08`, flags `ZNCV=0000` |
| `005` | `ST [R0],R4` | `3800` | RAM[`2A`] becomes `05` |
| `006` | `LD R5,[R0]` | `2A00` | R5 becomes `05` |
| `007` | `CMP R5,R1` | `B148` | Compares `05−05`; Z set, **no register write** |
| `008` | `BEQ 0x00A` | `D00A` | Z=1, so PC loads `00A` |
| `00B` | `IN R6,0x40` | `EC40` | Waits for ready; R6 receives `05` |
| `00E` | `OUT 0x02,R6` | `ED02` | LED output becomes `05` |

### LDI — a register changes at WRITEBACK

![Real VCD-derived LDI R1,5 trace from CPU integration](https://raw.githubusercontent.com/Abdul-Wasia/dsd8-TriSync-DSD/main/docs/assets/waveforms/ldi.svg)

*Figure 7 — The instruction `1205` is fetched, decoded, and its immediate `05` is committed to R1 on the retirement edge. LDI does not change Z/N/C/V.* [Exact event data](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/evidence/execution.json).

### ADD — ALU result and flags

![Real VCD-derived ADD R3,R1,R2 trace with ALU and register-write timing](https://raw.githubusercontent.com/Abdul-Wasia/dsd8-TriSync-DSD/main/docs/assets/waveforms/add.svg)

*Figure 8 — `4650`: R1=05, R2=03, R3=08 at WRITEBACK (recorded retirement time **145 ns**). The flags update on the arithmetic commit edge.* [Real instruction trace](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/evidence/walkthrough.trace).

### Conditional branch — three iterations, taken and not taken

```asm
LDI R1, 3
LDI R2, 0
LDI R3, 1
LOOP: ADD R2, R2, R3
      SUB R1, R1, R3
      CMP R1, R0
      BNE LOOP
HLT
```

The real [`sim/compare_loop.asm`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/sim/compare_loop.asm) retires **16 instructions**. R1 counts down to `00`, R2 accumulates to `03`, and Z=1 at loop exit. A **taken branch** loads the target into the PC; when the zero flag finally indicates equality, BNE **falls through**.

![Measured VCD-derived CMP and BNE loop trace showing PC changes and flags](https://raw.githubusercontent.com/Abdul-Wasia/dsd8-TriSync-DSD/main/docs/assets/waveforms/branch_loop.svg)

*Figure 9 — Real RTL branch-loop waveform. The associated retirements match the course reference simulator.* [Final state](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/evidence/compare_loop.state.json) · [RTL trace](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/evidence/compare_loop.trace).

### An instruction cycle is not one clock

For ready instructions, the control FSM performs `FETCH` → `EXECUTE` → `WRITEBACK`. I/O can spend extra edges in `IO_WAIT`. The [walkthrough](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/evidence/performance.json) takes **47 active execution clocks for 14 retired instructions**: nominal 42 plus **5 stall clocks** (CPI **3.357**). A sample 3-cycle ready ADD does **not** imply that every program has CPI=3.

![Actual delayed-I/O handshake and instruction timing](https://raw.githubusercontent.com/Abdul-Wasia/dsd8-TriSync-DSD/main/docs/assets/waveforms/transfer.svg)

[Actual GTKWave transfer screenshot](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/transfer-gtkw.png) · [Instruction-level execution notebook](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/execution.html).

## 10. Testbench strategy and verification

We do **not** rely on a screenshot saying “PASS.” We retain test inputs, expected outcomes, VCD evidence and logs so a reader can re-run the work.

| Verification layer | Observed archived result | Meaning |
|---|---:|---|
| Module and integration benches | **18 PASS / 0 FAIL / 0 BLOCKED** | ALU, decoder, PC, ROM, RAM, flags, bus handshake, both system tops, PWM, timer |
| Baseline reference traces | **40 PASS / 0 FAIL / 0 BLOCKED** | Local T01–T40 recorded retirement traces agree with archived golden reference |
| Additional sample pipelines | **2 PASS** | Multiply/popcount pipelines duplicate T36/T37; not extra unique cases |
| RTL syntax/elaboration | **PASS** | Icarus null-target lint; **not** synthesis or timing closure |
| ALU exercise | **12,200 total vectors; 0 mismatches** | [Opcode and operand bins](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/evidence/alu-coverage.txt) |
| Report integrity checks | **Archived as passing** | VCD-derived SVG reproducibility, GTKWave screenshot hashes, performance recomputation, link and file checks |

**Total archived: 58 unique cases PASS.** [Complete regression console](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/evidence/regression.log) · [Machine-readable results](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/evidence/results.json) · [Testing report](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/TESTING_REPORT.md).

The [waveform manifest](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/manifest.json) identifies VCD sources and reproducible captures. Retained compressed VCDs are in [`docs/assets/waveforms/`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/tree/main/docs/assets/waveforms), and **five original GTKWave screenshots** are linked from the report. The [report validator](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/scripts/validate_report.py) checks that figures and measurements match their sources. **A reader should rerun the tests** before treating archived results as independently reproduced.

## 11. Measured performance, CPI and bottlenecks

**CPI (cycles per instruction) = active execution clock edges / retired instructions.** The recorded profiles exclude reset edges; they separately report stalls. These are simulation measurements, not a physical operating-frequency measurement.

| Program / case | Retired instructions | Active clocks | Stall clocks | CPI | Observed outcome |
|---|---:|---:|---:|---:|---|
| [Multiply](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/sim/multiply.asm) | 51 | 153 | 0 | **3.000** | LEDs `5B` = 91 |
| [Popcount](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/sim/popcount.asm) | 44 | 132 | 0 | **3.000** | LEDs `06` |
| [Bubble sort](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/sim/bubblesort.asm) | 478 | 1,434 | 0 | **3.000** | RAM values `1,2,3,4,5,7,8,9` |
| [Walkthrough](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/sim/walkthrough.asm) | 14 | 47 | 5 | **3.357** | RAM[`2A`] = `05`; LEDs `05` |
| [Delayed I/O T34](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/sim/tests/T34.asm) | 4 | 14 | 2 | **3.500** | Bus wait measured |
| [PWM/Timer smoke](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/sim/interrupt_smoke.asm) | 75 | 225 | 0 | **3.000** | PWM programmed; LEDs `A5` |

[Full measured performance dataset](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/evidence/performance.json) includes program-memory words and distinct data-RAM locations touched.

**Main bottlenecks and feasible future improvements:** 3-state multi-cycle throughput (no overlap), IO_WAIT stalls for slow devices, limited instruction/data memory, bytewise updates to 16-bit PWM registers, software timer polling rather than CPU hardware interrupt handling, and no synthesis/clock-frequency characterization. A pipeline, buffering/shadow PWM registers, improved peripherals or a genuine IRQ interface are **future design ideas, not implemented results**.

## 12. Engineering bugs and resolutions

A credible design report should show the failed case **before** the fix, its root cause, and a test that catches regression.

| Real issue | Root cause → fix | Evidence |
|---|---|---|
| Icarus rejected a function-result bit select | Store result in a local variable before selecting the bit | [Runner/ALU fix](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/commit/66f87898d570a6dea0448be3eaa4d40f26f4f8c1) |
| Windows directory containing spaces broke bundled Icarus startup | Temporary drive alias for the subprocess toolchain | [Runner and path helper](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/scripts/windows_path.py) |
| Read of delayed/volatile I/O could use data **after** accepting ready | Latch the accepted byte on the handshake edge; add a dedicated test | [Protocol correction](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/commit/63281132) · [transfer waveform](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/waveforms/transfer.svg) |
| Idle `io_ready` acknowledged a transfer with no request | Qualify the peripheral ready handshake by request signals | [Bus/handshake test](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/tb/tb_io_bus.v) |
| ALU random generator under-covered some opcodes | Bound random selection and verify actual opcode bins | [Coverage evidence](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/evidence/alu-coverage.txt) |
| Sample program results were counted twice | Recognize T36/T37 overlap and report unique counts separately | [Accounting fix](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/commit/c14e0898fe05516167fe13d4b6c72b03f5d46cf1) |

[Full bug ledger](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/BUG_HISTORY.md) includes original failing messages, fixes, evidence and lessons. The [negative-control replay](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/evidence/negative-controls.txt) intentionally reproduces historical failures under old sources; those failures are **not** current regression failures.

## 13. Cross-group testbench comparison

The professor asked groups to test one another using the frozen ISA and module interface. **No partner-authored testbench has yet been supplied or run against TrySync.** The [partner-bench importer](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/scripts/run_partner.py) is implemented and the [handoff instructions](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/CROSS_TEAM.md) specify how to review and run a supplied bench, hash its input and store the verdict.

```powershell
python scripts/run_partner.py path/to/peer.v --top tb_peer
```

The project's own `tb_cpu_handshake.v` can verify the importer interface, but is **not** external cross-group testing. A genuine partner result must be documented with the partner source, compatibility assumptions and exact output.

## 14. Lessons learned and known limitations

**Engineering lessons demonstrated by the work:**

- **Hardware correctness is in timing:** a bus byte sampled one clock late can differ from the accepted byte even when final tests appear reasonable.
- **A passing trace is bounded evidence:** the 40 local programs test specific behavior, not every possible ISA sequence or the professor's private grading suite.
- **A verified peripheral needs a control path:** showing `OUT 0x60`, register write, PWM phase progression and output transitions is stronger than only a duty-cycle graph.
- **Verification quality is measurable:** random trials need bin accounting; cases that duplicate an existing golden program must not inflate unique totals.
- **Documentation can be wrong:** clarify that our Timer uses **polling** and that PWM outputs are **digital pins**, not an inverter or verified analog-voltage controller.

Each student's **personal learning reflection still needs their own words and sign-off**: see [Team and reflection record](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/TEAM.md). Do not represent a generated reflection as a student's testimony.

**Known open items:** no confirmed partner bench, recorded video, FPGA board/pins, synthesis utilization, timing closure or PCB/physical build. Timer CPU IRQ/vectoring, UART and standard `0x30–0x31` timer are not implemented. Proposed physical integration is clearly labelled [here](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/index.html#physical).

## 15. Video demonstration and handoff

**Video status: storyboard prepared; actual 5–10-minute recording and public link pending.** Please do not add a fake URL.

Suggested sequence (about 7–8 minutes): project/team and schematic → PC/IR/FSM → LDI/ADD/CMP/BNE captured waves → delayed I/O and flags → assembly/HEX PWM programming → dead-time and 0–100% duty sweep → timer polling → 58-case regression and CPI → bugs/limitations. [Narration and shot-by-shot script](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/VIDEO.md).

**Submission package:** [Editable PowerPoint](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/assets/presentation/TriSync_DSD8_Final_Viva.pptx) · [Speaking notes](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/FINAL_PRESENTATION_NOTES.md) · [Final checklist](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/FINAL_SUBMISSION_CHECKLIST.md) · [Engineering report](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/index.html) · [Evidence archive](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/evidence/results.json).

**Hosting:** `docs/index.html` is a portable offline report. Its GitHub Pages URL was **not confirmed live** in the checked-in audit; do not claim the site is published until Pages is enabled and tested.

## 16. Reproduce the project and references

### Quick start (Windows PowerShell or equivalent terminal)

**Prerequisites:** Python 3.10+, `iverilog` and `vvp` on PATH (or the documented local bundled executable directory); GTKWave for visual inspection. The fresh clone does **not** include the previously untracked Windows Icarus distribution. GNU Make is optional; `make all` is an alias for the runner.

```powershell
git clone https://github.com/Abdul-Wasia/dsd8-TriSync-DSD.git
cd dsd8-TriSync-DSD

python scripts/run_all.py
python scripts/run_all.py --lint-only
python scripts/run_wave.py tb_pwm_demo --no-view
python scripts/run_wave.py tb_pwm_duty_sweep --no-view
python scripts/run_wave.py tb_dsd8_interrupt_top --no-view
python scripts/run_wave.py tb_dsd8 --test T36 --no-view
python scripts/validate_report.py
```

For rebuilding all archived evidence and the static report:

```powershell
python scripts/build_evidence.py
python scripts/render_report.py
python scripts/validate_report.py
```

For interactive GTKWave recapture (requires a GUI and optional Pillow): `python scripts/capture_gtkw.py fetch transfer configure timers pwm`. For the viva deck rebuild, use `python scripts/build_viva_presentation.py` (optional Python presentation dependencies). The complete [command-by-command handoff](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/docs/handoff.html) distinguishes generation from checking.

### Repository orientation

| Folder | What is there |
|---|---|
| [`rtl/`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/tree/main/rtl) | CPU datapath/control, ROM/RAM, I/O, timer and PWM Verilog |
| [`tb/`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/tree/main/tb) | Self-checking module and integration benches |
| [`sim/`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/tree/main/sim) | Assembly programs, generated HEX and local T01–T40 tests |
| [`scripts/`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/tree/main/scripts) | Regression, evidence/VCD parsing, report build and integrity validation |
| [`docs/`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/tree/main/docs) | Responsive public-facing engineering report and diagrams |
| [`docs/evidence/`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/tree/main/docs/evidence) | Regression, source/HEX/trace, CPI and PWM machine data |
| [`docs/assets/waveforms/`](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/tree/main/docs/assets/waveforms) | VCD-derived SVGs, screenshots and source VCD archives |

### References

- [Course DSD-8 Specification and test requirements](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/DSD8-Processor-Project-Specification.pdf) and [course kickoff](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/DSD-8%20Processor%20Project%20Kickoff.pdf).
- [Detailed CPU / ISA implementation reference](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/final.md) and [PWM technical design guide](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/blob/main/PWM_TECHNICAL_DEFENCE_GUIDE.md).
- [Icarus Verilog documentation](https://steveicarus.github.io/iverilog/) · [GTKWave documentation](https://gtkwave.sourceforge.net/) · [IEEE 1364-2005 Verilog standard](https://standards.ieee.org/standard/1364-2005.html).
- [GitHub Pages documentation](https://docs.github.com/en/pages) for publishing the existing static report.

---

**Assessment integrity:** Links, screenshots, traces and quantities above identify what is *actually archived in this repository*. They do not establish team-member authorship, independent external conformance, physical FPGA operation, or completion of pending video and partner-bench work. Those must be documented separately if later performed.
