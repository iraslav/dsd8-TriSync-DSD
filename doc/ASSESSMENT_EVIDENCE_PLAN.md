# Faculty Assessment Evidence Plan — TrySync DSD-8

> Archived pre-audit planning document (`49641cc`). For the as-run tests, actual waveforms, measured CPI, confirmed Git attributions and remaining tasks see the [delivery matrix](../docs/IMPLEMENTATION_AUDIT.md#delivery-matrix).

**Purpose:** Turn existing verified RTL into a credible public-facing engineering report. This is a task and evidence tracker, not a claim that missing work has been completed.

## Rubric checklist

| Faculty requirement | Available now | To complete / evidence required |
|---|---|---|
| Introduction | README + RTL | Concise project motivation, scope, one clear use case |
| Group and individual roles | Names: Muhammad Zuhaib, Farooq Ahmed, Abdul Wasia | Each person must write true modules owned, commits, tests, and review duties; no guessed roles |
| Gantt chart | Git milestone dates listed below | Actual dated planning/schedule, planned vs completed, blockers, responsible person |
| Tool choices | Icarus 12, GTKWave, Python, GNU Make documented | Team members explain own editor/simulator selection and reasons; do not claim ModelSim/EDA Playground unless used |
| Architecture diagram | README Mermaid; docs HTML logical schematic | Annotate key data/control widths and attach a trace showing execution |
| ISA + HEX + firmware | sim/*.asm and *.hex; Python assembler | Show at least one instruction from assembly through 16-bit hex to RTL writeback |
| Module-by-module evolution | RTL + testbenches exist | Capture individual waveforms; explain signal behavior, test stimuli and expected results |
| Add-ons | Timer polling (`0x50–0x5F`), PWM (`0x60–0x6A`) | Show port-by-port writes/reads and A/B dead-time waveforms from actual VCD |
| Debug/bug log | Testing report mentions real historical fixes | Add before/after code/console screenshots and link the exact fixing commits |
| Own testbench performance | Report says 14 unit/integration, 40 conformance passed | Run again on the submission machine and attach console log + VCD screenshots |
| Cross-team testbench | Not verified | Get another group’s compatible TB with permission; record compatibility/actual results; do not invent |
| Performance and bottlenecks | 3 nominal states per ready instruction; IO_WAIT on stalls | Measure clock cycles, retired instructions and CPI from actual runs; compare several program cases |
| Schematic / PCB / physical build | Logical schematic only | Label FPGA pin mapping, constraints and photos **only if actually implemented**; PCB design not a prerequisite for a Verilog-only simulator |
| 5–10 minute recorded demo | Not available in this repository | Record real screen capture of architecture, RTL, test run, GTKWave, and PWM result; publish a link |
| References | Specification + HDL/verification references below | Record exact tutorial/source URL and section used by each teammate |
| Learning reflection | Not collected from each member | Each member writes 5–8 sentences on problems solved and what they learned |

## Team ownership: fill with evidence (DO NOT invent)

| Member | Actual work and source files | Commit/PR or test evidence | Reviewer / demonstration responsibility |
|---|---|---|---|
| Muhammad Zuhaib | **TO CONFIRM** | **TO CONFIRM** | **TO CONFIRM** |
| Farooq Ahmed | **TO CONFIRM** | **TO CONFIRM** | **TO CONFIRM** |
| Abdul Wasia | **TO CONFIRM** | **TO CONFIRM** | **TO CONFIRM** |

Suggested, **not historical**, way to divide final presentation tasks: one person shows ISA/datapath/FSM; one shows verification/bugs/performance; one shows timer/PWM/firmware/website. Attribute real contributions only after checking.

## Verified repository milestones (not a fabricated Gantt)

| Recorded event (UTC) | Link |
|---|---|
| 2026-10-20: initial file upload | [commit](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/commit/86b8c02ca8d1fc4ea6bd8494c4cab178c8af51a3) |
| 2026-10-27: processor and timer add-on upload | [commit](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/commit/a68441420530bb8a4af2146a9596272cb19d9da8) |
| 2026-11-03: verification runner fixes and report | [commit](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/commit/66f87898d570a6dea0448be3eaa4d40f26f4f8c1) |
| 2026-11-19: conformance case accounting | [commit](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/commit/c14e0898fe05516167fe13d4b6c72b03f5d46cf1) |
| 2026-12-01: PWM RTL, testbenches and guides | [commit](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/commit/073d18be7725d6a26b428fc2b02b7aad4416e020) |

### Proposed completion Gantt (adjust to real exam deadline)

| Workstream | Week 1 | Week 2 | Week 3 | Week 4 | Evidence of completion |
|---|---|---|---|---|---|
| Roles/tools/requirements | ███ | | | | Verified member entries |
| RTL diagrams and HEX walkthrough | ███ | █ | | | Annotated diagrams |
| Simulation waveform captures | | ███ | | | Timestamped PNGs, VCD commands |
| CPI, bug log, cross-team TB | | █ | ███ | | Logs and calculations |
| Website, video, viva rehearsal | | | █ | ███ | Website link and video link |

## How to capture genuine waveforms

Run from repository root (Windows PowerShell):

```powershell
python scripts/run_wave.py tb_pwm_demo --no-view
python scripts/run_wave.py tb_dsd8_interrupt_top --no-view
python scripts/run_wave.py tb_dsd8 --test T36 --no-view
```

Open the generated VCD with GTKWave and load the matching curated `.gtkw` save file under `sim/waves/`. Zoom in to show the relevant transition, then screen-capture. Each figure must include testbench, signal names, clock/time scale, exact values observed and explanatory caption. Avoid giant unreadable screenshots. Tracked `.gtkw` files are views; the `.vcd` waveforms are not stored in Git. Include modest `.png` captures and the command needed to regenerate them.

### Signals to capture

1. `tb_alu`: operand A/B, ALU opcode, result, Z/N/C/V flags.
2. `tb_dsd8` T36: clock, reset, PC, instruction, FSM, register write enable/write data, `retire`.
3. `tb_interrupt_controller`: Timer A count, status flag, enable, clear, selected source.
4. `tb_pwm_demo`: PWM A/B high/low, period, duty, phase count and dead-time gaps.
5. `tb_dsd8_interrupt_top`: CPU port `0x60–0x6A` writes, controller register changes, generated PWM and Timer A polling.

## Reproducible test evidence

```powershell
python scripts/run_all.py
python scripts/run_all.py --lint-only
```

2026-11-19 checked-in report recorded **54 unique PASS** = 14 module/integration benches + 40 baseline conformance programs. Two additional assembly-to-reference-to-RTL pipelines are **duplicates of baseline T36/T37**, so they are supplemental checks, not 2 unique cases. Copy a fresh terminal log from your own machine to `docs/assets/` before publication. Do not claim it has been re-run merely because documentation says it passed.

### Quantify CPI

The FSM in `rtl/control_unit.v` uses FETCH, EXECUTE, WRITEBACK for ready instructions, with IO_WAIT for stalled I/O. `tb/tb_dsd8.v` prints `Cycles` and `Instructions` at the end of a program. Record those numbers. Compute **CPI = retired CPU clock cycles / retired instructions**. State whether reset/HLT/drain cycles are included; for fair comparisons, use a dedicated counter gated between first FETCH and last retire. Never present a measured CPI unless run logs exist.

## Real fixes to demonstrate

- **ALU example simulator syntax:** function-result bit select required a local reg to compile with the recorded Icarus version; before/after in test history.
- **Windows path with spaces:** bundled Icarus launch path failed; temporary drive mapping/workaround documented in the test runner.
- **Conformance count:** T36/T37 were duplicated by two sample pipeline tests, corrected to 54 *unique* cases with 2 supplemental checks.
- **Timer documentation mismatch:** early docs described automatic vectoring; actual hardware is software-polling; corrected documentation clarifies this.

Each bug story should have: observation → cause → change → verification/test → commit link. If you cannot reproduce the original error, link the actual historical report and say that.

## Hardware vs physical scope

The repository contains a **digital RTL design** and simulation collateral. Logical schematics are appropriate. Any physical PCB layout, power electronics gate driver, overcurrent safety circuitry, FPGA pin constraints, photographs, or actual hardware measurements must be labelled NOT IMPLEMENTED until verified. PWM outputs are logic-level signals, not power driver outputs. Do not generate fake oscilloscope traces or FPGA screenshots.

## Demo video (5–10 minutes)

0:00 project/team and problem; 0:45 requirement/ISA/memory; 1:30 block diagram; 2:30 assembly-to-HEX-to-datapath; 3:45 timer polling and PWM; 5:00 real waveforms; 6:15 test results/CPI/bugs; 7:30 lessons, limitations, future steps. Record your screen using OBS Studio or built-in recording; show actual terminal + GTKWave and describe the values. The team has supplied a [video URL](https://youtu.be/VkzEDX9iVrg), now included in the README and web report; verify signed-out playback and technical content before treating it as a completed requirement.

## Suggested authoritative references (check against what you really used)

- Original [DSD-8 specification](../DSD8-Processor-Project-Specification.pdf) provided in this repository.
- [IEEE 1364-2005 Verilog](https://standards.ieee.org/standard/1364-2005.html).
- [Icarus Verilog documentation](https://steveicarus.github.io/iverilog/).
- [GTKWave documentation](https://gtkwave.sourceforge.net/).
- [GitHub Pages documentation](https://docs.github.com/en/pages).

Only claim personal use of a website, tutorial, or tool after the team confirms it.
