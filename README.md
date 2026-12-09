# TrySync / TriSync — DSD-8 processor system

**Sukkur IBA University · Digital System Design**
An 8-bit processor, real serial I/O, software-polled events, and complementary PWM—explained through RTL, self-checking tests, actual waveforms, and generic netlists.

[Engineering website](docs/engineering.html) · [Comprehensive report source](doc/ENGINEERING_REPORT.md) · [39-page report PDF](docs/reports/TrySync_Engineering_Report.pdf) · [Evidence summary](docs/review.html) · [Evidence inventory](docs/ASSET_INVENTORY.md)

| Recorded RTL baseline | Public bounded contracts | Generic synthesis | Post-synthesis |
| --- | --- | --- | --- |
| **62/62 PASS** | **40/40 executions PASS** | **7 targets; 0 latches** | **46 checks PASS** |

These are separate evidence layers with overlapping coverage, not 148 independent tests. Private grading, physical FPGA operation and a completed video are not claimed. Measurements below come from the existing current-evidence snapshot; the documentation refresh adds real GTKWave captures from those VCDs.

## 1. Project overview

DSD-8 is a multi-cycle Harvard processor: instructions, byte RAM and I/O ports occupy separate address spaces. The CPU runs the course's frozen sixteen-opcode ISA and exposes an in-order retirement trace for verification. Software programs port-mapped peripherals using ordinary `IN` and `OUT` instructions.

The engineering story extends beyond making a program finish: a volatile-input test exposed an accepting-edge bug; coverage-bin review exposed missing random trials; netlist simulation exposed a zero-filled synthesized ROM. The [bug ledger](docs/BUG_HISTORY.md) preserves these mechanisms and their fixes.

## 2. Team members

| Member | Contribution record |
| --- | --- |
| Muhammad Zuhaib | **To be confirmed by team:** personal implementation, testing/review and reflection |
| Farooq Ahmed | **To be confirmed by team:** personal implementation, testing/review and reflection |
| Abdul Wasia | Named Git records exist; personal scope and AI-assisted versus individual work require confirmation |

The [team record](docs/TEAM.md) separates recorded authorship, speaking order and actual ownership. Student IDs, section/instructor details and signed task delegation remain to be confirmed by team.

## 3. Project objectives

- Implement the fixed programmer model without changing opcode encodings or architectural flag semantics.
- Verify modules independently, then compare complete instruction traces and top-level side effects.
- Demonstrate RAM, delayed I/O, serial receive/echo, timer polling and CPU-programmed PWM.
- Check synthesized functional behavior as well as resource counts.
- Make every result inspectable through sources, logs, VCDs and reproducible commands.

## 4. Architecture overview

![Complete DSD-8 system and wrapper boundaries](docs/assets/engineering/system.svg)

**Figure 1 — Complete system architecture.** The source-derived diagram connects instruction ROM, CPU and the port bus, including the RAM inside the core.
The extended wrapper selects standard I/O, events and PWM; the separate serial wrapper exposes RX/TX. It does not imply a combined serial-plus-PWM wrapper or physical board wiring. [RTL atlas](docs/modules.html).

| Property | Implemented value |
| --- | --- |
| Datapath / instruction / PC | 8 / 16 / 9 bits |
| ROM / RAM / registers | 512 × 16 words / 256 × 8 bytes / eight writable byte registers |
| Flags | Z, N, C, V; subtraction carry means **no borrow** |
| Controller | FETCH → EXECUTE → WRITEBACK; IO_WAIT and HALTED |
| Ready instruction | Normally 3 active clock edges; I/O can add waits |
| Reset and completion | Active-low synchronous reset; HLT retires once |

[CPU datapath](docs/assets/datapath.svg) · [Control FSM](docs/assets/fsm.svg) · [Clock-level explanations](docs/CLOCK_LEVEL_ENGINEERING.md).

## 5. Standard features of DSD-8

