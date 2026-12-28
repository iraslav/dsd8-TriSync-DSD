# TriSync — DSD-8 processor system

**Sukkur IBA University · Digital System Design**

[Engineering website](docs/engineering.html) · [Live public site](https://abdul-wasia.github.io/dsd8-TriSync-DSD/) · [41-page final report](docs/reports/TrySync_Engineering_Report.pdf) · [Editable report](doc/ENGINEERING_REPORT.md) · [Dashboard guide](dashboard/README.md) · [Final visual verification](docs/FINAL_VISUAL_VERIFICATION.md) · [January 1 final-review record](docs/JANUARY_01_FINAL_REVIEW.md)

## Project demonstration video

[![Team-provided DSD-8 project demonstration on YouTube](https://img.youtube.com/vi/VkzEDX9iVrg/hqdefault.jpg)](https://youtu.be/VkzEDX9iVrg)

[Watch the team-provided demonstration](https://youtu.be/VkzEDX9iVrg). YouTube oEmbed identified the title **“From Code to Signal | 8-Bit CPU Design with Timer & PWM in Verilog | DSD-8 Final Project”** and author **Wasia Khan** on 27 December 2026. The supplied runtime is **13:41**. The group leader confirmed signed-out YouTube playback; independent technical-content review remains pending. See the [video record and submission checklist](docs/VIDEO.md).

## 1. Project introduction

DSD-8 is an 8-bit, multi-cycle Harvard processor with real Verilog UART, timer/I/O and optional complementary PWM. Instructions, RAM and I/O occupy separate address spaces. Ordinary `IN` and `OUT` instructions configure the peripherals; the frozen course ISA is preserved.

**Provenance boundary:** the instructor-provided course baseline defines the DSD-8 ISA, required processor contract and reference tools; the RTL preserves that contract. Repository-level project extensions add complementary PWM, event/timer integration, serial-capable wrappers and their verification/dashboard tooling. This scope distinction does not assign individual authorship; see the [team record](docs/TEAM.md).

**Central end-to-end demonstration:** [`sim/interrupt_smoke.asm`](sim/interrupt_smoke.asm) follows ordinary CPU instructions into both PWM channels, reads eleven configuration bytes back to RAM F0–FA, then polls the timer while the outputs continue. The integrated VCD and per-edge ledger show the request/acceptance/retirement distinction; the report traces this one example from HEX through the measured pins.

| Verified layer | Actual result | Scope |
| --- | --- | --- |
| Local baseline | **62 PASS** | 22 unit/integration benches + T01–T40 |
| Public bounded contracts | **40 executions PASS** | Overlaps baseline; C26 interpretation remains qualified |
| Generic synthesis | **7 targets, 0 latches** | Fresh Yosys 0.71 run; netlist/source/count checks |
| Fresh mapped-netlist simulation | **46 PASS** | 40 instruction traces + 6 benches, zero delay |

These layers overlap; they are not 148 independent cases. The dashboard replays captured RTL edges and separately offers a real local Icarus regression button. The browser teaching model is identified separately. [Executed command records](docs/evidence/final-session/verification.json).

## 2. Team information

All members are enrolled at Sukkur IBA University, BE Digital System Design project.

| Order | Member | Programme | Role | Contribution record |
| ---: | --- | --- | --- | --- |
| 1 | Abdul Wasia | BE CSE | Group Leader | Personal implementation, integration, tests/reviews and reflection to be confirmed |
| 2 | Farooq Ahmed | BE CSE | Member | Personal implementation, tests/reviews and reflection to be confirmed |
| 3 | Muhammad Zuhaib | BE EE | Member | Personal implementation, tests/reviews and reflection to be confirmed |

The [team record](docs/TEAM.md) separates recorded authorship, speaking order and actual ownership. IDs, instructor/section and signed individual statements need genuine team input. Speaking order in the presentation is separate from module ownership.

## 3. System objectives

- Preserve the fixed programmer model, instruction encodings and flag semantics.
- Verify arithmetic/storage/control independently, then compare complete retirement traces.
- Demonstrate RAM, delayed I/O, serial echo, timer polling and CPU-programmed PWM.
- Check synthesized functional behavior as well as generic cell counts.
- Provide reproducible sources, logs, VCDs, real screenshots and readable explanations.

## 4. Baseline DSD-8 architecture

![Complete system and wrapper boundaries](docs/assets/engineering/system.svg)

**Figure 1 — Complete DSD-8 system.** Instruction ROM feeds the CPU; RAM is inside the core. Standard I/O and optional event/PWM windows use the port bus. Serial and extended wrappers are distinct. This is a source-derived explanation. **Source:** [CPU RTL](rtl/dsd8_cpu.v), [extended shell](rtl/dsd8_interrupt_top.v), [diagram provenance](docs/assets/engineering/manifest.json).

| Property | Implemented value |
| --- | --- |
| Data / instruction / PC | 8 / 16 / 9 bits |
| ROM / RAM / register file | 512×16 words / 256×8 bytes / eight writable byte registers |
| Flags | Z, N, C, V; subtraction carry means **no borrow** |
| Control states | FETCH → EXECUTE → WRITEBACK; IO_WAIT and HALTED |
| Normal cost / reset | Three active edges per ready instruction; synchronous active-low reset |

`dsd8_top` has the frozen baseline pins and holds UART RX idle. [dsd8_uart_top](rtl/dsd8_uart_top.v) exposes actual RX/TX; [dsd8_interrupt_top](rtl/dsd8_interrupt_top.v) adds events/PWM. No combined serial-plus-PWM board shell or automatic CPU interrupt entry is implied.

### Instructor baseline versus project extensions

| Layer | Scope |
| --- | --- |
| Instructor-provided baseline | DSD-8 ISA/specification, baseline processor contract and course reference tools/traces; the processor programmer model and golden traces remain unchanged. |
| Project extensions | Optional two-channel PWM, polling timer/event controller, standard-I/O/UART wrapper, focused RTL benches, reproducible evidence, dashboard and documentation. These use port I/O and do not add opcodes or CPU interrupt entry. |

This boundary describes the repository, not personal ownership. The [team record](docs/TEAM.md) identifies which member-specific contributions still need confirmation; no hours or unverified roles are assigned.

## 5. ISA cheat sheet

The opcode is `[15:12]`; `rd/cond=[11:9]`, `rs1=[8:6]`, `rs2=[5:3]`, `imm8/port=[7:0]`, `addr9=[8:0]`, I/O direction `[8]`. Fields overlap; the opcode determines their meaning.

| Opcode | Mnemonic | Effect |
| --- | --- | --- |
| `0`, `1` | NOP, LDI | No write / immediate → register |
| `2`, `3` | LD, ST | RAM[rs1] → rd / rd → RAM[rs1] |
| `4`, `5` | ADD, SUB | Byte arithmetic result and ZNCV |
| `6`, `7`, `8` | AND, OR, XOR | Logic result and flags |
| `9`, `A` | SHL, SHR | Logical shift; shifted-out bit → C |
| `B` | CMP | Subtraction flags only; no register write |
| `C`, `D` | JMP, Bcc | Absolute branch; conditional for D |
| `E` | IN, OUT | Direction 0/1; accepted port read/write |
| `F` | HLT | Retires once, then stops CPU writes |

Conditions 0–7 are BEQ/BNE, BCS/BCC, BMI/BPL, BVS/BVC. R0 is writable; SHR zero-fills. CMP never writes a destination. MOV is an OR pseudo-instruction and changes flags. There is no hardware multiply, call stack or CPU IRQ. [Full ISA](final.md) · [Original specification](DSD8-Processor-Project-Specification.pdf).

## 6. Instruction execution: actual HEX and clock-level waveforms

| PC | Actual assembly | ROM word | Writeback/retirement edge |
| --- | --- | --- | --- |
| `000` | `LDI R1, 5` | `1205` | 55 ns: R1=`05` |
| `001` | `LDI R2, 3` | `1403` | 85 ns: R2=`03` |
| `002` | `ADD R3, R1, R2` | `4650` | 115 ns: R3=`08`, ZNCV=`0000` |
| `003` | `HLT` | `F000` | 145 ns: fourth retirement |

The run uses 12 active edges for four instructions. Numeric control states 0/1/2/3/4 mean FETCH/EXECUTE/IO_WAIT/WRITEBACK/HALTED. An ALU value becomes architectural state only at its enabled committing edge. [Actual program](sim/ldi_add.asm) · [Per-edge ledger](docs/evidence/final-session/clock-level.json).

![LDI fetch and writeback](docs/assets/screenshots/ldi-detail.png)

**Figure 2 — LDI immediate writeback.** IR=`1205` selects R1 and immediate `05`; writeback commits at 55 ns without changing flags. **Source:** [actual VCD](docs/evidence/final-session/waves/tb_dsd8_top_ldi_add.vcd.gz), [bench](tb/tb_dsd8_top.v), [signal/window/image provenance](docs/assets/screenshots/manifest.json).

![ADD operands, result and retirement](docs/assets/screenshots/add-detail.png)

**Figure 3 — ADD at 115 ns.** RF operands `05`/`03` produce `08`; write-enable and retirement identify the accepting writeback edge. **Source:** [actual VCD](docs/evidence/final-session/waves/tb_dsd8_top_ldi_add.vcd.gz), [readable VCD plot](docs/assets/screenshots/add.svg), [provenance](docs/assets/screenshots/manifest.json).

![CMP and BNE loop](docs/assets/screenshots/branch-detail.png)

**Figure 4 — Comparison controls the branch.** CMP changes flags without an RF write. BNE is taken twice, then falls through after zero; final R1=`00`, R2=`03`, 16 retirements. **Source:** [program](sim/compare_loop.asm), [VCD](docs/evidence/final-session/waves/tb_dsd8_top_compare_loop.vcd.gz), [provenance](docs/assets/screenshots/manifest.json).

![RAM store and load](docs/assets/screenshots/ram-detail.png)

**Figure 5 — RAM store/load.** ST writes `05` to RAM `2A` at 205 ns; LD subsequently commits that byte at 235 ns. RAM addresses and port addresses remain distinct. **Source:** [walkthrough](sim/walkthrough.asm), [VCD](docs/evidence/final-session/waves/tb_dsd8_top_walkthrough.vcd.gz), [provenance](docs/assets/screenshots/manifest.json).

![SLOW_ECHO request and acceptance](docs/assets/screenshots/handshake-detail.png)

**Figure 6 — Wait, accept, then write back.** Request/port/data persist while ready is low. IN samples on `io_rd && io_ready`; `io_sample` preserves the byte for later RF writeback. **Source:** [VCD](docs/evidence/final-session/waves/tb_dsd8_top_walkthrough.vcd.gz), [CPU RTL](rtl/dsd8_cpu.v), [provenance](docs/assets/screenshots/manifest.json).

## 7. CPU hardware modules

| Module | Hardware role | Verification |
| --- | --- | --- |
| `prog_counter`, `instr_memory`, `instr_decoder` | PC hold/load/wrap, 512-word ROM, instruction slices | PC/ROM/decoder benches |
| `register_file`, `alu`, `flags_reg` | Dual-read RF, arithmetic/logic, enabled ZNCV | Directed/random models and flag tests |
| `data_memory` | Asynchronous read, synchronous byte write/reset clear | All 256 bytes and integration readback |
| `control_unit`, `dsd8_cpu` | Enables, five-state sequencing, accepted-input storage, ordered trace | Controller/protocol benches and 40 traces |

The operand mux selects `rd` for ST/OUT and `rs2` for register ALU operations. Writeback selects ALU, RAM, immediate or accepted I/O data. [Module atlas](docs/modules.html) · [Bench catalog](tb/README.md) · [Report Chapter 7](docs/engineering.html#7-cpu-hardware-modules).

### FSMs and related sequential behavior

The CPU control unit and UART receiver contain explicit FSM state registers. UART TX is a bit-counted shift serializer; PWM phase/dead-time and timer/event logic are counter/register datapaths; SLOW_ECHO is a busy/countdown handshake. Those are stateful, but not all are separate enum FSMs. Moore outputs depend on state alone; Mealy outputs also depend on current inputs. The CPU's combinational outputs use state and latched instruction fields, with branch control using flags, so classify individual outputs from their actual dependencies.

The dashboard's [eight diagrams](dashboard/analysis.html#moore-mealy) distinguish explicit FSMs from sequential control, show reset behavior, and link each view to its RTL. The Moore/Mealy comparison is conceptual, not an additional implemented block.

## 8. PWM add-on

Two independent channels have 16-bit period/duty and 8-bit dead-time. Port `60` enables A/B; A uses `61–65`, B uses `66–6A`. Configure while disabled: low/high writes are live and non-atomic. [Complete map](doc/interrupt_addon.md).

For stable `0<D<P` and `T<min(D,P−D)`, high width=`D−T`, low width=`P−D−T`, and total both-off=`2T` clocks. Frequency is `f_clk/P`. P=0 or D=0 holds both outputs off; D≥P requests high after startup blanking.

In the integrated `interrupt_smoke` capture, A is P16/D6/T1 and measures 5 high, 9 low, 2 both-off clocks; B is P24/D9/T2 and measures 7 high, 13 low, 4 both-off clocks. The 160 ns / 240 ns periods use the 10 ns simulation clock and do **not** establish a physical switching frequency. See [the conceptual PWM model and measured comparison](docs/engineering.html#8-pwm-add-on-from-isa-instruction-to-two-timed-outputs), [raw VCD](docs/evidence/final-session/waves/tb_dsd8_interrupt_top.vcd.gz), and [readback/timing ledger](docs/evidence/final-session/clock-level.json).

![Independent complementary PWM and dead-time](docs/assets/screenshots/pwm-detail.png)

**Figure 7 — Measured complementary PWM.** A uses P8/D3/T0. B uses P12/D5/T2 and measures **3 high, 5 low, 4 both-off clocks**. These are digital RTL outputs. **Source:** [PWM RTL](rtl/pwm_controller.v), [bench](tb/tb_pwm_demo.v), [VCD](docs/evidence/final-session/waves/tb_pwm_demo.vcd.gz), [provenance](docs/assets/screenshots/manifest.json).

The P=255/T=0 sweep measures high counts **0,64,128,191,255**. Zero/full duty correctly show constant outputs across a measured period; intermediate cases show real transitions. CPU-programmed readbacks are `10 00 06 00 01 18 00 09 00 02 03` at RAM F0–FA. [Measured data](docs/evidence/final-session/measurements.json).

![VCD-measured high-time across the five P255 duty settings](docs/assets/results/pwm-duty-sweep.svg)

**Figure 8 — Measured P255 duty sweep across five settings.** Bars are actual high-output counts; annotations give measured high fraction for each 255-clock window. **Source:** [duty-sweep bench](tb/tb_pwm_duty_sweep.v), [raw VCD](docs/evidence/final-session/waves/tb_pwm_duty_sweep.vcd.gz), [PWM RTL](rtl/pwm_controller.v), [hashed measurements](docs/evidence/visual-evidence.json).

![Measured integrated PWM high, low and both-off intervals for channels A and B](docs/assets/results/integrated-pwm-periods.svg)

**Figure 9 — Integrated A/B PWM intervals from the raw VCD.** A measures 5/9/2 clocks in period 16; B measures 7/13/4 clocks in period 24. The both-off count is the combined interval per period, not an analog dead-time guarantee. **Source:** [integrated bench](tb/tb_dsd8_interrupt_top.v), [raw VCD](docs/evidence/final-session/waves/tb_dsd8_interrupt_top.vcd.gz), [hashed measurements](docs/evidence/visual-evidence.json).

## 9. UART, Timer, Display and I/O

| Hex port | Access | Contract |
| --- | --- | --- |
| `00`, `01`, `02` | R, R, W | Switches, five buttons, LED latch |
| `10`, `11` | W | Hex byte shown as 00HH, digit-enable mask |
| `20`, `21`, `22` | W, R, R | UART TX, RX read-clear, status bit0 busy / bit1 valid |
| `30`, `31` | R, W | Byte timer count, control bit0 enable / bit1 clear |
| `40` | R/W | SLOW_ECHO, 0–7 pre-ack waits |
| `50–5F` | Optional | Two 16-bit event timers, sticky flags, masks, W1C and priority |

The UART implements 8N1 with a synchronized RX sampler and one-byte mailbox. Busy TX writes are acknowledged/ignored; accepted RX reads clear valid. The display scans decoded hexadecimal glyphs. Unmapped/wrong-direction standard reads return zero; writes are discarded. [Full I/O contract](docs/STANDARD_IO.md).

![Actual serial RX and TX](docs/assets/screenshots/uart-detail.png)

**Figure 10 — UART mailbox acceptance and echo.** Real serial H sets valid, an accepted `21` read consumes it, then `20` starts TX. The independent decoder verifies all three `Hi!` frames. **Source:** [UART RTL](rtl/uart.v), [serial bench](tb/tb_uart_echo.v), [VCD](docs/evidence/final-session/waves/tb_uart_echo.vcd.gz), [provenance](docs/assets/screenshots/manifest.json).

![Standard timer enable, count and disable](docs/assets/screenshots/timer-detail.png)

**Figure 11 — Byte timer at clock level.** Accepted `31 ← 03` clears/enables; increments follow, and later disable preserves the count. This is distinct from the optional polled event timers. **Source:** [standard bench](tb/tb_standard_io.v), [VCD](docs/evidence/final-session/waves/tb_standard_io.vcd.gz), [provenance](docs/assets/screenshots/manifest.json).

## 10. Yosys RTL synthesis

The retained flow reads RTL, checks hierarchy, converts processes, optimizes and checks connectivity, then emits real JSON/DOT. The separate `synth -noabc` flow produces generic mapped cells and resource counts.

```text
read_verilog -sv -defer rtl/*.v
hierarchy -check -top dsd8_cpu
proc; opt; check -assert
write_json <target>.json
show -format dot -prefix <target> -notitle dsd8_cpu
```

![Actual Yosys CPU ALU instance detail](docs/assets/schematics/print/dsd8_cpu-detail.png)

**Figure 12 — Readable detail from the actual Yosys CPU graph.** The exact `u_alu` region exposes real operand/result/flag ports. It is a crop of synthesis output. **Source:** [full connected SVG](docs/assets/schematics/dsd8_cpu.svg), [DOT/JSON/logs](docs/assets/schematics/manifest.json), [crop coordinates/hashes](docs/assets/schematics/print/manifest.json).

| Generic target | Cells | FF bits | Latches |
| --- | ---: | ---: | ---: |
| CPU | 5,713 | 2,169 | 0 |
| PWM controller | 1,426 | 140 | 0 |
| Event controller | 980 | 80 | 0 |
| Extended system | 9,101 | 2,499 | 0 |
| Serial-enabled I/O bus | 687 | 110 | 0 |
| UART | 266 | 45 | 0 |
| Serial system | 6,493 | 2,279 | 0 |

![Yosys generic cell and flip-flop counts for seven synthesis targets](docs/assets/results/yosys-generic-resources.svg)

**Figure 13 — Yosys generic resources for seven targets.** The dual bars compare generic cells and FF state bits; all targets have zero inferred latches. They are not FPGA LUT/BRAM utilization or timing results. **Source:** [Yosys summary](docs/evidence/synthesis/summary.json), [synthesis report](docs/SYNTHESIS.md), [hashed graph inputs](docs/evidence/visual-evidence.json).

These are generic cells, not FPGA LUT/BRAM utilization or Fmax. This review checked retained source/netlist artifacts and freshly executed 46 mapped-netlist cases. [Synthesis report](docs/SYNTHESIS.md) · [Fresh gate results](docs/evidence/final-session/gate-rerun.json).

## 11. Testing and verification

The 22 self-checking benches plus T01–T40 yield 62 unique baseline cases. Two sample pipelines duplicate T36/T37. Public C01–C40 and gate runs overlap that coverage. The ALU model checks 200 directed + 12,000 random vectors with accounted opcode bins. Serial wire decoding, RAM/output scoreboards and PWM timing assertions complement instruction traces.

[Testbench strategy](docs/TESTBENCH_STRATEGY.md) · [Fresh command results](docs/evidence/final-session/verification.json) · [Conformance qualifications](docs/CONFORMANCE_REPORT.md) · [Identified bugs and fixes](docs/BUG_HISTORY.md) · [Visual/source audit](docs/evidence/final-session/visual-audit.json).

## 12. Dashboard screenshots

The dashboard uses plain HTML/CSS/JS and a standard-library Python loopback service. Real Chrome automation exercises controls, verifies expected states, runs the actual regression/GTKWave buttons, rejects console/network errors and checks mobile overflow. **16 fresh browser PNGs** and **52 genuine GTKWave PNGs (26 full-window/crop pairs)** are retained.

![Live dashboard processor overview](dashboard/screenshots/processor-overview-desktop.png)

**Figure 14 — Desktop processor overview.** The initial recorded edge displays the fetched program, PC/FSM, registers, flags, RAM and trace. **Source:** [browser URL/state/source hashes](dashboard/screenshots/manifest.json), [browser test](dashboard/tests/browser.mjs).

![ADD writeback in the real dashboard](dashboard/screenshots/add-writeback-datapath.png)

**Figure 15 — ADD datapath at the committing edge.** Actual replay edge 9 / 115 ns shows IR `4650`, operands `05`/`03`, result/R3 `08`, and ZNCV `0000`. **Source:** [browser provenance](dashboard/screenshots/manifest.json), [raw edge ledger](docs/evidence/final-session/clock-level.json).

![Full desktop PWM, UART and timer view](dashboard/screenshots/pwm-timer-uart-desktop-full.png)

**Figure 16 — Complete peripheral evidence view.** The actual browser renders the measured duty table, GTKWave previews, UART decoder log and timer explanation. **Source:** [browser provenance](dashboard/screenshots/manifest.json), [waveform provenance](docs/assets/screenshots/manifest.json).

![Mobile dashboard controls](dashboard/screenshots/mobile.png)

**Figure 17 — Mobile processor layout at 390 pixels.** Controls wrap and remain functional without horizontal page overflow. The full-page mobile views are linked in the manifest. **Source:** [browser checks/captures](dashboard/screenshots/manifest.json).

## 13. Performance results

| Program | Actual result | Retired / clocks / stalls | CPI |
| --- | --- | --- | ---: |
| Multiply | 13×7=`5B`; LEDs | 51 / 153 / 0 | 3.000 |
| Popcount | `B7` has six set bits | 44 / 132 / 0 | 3.000 |
| Bubble sort | RAM: 1,2,3,4,5,7,8,9 | 478 / 1,434 / 0 | 3.000 |
| Walkthrough | RAM `2A=05`, echo/LED `05` | 14 / 45 / 3 | 3.214 |
| Delayed echo T34 | Accepted/read `03` | 4 / 15 / 3 | 3.750 |
| PWM/event smoke | F0–FA readback, event clear, LED `A5` | 75 / 225 / 0 | 3.000 |

CPI = active execution edges / retired instructions, including waits and retiring HLT but excluding reset/drain. [Fresh VCD-derived measurements](docs/evidence/final-session/measurements.json) · [Demonstrations](docs/DEMONSTRATIONS.md). Historical walkthrough 47-clock/5-stall captures describe the earlier echo implementation, not this run.

![VCD-measured retired instructions and active cycles for multiply and popcount](docs/assets/results/processor-performance.svg)

**Figure 18 — Measured multiply and popcount performance.** Multiply: 51 retired, 153 active clocks, CPI 3.00, LED `5B`; popcount: 44 retired, 132 clocks, CPI 3.00, LED `06`. Reset/drain are excluded; LEDs are simulated architectural outputs, not board measurements. **Source:** [multiply VCD](docs/evidence/final-session/waves/tb_dsd8_top_multiply.vcd.gz), [popcount VCD](docs/evidence/final-session/waves/tb_dsd8_top_popcount.vcd.gz), [programs](sim/), [source hashes](docs/evidence/visual-evidence.json).

## 14. How to run

From the repository root, with Python **3.10+** and Icarus (`iverilog`, `vvp`) on PATH or in the supported bundled Windows distribution:

```powershell
python dashboard/server.py
```

Open the URL actually printed (default `http://127.0.0.1:8080/`; occupied ports advance). Compatibility commands: `python run_dashboard.py` or `python -m dashboard.server`. Use `--no-browser --port 8080` for a terminal-controlled server. Ctrl+C stops it.

```powershell
python scripts/run_all.py
python scripts/run_all.py --lint-only
python scripts/run_conformance.py
python scripts/run_spec_contracts.py --ci
python scripts/run_synthesis.py --check
python scripts/build_final_evidence.py --gate
python -m unittest discover -s dashboard/tests -v
node dashboard/tests/browser.mjs "C:\Program Files\Google\Chrome\Application\chrome.exe"
python scripts/verify_visual_evidence.py
```

GTKWave is needed for the launch button and GUI captures; Node 22+ and Chrome/Edge are needed for browser tests. View actual waveforms with `python scripts/run_wave.py tb_dsd8_top --asm ldi_add` or `python scripts/run_wave.py tb_pwm_demo`; add `--no-view` for simulation alone. [Document environment/build/validators](docs/DOCUMENTATION_BUILD.md).

### Static public site

```powershell
python scripts/build_public_site.py
node scripts/check_public_site.mjs
python -X utf8 -m http.server 8000 --directory build/public-site
```

The site is generated from the editable `site/` sources plus allowlisted report, dashboard, evidence and source assets into `build/public-site/`. It is base-path aware for `/dsd8-TriSync-DSD/` and `/`, and links the rewritten engineering report at `report.html`. The [fork-guarded Pages workflow](.github/workflows/pages.yml) builds only on `Abdul-Wasia/dsd8-TriSync-DSD` `main` or manual dispatch; it has not been run or deployed.

## 15. Reports and documentation

| Review need | Artifact |
| --- | --- |
| Expanded final report | [41-page PDF](docs/reports/TrySync_Engineering_Report.pdf), [20-chapter editable source](doc/ENGINEERING_REPORT.md), [browser edition](docs/engineering.html) |
| PDF audit | [Page counts, bounds, source/PDF hashes and bookmarks](docs/reports/engineering-validation.json) |
| Figure register | [37 sourced report figures](docs/FINAL_FIGURE_INVENTORY.md) |
| Professor feedback | [Requirement-by-requirement compliance and remaining limitations](docs/PROFESSOR_FEEDBACK_COMPLIANCE.md) |
| Final live/visual verification | [Review results and reproduction](docs/FINAL_VISUAL_VERIFICATION.md) |
| Original focused deliverables | [Design](doc/DESIGN_REPORT.md) / [8-page PDF](docs/reports/TrySync_Design_Report.pdf); [Verification](doc/VERIFICATION_REPORT.md) / [5-page PDF](docs/reports/TrySync_Verification_Report.pdf) |
| Assessment and delivery | [Compliance matrix](docs/FINAL_SPEC_COMPLIANCE_MATRIX.md), [handoff](docs/FINAL_HANDOFF.md), [video status](docs/VIDEO.md), [publication and static-site status](docs/PUBLICATION.md) |
| Viva | [31-slide repository presentation](docs/assets/presentation/TriSync_DSD8_Final_Viva.pptx), [speaking notes](docs/FINAL_PRESENTATION_NOTES.md), [individual preparation](docs/viva/SYSTEM_ANSWERS.md) |
| Presentation alignment | The matching PowerPoint for the separately supplied 34-slide speaking script was not found; slide-by-slide parity remains pending. |

Repository map: `rtl/` hardware; `tb/` benches; `sim/` programs/images/traces; `tests/` public/partner cases; `dashboard/` local UI/service/tests/screenshots; `scripts/` reproducible tools; `doc/` editable reports; `docs/` offline site and evidence.

## 16. Limitations and conclusion

The project provides bounded digital simulation, source-backed waveforms and generic netlist behavior. It has no evidenced physical FPGA/PCB test, pin constraints, vendor timing closure, power result or private-grader score. The demonstration still needs independent technical-content review. C26 self-loop interpretation, RAM reset-interface wording and serial-shell expectations need instructor clarification.

The CPU remains serialized; events are polled; UART RX has one unread-byte slot; PWM updates are non-atomic. Proposed FIFO, shadow registers, pipeline or CPU IRQ work is not implemented. Team sign-offs, IDs, video review and defence completion require genuine human input.

The engineering result is an inspectable chain from source/HEX to clock edge, state and output. Volatile-input, random-bin and synthesized-ROM failures demonstrate why that chain needs independent checks. All final review changes remain local; no push, merge or PR is part of this verification.
