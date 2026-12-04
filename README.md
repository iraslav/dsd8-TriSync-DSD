# TrySync DSD-8 · processor engineering lab

**Digital System Design**

**Sukkur IBA University**

**Group members:**

- Muhammad Zuhaib
- Farooq Ahmed
- Abdul Wasia

An 8-bit Harvard CPU executes a frozen 16-opcode ISA and configures two complementary PWM channels through ordinary `IN` and `OUT`. In the extended system a program also polls a timer, reports the event on the LEDs and clears it. The verification interface exposes each retired instruction, its writes and its flags.

**Start with the [engineering report](docs/index.html)** (download/clone and open locally for the rendered site). It works offline, including diagrams and measurements. The [audit and delivery matrix](docs/IMPLEMENTATION_AUDIT.md), [test report](TESTING_REPORT.md), [team record](docs/TEAM.md) and [7:30 video storyboard](docs/VIDEO.md) are readable directly on GitHub. A recorded video is pending.

**Final submission · 3 December:** [publication and instructor review](docs/PUBLICATION.md) · [student sign-off and recording handoff](docs/FINAL_HANDOFF.md) · [requirement/status/evidence matrix](docs/FINAL_PROJECT_AUDIT.md) · [every-clock engineering notebook](docs/cycles.html) · [nine-group comparison](docs/GROUP_COMPARISON.md). The requested audio is absent; [no transcript is claimed](docs/PROFESSOR_AUDIO_REQUIREMENTS.md).

The final submission reconciled the instructor's faculty README commits with the full engineering branch through a normal merge. The [faculty README is retained in full as a historical reference](docs/reference/FACULTY_README_2026-12-03.md). Current source and evidence links below resolve inside this checkout.