Opcodes `0–F` implement NOP, LDI, LD, ST, ADD, SUB, AND, OR, XOR, SHL, SHR, CMP, JMP, conditional branches, IN/OUT, and HLT. IN and OUT share opcode `E`. Eight branch predicates inspect Z/N/C/V; CMP changes flags without writing a register. R0 is writable, SHR is logical, and instructions other than the specified arithmetic/logic/compare group preserve flags.

There is no hardware multiply, stack, call instruction or CPU interrupt entry. Multiply and population count are software demonstrations. See [ISA detail](final.md), [design report](doc/DESIGN_REPORT.md) and the [original specification](DSD8-Processor-Project-Specification.pdf).

## 6. Additional implemented features

| Feature | Actual implementation and proof |
| --- | --- |
| Complementary PWM | Two independent channels, 16-bit period/duty, 8-bit dead-time, readback; [controller](rtl/pwm_controller.v), [bench](tb/tb_pwm_controller.v) |
| Timer/event add-on | Two 16-bit counters, gated sticky flags, W1C and priority; software polls status, with **no CPU IRQ/vector entry** |
| UART | Synthesizable 8N1 TX/RX, one-byte mailbox, accepting-read clear; independent wire decoder observes `Hi!` |
| Complete standard I/O | Switches, buttons, LEDs, hexadecimal display, UART registers, byte timer, port-local delayed echo |
| Verification interface | Per-instruction PC/IR, RF write, RAM write and post-instruction flags |

The original `dsd8_top` has no UART pins and holds RX idle. Use [dsd8_uart_top](rtl/dsd8_uart_top.v) for actual serial stimulus. Use [dsd8_interrupt_top](rtl/dsd8_interrupt_top.v) for events/PWM.

## 7. Standard I/O and additional register maps

All addresses below are hexadecimal **I/O ports**, distinct from RAM addresses. R = read; W = write.

| Standard port | Access | Meaning |
| --- | --- | --- |
| `00`, `01`, `02` | R, R, W | Switches; five buttons; LED latch |
| `10`, `11` | W | Hexadecimal byte shown as 00HH; digit-enable mask |
| `20`, `21`, `22` | W, R, R | UART TX; RX read-to-clear; status bit0 busy / bit1 valid |
| `30`, `31` | R, W | Byte timer count; control bit0 enable / bit1 clear |
| `40` | R/W | SLOW_ECHO, 0–7 pre-ack wait edges |

| Optional ports | Access | Meaning |
| --- | --- | --- |
| `50–51`, `54–55` | R/W | Event timer A/B counter low/high |
| `52–53`, `56–57` | W | A/B threshold low/high |
| `58`, `59` | R, W | Sticky status/pending; write-one-to-clear |
| `5A`, `5B`, `5C` | R/W, R, W | Enables/vector storage; priority source; timer mode/load |
| `5D`, `5E`, `5F` | W | Event trigger; manual trigger; reserved |
| `60` | R/W | PWM enable bits A/B = 0/1 |
| `61–62`, `63–64`, `65` | R/W | A period; duty; dead-time |
| `66–67`, `68–69`, `6A` | R/W | B period; duty; dead-time |

Unmapped/wrong-direction standard reads return zero; writes are discarded. PWM multi-byte writes are live and non-atomic: configure while disabled. [Full standard contract](docs/STANDARD_IO.md) · [Complete add-on reference](doc/interrupt_addon.md).

## 8. How to run the project

Run from the repository root with **Python 3.10+** and **Icarus Verilog** (`iverilog`, `vvp`). Regression uses the Python standard library. The runner also supports the local Windows tool distribution at `tools/iverilog/app/bin/`; it handles paths containing spaces through a temporary drive alias.

```powershell
python scripts/run_all.py
python scripts/run_all.py --lint-only
python scripts/run_conformance.py
python scripts/run_spec_contracts.py --ci
python scripts/validate_report.py
python scripts/run_synthesis.py --check
```

Inspect an actual waveform (GTKWave is optional):

```powershell
python scripts/run_wave.py tb_dsd8_top --asm ldi_add --no-view
python scripts/run_wave.py tb_uart_echo --no-view
python scripts/run_wave.py tb_dsd8_interrupt_top --no-view
```

Omit `--no-view` to open GTKWave. `make all`, `make test`, `make lint` and `make conformance` are aliases. Offline website: open `docs/engineering.html`; no backend is needed. [Documentation build instructions](docs/DOCUMENTATION_BUILD.md) explain optional PDF tools, inventory and authenticated screenshot generation.

Start the local engineering dashboard with:

```powershell
python run_dashboard.py
```

In the **PWM / UART / I/O** tab, **Run PWM bench + open GTKWave** runs the real
`tb_pwm_demo` RTL simulation, writes a fresh VCD, and opens it in GTKWave. The
[dashboard guide](dashboard/README.md) has details; its [fresh browser capture](dashboard/screenshots/peripherals.png)
shows the real GTKWave preview and launch button.

## 9. Verification summary

| Layer | Recorded result | What it establishes |
| --- | --- | --- |
| Unit/integration benches | 22 PASS | Arithmetic, storage, control, handshake and peripherals |
| Repository baseline | T01–T40 PASS | All ten retirement fields match stored golden traces |
| Public bounded campaign | C01–C40 executions PASS | Stronger generated programs, all-RAM and output checks; C26 interpretation remains partial |
| Serial integration | `48 69 21` → `Hi!` | Real RX wire stimulus, read-to-clear and independently decoded TX |
| Generic netlists | 40 traces + 6 benches PASS | Synthesized functional behavior, including serial and PWM smoke |
| External flags bench | 5 directed + 3,000 random cycles PASS | Pinned HAQ test against the RTL; separate from signed reciprocal review |

The ALU bench checks 200 directed + 12,000 random vectors with zero mismatches and verified opcode-bin totals. Two sample pipelines duplicate T36/T37 and are not counted again. [Raw current console](docs/evidence/spec/command-1.log) · [Conformance detail](docs/CONFORMANCE_REPORT.md) · [Testbench strategy](docs/TESTBENCH_STRATEGY.md).

## 10. Real waveform highlights

The following are readable crops of actual GTKWave windows opened from the current retained VCDs. Full window captures, SVG views, crop coordinates, signal lists, time windows and input/output SHA-256 values are in the [figure manifest](docs/assets/engineering/manifest.json). Click an image for inspection at original size.

### Instruction and memory execution

![LDI GTKWave capture](docs/assets/engineering/ldi-detail.png)

**Figure 2 — LDI fetch to commit.** The real `1205` instruction selects immediate `05` and destination R1.
The accepting writeback edge is 55 ns; flags remain unchanged. [Readable VCD view](docs/assets/engineering/ldi.svg) · [Original dump](docs/evidence/spec/tb_dsd8_top_ldi_add.vcd.gz).

![ADD GTKWave capture](docs/assets/engineering/add-detail.png)

**Figure 3 — ADD result and flags.** The next arithmetic instruction selects `05` and `03`, producing `08`.
At 115 ns R3 is written and post-instruction ZNCV is `0000`; the four-instruction example uses 12 active clocks. [Readable view](docs/assets/engineering/add.svg).

![CMP and branch GTKWave capture](docs/assets/engineering/branch-detail.png)

**Figure 4 — CMP/BNE loop termination.** The final loop iterations show comparison flags controlling the PC load.
BNE is taken twice and then falls through; the complete run retires 16 instructions with final R1=`00`, R2=`03`. [Readable view](docs/assets/engineering/branch.svg) · [Program](sim/compare_loop.asm).

![RAM store/load GTKWave capture](docs/assets/engineering/ram-detail.png)