**Merged into `main`:** [Instructor PR #2](https://github.com/iraslav/dsd8-TriSync-DSD/pull/2) merged the complete submission from `submission/final-trysync-dsd8-2026-12-03` on 3 December 2026 (merge commit `a1e7fb9`).

**4 December compliance update:** [PR #3](https://github.com/iraslav/dsd8-TriSync-DSD/pull/3) is also merged. Start with the [original-specification compliance matrix](docs/FINAL_SPEC_COMPLIANCE_MATRIX.md) and [current engineering results](docs/compliance.html). The [8-page Design Report](docs/reports/TrySync_Design_Report.pdf) and [5-page Verification Report](docs/reports/TrySync_Verification_Report.pdf) have editable [design](doc/DESIGN_REPORT.md) and [verification](doc/VERIFICATION_REPORT.md) sources. [Standard I/O](docs/STANDARD_IO.md), [generated public conformance report](docs/CONFORMANCE_REPORT.md), [two T6 demonstrations](docs/DEMONSTRATIONS.md) and [individual viva preparation](docs/viva/SYSTEM_ANSWERS.md) complete the technical package; the matrix retains genuine interface ambiguities and human/private-grader blockers.

**Compliance publication:** [PR #4](https://github.com/iraslav/dsd8-TriSync-DSD/pull/4) is open against instructor `main`; its initial branch and PR regression checks passed. See the [publication record](docs/PUBLICATION.md) for the actual review/merge status and remaining human tasks.

## Instructor inspection map

| Required item | Actual committed source/evidence |
| --- | --- |
| PWM RTL | [Controller and channel implementation](rtl/pwm_controller.v)<br>[extended top](rtl/dsd8_interrupt_top.v)<br>[self-checking bench](tb/tb_pwm_controller.v) |
| CPU architecture and schematics | [CPU RTL](rtl/dsd8_cpu.v)<br>[datapath](docs/assets/datapath.svg)<br>[FSM](docs/assets/fsm.svg)<br>[peripheral schematic](docs/assets/peripherals.svg)<br>[module atlas](docs/modules.html) |
| Real instruction waveforms | [Execution notebook](docs/execution.html)<br>[exact LDI/ADD](docs/assets/waveforms/viva-add.svg)<br>[CMP/BNE](docs/assets/waveforms/branch_loop.svg)<br>[every-clock ledger](docs/evidence/clock-cycles.md) |
| GTKWave captures and original dumps | [Five screenshot records](docs/assets/waveforms/screenshots.json)<br>[PWM capture](docs/assets/waveforms/pwm-gtkw.png)<br>[compressed VCD](docs/assets/waveforms/tb_pwm_demo.vcd.gz)<br>[capture manifest](docs/assets/waveforms/manifest.json) |
| Generic synthesis diagrams/reports | [Synthesis report](docs/SYNTHESIS.md)<br>[CPU hierarchy](docs/assets/synthesis/dsd8_cpu.svg)<br>[extended hierarchy](docs/assets/synthesis/dsd8_interrupt_top.svg)<br>[actual netlist/stat/log manifest](docs/evidence/synthesis/summary.json) |
| Post-synthesis verification | [40 netlist traces](docs/evidence/synthesis/gate-traces.zip)<br>[system-netlist VCD](docs/evidence/synthesis/system-gate.vcd.gz)<br>[measured outputs](docs/assets/synthesis/system-gate.svg)<br>46 checks in the synthesis manifest, including public-pin serial Hi! |
| Testbench results | [Current 62-case results](docs/evidence/spec/current.json)<br>[current console](docs/evidence/spec/command-1.log)<br>[historical 58-case results](docs/evidence/results.json)<br>[historical console](docs/evidence/regression.log)<br>[test report](TESTING_REPORT.md)<br>[benches](tb/README.md) |
| CPI tables | [Six-program data](docs/evidence/performance.json)<br>[results dashboard](docs/results.html)<br>table below |
| Engineering website | [Offline site](docs/index.html)<br>[execution](docs/execution.html)<br>[clock tables](docs/cycles.html)<br>[handoff](docs/handoff.html)<br>all assets retained locally |
| Final PowerPoint | [Editable 31-slide deck](docs/assets/presentation/TriSync_DSD8_Final_Viva.pptx)<br>[speaking notes](docs/FINAL_PRESENTATION_NOTES.md) |
| Complete README and human requirements | This README<br>[member record](docs/TEAM.md)<br>[final checklist](docs/FINAL_SUBMISSION_CHECKLIST.md)<br>[recording script](docs/VIDEO.md) |

![Actual RTL timing: two PWM channels driven by independent periods and blanking counters](docs/assets/waveforms/pwm.svg)

*Icarus capture, unit demo.* B requests a high side for 5 of 12 clocks. With 2 clocks of dead-time at each switch, only **3** are high-side active, **5** low-side active and **4** both-off. [GTKWave screenshot](docs/assets/waveforms/pwm-gtkw.png) · [original VCD, gzip](docs/assets/waveforms/tb_pwm_demo.vcd.gz).

## What is measured

| Evidence | Result |
| --- | --- |
| Regression and syntax | **62/62**: 22 self-checking benches + 40 unchanged repository golden traces; two extra sample pipelines duplicate T36/T37; Icarus syntax PASS. Forty additional public contract executions are reported separately and overlap baseline coverage.<br>[Current results](docs/evidence/spec/current.json) · [console](docs/evidence/spec/command-1.log) · [public contracts](docs/CONFORMANCE_REPORT.md) |
| CPU execution | [ASM → HEX → fetch → writeback](docs/execution.html)<br>14 retirements, 45 execution clocks, 3 stall clocks in the current walkthrough. The stored `05` is read back from RAM and the echo port and displayed on LEDs. The earlier 47-clock/5-stall capture remains dated history. |
| Timer/event integration | A/B 16-bit timers, gated sticky events and fixed-priority source selection at `50–5F`.<br>The smoke program polls `58`: `00` at 1845 ns, `11` at 1965 ns; LEDs become `A5`.<br>No CPU IRQ or automatic vector entry. |
| CPU-programmed PWM | Ports `60–6A`, two independent 16-bit periods/duties and 8-bit dead-times. Logic signals only.<br>[Actual writes and readbacks](docs/evidence/smoke-io.tsv) · [programmed vs actual width](docs/evidence/pwm.json) |
| Period-255 PWM sweep | Duties 0/64/128/191/255 are measured over full RTL periods with zero dead-time. The zero-duty case holds both pins low.<br>[Counts and VCD-derived views](docs/evidence/pwm-duty-sweep.json) |
| CMP/BNE loop example | Supplementary eight-word program retires 16 instructions and matches the course reference trace. Final state: R1=00, R2=03.<br>[Source](sim/compare_loop.asm) · [RTL trace](docs/evidence/compare_loop.trace) |
| Exact standalone LDI/ADD | `1205 1403 4650 F000`: 12 clocks / 4 retirements; R3=08 and ZNCV=0000 at 115 ns.<br>[Real waveform](docs/assets/waveforms/viva-add.svg) · [every-edge data](docs/evidence/clock-level.json) |
| Autonomous PWM during timer software | One integrated capture: 52 edges, 17 retirements, no PWM writes; A/B periods 160/240 ns and dead-time 1/2 clocks.<br>[Combined waveform](docs/assets/waveforms/concurrent-pwm.svg) |
| Genuine external module bench | Public HAQ flags bench: five directed + 3000 random cycles PASS against our RTL, separately counted.<br>[Pinned source and actual result](docs/evidence/partner-haq-flags.json) |
| Generic synthesis | Seven Yosys tops; core 5713 generic cells/2169 FF bits; full extended system now 9101/2499 (previously 8561/2420); zero inferred latches.<br>**46 separate netlist checks pass**.<br>[Counts, actual netlists, diagrams, ROM fix and retained failures](docs/SYNTHESIS.md) |

## Architecture and logical schematics

![Source-derived CPU datapath](docs/assets/datapath.svg)

`dsd8_top` = ROM + CPU (PC, IR/decoder, FSM, RF, ALU, flags, RAM) + standard I/O. `dsd8_interrupt_top` adds timer/event and PWM. The original [module atlas](docs/modules.html) details fourteen files plus `pwm_channel`; the compliance update adds `uart` and the serial-capable `dsd8_uart_top` (sixteen RTL files, seventeen module definitions).

| Property | Implemented value |
| --- | --- |
| Program/data widths | 16-bit instruction, 8-bit datapath |
| Program counter / ROM | 9 bits / 512 × 16 words |
| Register file / RAM | Eight writable byte registers / 256 × 8 bytes |
| Flags / controller | Z/N/C/V; FETCH → EXECUTE → WRITEBACK, IO_WAIT, HALTED |
| I/O | 8-bit port address and data; ready handshake; IN sampled on the accepting edge |
| Reset / commit | Active-low synchronous reset; in-order commit; HLT retires once |

The PC selects ROM, FETCH captures IR, the decoder selects operands, the ALU/RAM/I/O supplies the result, and WRITEBACK commits architectural state. [FSM schematic](docs/assets/fsm.svg) · [extended peripheral schematic](docs/assets/peripherals.svg) · [worked clock-level examples](docs/CLOCK_LEVEL_ENGINEERING.md).

The baseline bus implements switches/buttons `00/01`, LEDs `02`, hexadecimal display `10/11`, UART registers `20–22`, standard timer `30/31` and variable pre-acknowledgment echo `40`. The frozen original top has no UART pins and holds RX idle; `dsd8_uart_top` supplies real serial pins and a verified `Hi!` echo. Legacy local T40 is still not a scripted UART test; the new public C40 and serial bench provide that evidence. `sim/peripherals.v` remains an unchanged simulation reference. See the [complete I/O contract and interface qualifications](docs/STANDARD_IO.md).

## PWM programming and timing

PWM uses ordinary `OUT`: `1010` loads R0 with 16, `E161` writes A's period low byte; `1C03` loads R6 with 3 and `ED60` enables both channels. The [smoke program](sim/interrupt_smoke.asm) configures A P16/D6/T1 and B P24/D9/T2 and reads the settings back into RAM `F0–FA`.

| Ports | Register |
| --- | --- |
| `60` | A/B enables in bits 0/1 |
| `61–62`, `63–64`, `65` | A period, duty, dead-time |
| `66–67`, `68–69`, `6A` | B period, duty, dead-time |

For period P > 0, frequency is `f_CLK/P`. With zero dead-time and `0<D<P`, high fraction is `D/P`. For steady state `T<min(D,P−D)`, high width is `D−T`, low width is `P−D−T`, and total both-off time is `2T`. D=0 holds both outputs low. The period-255 sweep measures high counts **0, 64, 128, 191, 255**, respectively. The separate timer occupies `50–5F`; software polls `58` and clears flags through `59`. [Register reference](doc/interrupt_addon.md).

## Performance and CPI

**CPI = active execution clocks / retired instructions.** Reset/drain edges are excluded, stalls and retiring HLT included. These are RTL measurements.

| Program | Instructions | Clocks | Stalls | CPI |
| --- | ---: | ---: | ---: | ---: |
| Multiply | 51 | 153 | 0 | 3.000 |
| Popcount | 44 | 132 | 0 | 3.000 |
| Bubble sort | 478 | 1434 | 0 | 3.000 |
| Walkthrough | 14 | 45 | 3 | 3.214 |
| Delayed echo T34 | 4 | 15 | 3 | 3.750 |
| PWM/timer smoke | 75 | 225 | 0 | 3.000 |

[Current six-program dataset](docs/evidence/spec/current.json) includes image words and distinct RAM addresses touched. The [original dataset](docs/evidence/performance.json) preserves pre-correction echo measurements as history. Multi-cycle throughput, delayed I/O and software polling are current bottlenecks. Pipelining, buffered PWM updates and hardware IRQ are future proposals.

## Reproduce from the repository root

Python **3.10+**, Icarus Verilog (`iverilog` and `vvp`); optional GTKWave for live inspection and Make for aliases. Install Icarus on PATH or use a local Windows distribution at `tools/iverilog/app/bin/`. In the verified Windows workspace the runner uses a temporary drive alias for paths containing spaces. No Python packages are needed for regression, VCD parsing or the static site build. Tool executables are not tracked.

```powershell
python scripts/run_all.py
python scripts/run_all.py --lint-only
python scripts/run_conformance.py
python scripts/run_spec_contracts.py --ci
python scripts/run_partner.py tests/partner/haq_flags.v --top tb_flags_reg
python scripts/validate_report.py
python scripts/run_synthesis.py --check
python scripts/run_wave.py tb_pwm_demo --no-view
python scripts/run_wave.py tb_pwm_duty_sweep --no-view
python scripts/run_wave.py tb_dsd8_interrupt_top --no-view
python scripts/run_wave.py tb_dsd8 --test T36 --no-view
```

`make all`, `make test`, `make conformance`, `make lint` and `make wave TB=tb_alu` remain available. Omit `--no-view` to launch GTKWave. Local dumps and signal layouts appear under `sim/waves/`; the submission retains losslessly compressed originals and screenshots under `docs/assets/waveforms/`.

Current compliance recapture commands (the original 3-Dec notebook remains dated evidence):

```powershell
python scripts/build_spec_evidence.py
python scripts/build_spec_evidence.py --check
python scripts/render_compliance.py
python scripts/render_report.py
```

Optional synthesis: `python scripts/run_synthesis.py --yosys yowasp-yosys`; [tool setup and exact flow](docs/SYNTHESIS.md). The 46 netlist checks are separate executions, not additional independent RTL cases. Optional report generation uses `python scripts/build_academic_reports.py` with ReportLab 4.4.9 and PyMuPDF 1.26.7. Original Windows GUI screenshots remain authentic dated captures; recapture requires an interactive desktop and Pillow ≥11.2.1: `python scripts/capture_gtkw.py fetch transfer configure timers pwm`. The [original manifest](docs/assets/waveforms/manifest.json) supplies historical reproduction commands.

## Team, process and lessons

[Team record](docs/TEAM.md) retains dated Git milestones and each member's pending contribution/reflection statement. Speaking order is separate from design ownership. The [report timeline](docs/index.html#team) distinguishes actual deliveries from proposed scheduling.

Implementation progressed from fixed ISA/interfaces through module benches, CPU trace comparison, I/O handshake corrections, timer/PWM integration, measured evidence and generic synthesis. The [bug history](docs/BUG_HISTORY.md) records accepted-read timing, idle-ready qualification, random-stimulus coverage and duplicate-count fixes. [Synthesis](docs/SYNTHESIS.md) retains both ROM failures and the corrected passing netlist run. [Cross-team evidence](docs/CROSS_TEAM.md) and the [nine-group comparison](docs/GROUP_COMPARISON.md) are included.

The key lessons are to inspect accepting/committing clock edges, measure peripheral control and output together, check random coverage bins, avoid counting duplicate cases, and compare synthesized behavior with RTL. The 40 local traces do not establish a private-grader score. Generic resources/netlist simulation do not establish FPGA timing or physical operation. No target-board mapping, pin constraints, FPGA utilization/timing closure, PCB build, analog PWM measurement or neural-network accelerator is claimed.

## Final viva materials and remaining delivery

- [Editable 16:9 presentation](docs/assets/presentation/TriSync_DSD8_Final_Viva.pptx): 28 main slides + 3 technical backup slides, notes on every slide.
- [Slide-by-slide notes](docs/FINAL_PRESENTATION_NOTES.md), [final assessment checklist](docs/FINAL_SUBMISSION_CHECKLIST.md), [member/recording handoff](docs/FINAL_HANDOFF.md).
- [7:30 demonstration](docs/VIDEO.md): prepared, not recorded. Members must confirm their contributions, record/review/upload the video and test viewing permissions.
- Reciprocal partner review and instructor private-grader confirmation remain open. Supply the missing audio/e-learning announcement and confirm any physical-board requirement.
- The static engineering website is included in Git. Live GitHub Pages hosting is not confirmed; repository review and offline rendering remain available. See the [publication record](docs/PUBLICATION.md) for the submission's publication history; the completed PR #2 merge is recorded above.

## Repository map and references

* `rtl/`, `tb/`: hardware and benches. `tb_dsd8` is the golden-trace harness; `tb_dsd8_top` tests the real baseline ROM/wrapper.
* `sim/`: multiply, popcount, bubblesort, walkthrough, compare_loop and interrupt_smoke; `sim/tests/`: forty ASM/HEX/trace sets. `tests/conformance/`: two public samples.
* `tools/dsd8asm.py`, `tools/dsd8sim.py`: starter assembler/reference. Root scripts are project variants; `python dsd8asm.py sim/walkthrough.asm -o build/walkthrough.hex -v` emits a padded image/listing after `build/` exists.
* `docs/`: engineering website, data, schematics, captures and presentation. `doc/interrupt_addon.md`: timer register reference.
* [Standalone browser simulator](DSD8_Interactive_Processor_Simulator.html) and `web/`: interactive teaching models; Icarus supplies measured waveforms/CPI.
* [Original course specification](DSD8-Processor-Project-Specification.pdf), [kickoff](DSD-8%20Processor%20Project%20Kickoff.pdf), [detailed ISA reference](final.md), [PWM defence guide](docs/reference/PWM_TECHNICAL_DEFENCE_GUIDE.md).