**Figure 5 — RAM write and readback.** ST commits byte `05` to address `2A` at 205 ns.
The subsequent LD returns that byte through the RAM writeback path; memory addresses and I/O ports remain separate. [Readable view](docs/assets/engineering/ram.svg).

### Handshake and serial I/O

![Delayed echo GTKWave capture](docs/assets/engineering/handshake-detail.png)

**Figure 6 — SLOW_ECHO and io_ready.** `io_rd`/`io_wr` are the real read/write requests; their asserted direction is the active I/O request.
The CPU holds its instruction during pre-ack waits, captures IN data on `io_rd && io_ready`, and writes it back later. Current walkthrough: 45 clocks, 14 retirements, 3 stalls. [Readable view](docs/assets/engineering/handshake.svg).

![UART GTKWave capture](docs/assets/engineering/uart-detail.png)

**Figure 7 — UART receive, read-to-clear and transmit.** Actual serial `H` reaches the receive mailbox, sets valid, and is consumed by an accepting port `21` read.
Port `20` starts TX and busy asserts; the full self-checking run independently decodes `Hi!`. [Readable view](docs/assets/engineering/uart.svg) · [Actual console](docs/evidence/spec/tb_uart_echo.log).

### Autonomous peripherals

![PWM dead-time GTKWave capture](docs/assets/engineering/pwm-detail.png)

**Figure 8 — Independent PWM and dead-time.** Channel B uses P=12, D=5 and T=2 clocks.
Measured steady-state widths are 3 high-side, 5 low-side and 4 both-off clocks; dead-time reduces actual active duty. These are digital logic outputs. [Readable view](docs/assets/engineering/pwm.svg).

![Timer counting GTKWave capture](docs/assets/engineering/timer-detail.png)

**Figure 9 — Standard timer clear, count and disable.** An accepted `31 ← 03` clears and enables the byte counter.
The counter increments on clock edges, then retains its value after disable; the full bench also checks disabled clear and modulo-256 wrap. [Readable view](docs/assets/engineering/timer.svg).

## 11. Synthesis summary

![Actual Yosys extended-system hierarchy](docs/assets/synthesis/dsd8_interrupt_top.svg)

**Figure 10 — Synthesized extended-system hierarchy.** This existing diagram is generated from actual Yosys module instances.
Edges denote containment rather than pin routing. The image-bound generic netlist completes the 225-clock smoke program and drives LED `A5`. [Netlists, stats and logs](docs/evidence/synthesis/summary.json).

| Target | Generic cells | Flip-flop bits | Latches |
| --- | ---: | ---: | ---: |
| CPU | 5,713 | 2,169 | 0 |
| PWM controller | 1,426 | 140 | 0 |
| Timer/event controller | 980 | 80 | 0 |
| Extended system | 9,101 | 2,499 | 0 |
| I/O bus, serial enabled | 687 | 110 | 0 |
| UART | 266 | 45 | 0 |
| Serial system | 6,493 | 2,279 | 0 |

Yosys `synth -noabc` produces generic cells, not FPGA LUT/BRAM utilization. RAM becomes flip-flops in this flow. There is no target-board Fmax, routed timing, power or physical test result. The [synthesis report](docs/SYNTHESIS.md) preserves the original ROM failures and corrected run.

## 12. Demonstration programs

| Program | Observed result | Retired / clocks / stalls | CPI |
| --- | --- | --- | ---: |
| [Multiply](sim/multiply.asm) | 13 × 7 = `5B`; LEDs | 51 / 153 / 0 | 3.000 |
| [Popcount](sim/popcount.asm) | `B7` has 6 set bits; LEDs | 44 / 132 / 0 | 3.000 |
| [Bubble sort](sim/bubblesort.asm) | RAM: 1,2,3,4,5,7,8,9 | 478 / 1,434 / 0 | 3.000 |
| [Walkthrough](sim/walkthrough.asm) | RAM `2A=05`, echo and LED `05` | 14 / 45 / 3 | 3.214 |
| Local delayed echo T34 | Accepted/read `03` | 4 / 15 / 3 | 3.750 |
| [PWM/event smoke](sim/interrupt_smoke.asm) | Readback F0–FA, event clear, LED `A5` | 75 / 225 / 0 | 3.000 |

CPI = active execution edges / retired instructions; reset/drain excluded, stalls and retiring HLT included. [Current dataset](docs/evidence/spec/current.json) · [Demonstration guide](docs/DEMONSTRATIONS.md).

## 13. Reports and documentation links

| Review need | Artifact |
| --- | --- |
| Comprehensive engineering account | [Editable main report](doc/ENGINEERING_REPORT.md), [PDF](docs/reports/TrySync_Engineering_Report.pdf), [browser edition](docs/engineering.html) |
| Original focused deliverables | [Design source](doc/DESIGN_REPORT.md) / [8-page PDF](docs/reports/TrySync_Design_Report.pdf); [verification source](doc/VERIFICATION_REPORT.md) / [5-page PDF](docs/reports/TrySync_Verification_Report.pdf) |
| Requirements and tests | [Compliance matrix](docs/FINAL_SPEC_COMPLIANCE_MATRIX.md), [public report](docs/CONFORMANCE_REPORT.md), [bench catalog](tb/README.md), [test strategy](docs/TESTBENCH_STRATEGY.md) |
| Design history | [Bug history](docs/BUG_HISTORY.md), [identified bug log](doc/BUG_LOG.md), [team/timeline](docs/TEAM.md) |
| Evidence navigation | [Complete inventory](docs/ASSET_INVENTORY.md), [figure provenance](docs/assets/engineering/manifest.json), [execution notebook](docs/execution.html), [clock ledger](docs/cycles.html) |
| Viva and presentation | [Editable 31-slide PowerPoint](docs/assets/presentation/TriSync_DSD8_Final_Viva.pptx), [speaking notes](docs/FINAL_PRESENTATION_NOTES.md), [individual preparation](docs/viva/SYSTEM_ANSWERS.md) |
| Delivery status | [Publication record](docs/PUBLICATION.md), [handoff](docs/FINAL_HANDOFF.md), [video script/status](docs/VIDEO.md) |

[Documentation enhancement summary](docs/DOCUMENTATION_UPDATE_SUMMARY.md) lists the changed files, new figures/screenshots, validation and remaining human input.

Repository map: `rtl/` hardware; `tb/` benches; `sim/` assembly/images/traces; `tests/` public and partner cases; `scripts/` reproducible tooling; `doc/` editable reports; `docs/` offline website and published evidence. The [browser simulator](DSD8_Interactive_Processor_Simulator.html) is a teaching aid; measured results come from Icarus and recorded VCDs.

## 14. Project limitations and honest outstanding items

- **Human input:** confirm member responsibilities/reflections, IDs, instructor/section, reciprocal review and individual oral-defence completion.
- **Video:** the 7:30 storyboard exists; recording/upload and a verified viewing URL remain pending. No playback link is fabricated.
- **Grading:** no private-grader score; public C26 taken-self-loop interpretation and RAM-reset/serial-shell interfaces need instructor clarification.
- **Hardware:** no physical FPGA/PCB testing, vendor utilization, pin constraints, timing closure or analog PWM/serial measurements are evidenced.
- **Design:** serialized three-cycle core, polling overhead, single-byte UART RX mailbox and non-atomic live PWM register updates.
- **Publication:** local/offline website is available; live GitHub Pages hosting is unconfirmed. Current Git history contains the PR #4 merge (`e8270c1`); older publication prose retains its dated open-PR status.

The missing professor audio/original LMS announcement cannot be transcribed or authenticated. [Outstanding requirement record](docs/PROFESSOR_AUDIO_REQUIREMENTS.md). Future pipeline, shadow PWM registers or hardware IRQ proposals are not implemented features.
