# TrySync DSD-8 · processor engineering lab

**Muhammad Zuhaib · Farooq Ahmed · Abdul Wasia**

An 8-bit Harvard CPU executes a frozen 16-opcode ISA and configures two complementary PWM channels through ordinary `IN` and `OUT`. In the extended system a program also polls a timer, reports the event on the LEDs and clears it. The verification interface exposes each retired instruction, its writes and its flags.

**Start with the [engineering report](docs/index.html)** (open the file locally for the rendered site). It works offline, including the diagrams and measurements. The [audit and delivery matrix](docs/IMPLEMENTATION_AUDIT.md), [test report](TESTING_REPORT.md), [team record](docs/TEAM.md) and [video storyboard](docs/VIDEO.md) are readable directly on GitHub. A recorded video is pending.

**Final audit · 3 December:** [requirement/status/evidence matrix](docs/FINAL_PROJECT_AUDIT.md) · [every-clock engineering notebook](docs/cycles.html) · [architecture and worked examples](docs/CLOCK_LEVEL_ENGINEERING.md) · [nine-group comparison](docs/GROUP_COMPARISON.md). The requested audio is absent from this checkout; [no transcript is claimed](docs/PROFESSOR_AUDIO_REQUIREMENTS.md). The instructor's default `main` still lacks key source/evidence additions: [full-project publication status](docs/PUBLICATION.md).

![Actual RTL timing: two PWM channels driven by independent periods and blanking counters](docs/assets/waveforms/pwm.svg)

*Icarus capture, unit demo.* B requests a high side for 5 of 12 clocks. With 2 clocks of dead-time at each switch, only **3** are high-side active, **5** low-side active and **4** both-off. [GTKWave screenshot](docs/assets/waveforms/pwm-gtkw.png) · [original VCD, gzip](docs/assets/waveforms/tb_pwm_demo.vcd.gz).

## What is measured

| Evidence | Result |
|---|---|
| Regression and syntax | **58/58**: 18 self-checking benches + 40 repository golden traces; two extra sample pipelines duplicate T36/T37; Icarus syntax PASS. [Machine results](docs/evidence/results.json) · [console](docs/evidence/regression.log) |
| CPU execution | [ASM → HEX → fetch → writeback](docs/execution.html); 14 retirements, 47 execution clocks, 5 stall clocks in the walkthrough. The stored `05` is read back from RAM and the echo port and displayed on LEDs. |
| Profile comparison | Multiply: 153 clocks / 51 instructions = 3.00 CPI. Delayed echo T34: 14 / 4 = 3.50. [Six-program dataset](docs/evidence/performance.json), including image words and distinct RAM addresses touched. |
| Timer/event integration | A/B 16-bit timers, gated sticky events and fixed-priority source selection at `50–5F`. The smoke program polls `58`: `00` at 1845 ns, `11` at 1965 ns; LEDs become `A5`. No CPU IRQ or automatic vector entry. |
| CPU-programmed PWM | Ports `60–6A`, two independent 16-bit periods/duties and 8-bit dead-times. [Actual writes and readbacks](docs/evidence/smoke-io.tsv); [programmed vs actual width](docs/evidence/pwm.json). Logic signals only. |
| Period-255 PWM sweep | Duties 0/64/128/191/255 are measured over full RTL periods with zero dead-time. The zero-duty case holds both pins low. [Counts and VCD-derived views](docs/evidence/pwm-duty-sweep.json). |
| CMP/BNE loop example | Supplementary eight-word program retires 16 instructions and matches the course reference trace. Final state: R1=00, R2=03. It is not counted as an extra baseline case. [Source](sim/compare_loop.asm) · [RTL trace](docs/evidence/compare_loop.trace). |
| Exact standalone LDI/ADD | `1205 1403 4650 F000`: 12 clocks / 4 retirements; R3=08 and ZNCV=0000 at 115 ns. [Real waveform](docs/assets/waveforms/viva-add.svg) · [every-edge data](docs/evidence/clock-level.json). |
| Autonomous PWM during timer software | One integrated capture: 52 edges, 17 retirements, no PWM writes; A/B periods 160/240 ns and dead-time 1/2 clocks. [Combined waveform](docs/assets/waveforms/concurrent-pwm.svg). |
| Genuine external module bench | Public HAQ flags bench: five directed + 3000 random cycles PASS against our RTL, separately counted. [Pinned source and actual result](docs/evidence/partner-haq-flags.json). |
| Generic synthesis | Four Yosys tops; core 5713 generic cells/2169 FF bits; full extended system 8561/2420; zero inferred latches. **45 separate netlist checks pass**. [Counts, actual netlists, diagrams, ROM fix and retained failures](docs/SYNTHESIS.md). |

### Architecture and limits

`dsd8_top` = ROM + CPU (PC, IR/decoder, FSM, RF, ALU, flags, RAM) + standard I/O. `dsd8_interrupt_top` adds timer/event and PWM to that system. [Module atlas](docs/modules.html) covers all fourteen RTL files and separately details the fifteenth module definition, `pwm_channel`. The 9-bit PC addresses 512 × 16 words; data memory is 256 × 8 bytes. Instructions commit in order. HLT retires once. I/O requests may wait; IN is sampled on the accepting edge, not the following writeback cycle.

* The baseline bus implements switches/buttons `00/01`, latched LEDs/display bits `02/10/11` and deterministic echo `40`. No serial UART, standard `30/31` timer or scanned hex driver is connected. Local T40 is **not** a scripted UART echo test. `sim/peripherals.v` is a separate simulation model.
* The original professor’s [specification](DSD8-Processor-Project-Specification.pdf) and kickoff are retained. The repository’s 40 cases are not independent evidence of passing a private grading suite.
* Generic synthesis/netlist simulation is demonstrated, with actual generic primitive counts. No target-board mapping, pin constraints, FPGA utilization/timing closure or PCB build is demonstrated. [Synthesis evidence](docs/SYNTHESIS.md) · [Physical proposal](docs/index.html#physical). No neural-network workload or accelerator is implemented.

## Reproduce from the repository root

Python **3.10+**, Icarus Verilog (`iverilog` and `vvp`); optional GTKWave for live inspection and Make for aliases. Fresh clones do **not** include the Windows executables. Install Icarus on PATH or use a local Windows distribution at `tools/iverilog/app/bin/`. In the verified Windows workspace the runner uses a temporary drive alias for paths containing spaces. No Python packages are needed for the regression, VCD parser or static site build.

```powershell
python scripts/run_all.py
python scripts/run_all.py --lint-only
python scripts/run_wave.py tb_pwm_demo --no-view
python scripts/run_wave.py tb_pwm_duty_sweep --no-view
python scripts/run_wave.py tb_dsd8_interrupt_top --no-view
python scripts/run_wave.py tb_dsd8 --test T36 --no-view
```

`make all`, `make test`, `make conformance`, `make lint` and `make wave TB=tb_alu` remain available. Omit `--no-view` to launch GTKWave. Raw local dumps and matched signal layouts appear under `sim/waves/`; the portable submission keeps losslessly compressed originals and screenshots in `docs/assets/waveforms/`.

```powershell
python scripts/build_evidence.py      # fresh regression, course-model diff, capture and measure
python scripts/build_clock_evidence.py # exact teaching runs, every-edge tables, concurrent PWM proof
python scripts/render_report.py       # rebuild the static data-driven report pages
python scripts/validate_report.py     # validate links, renders, measurements and case ledger
```

Optional generic synthesis uses Yosys/Icarus: `python scripts/run_synthesis.py --yosys yowasp-yosys`. The portable submission is checked offline with `python scripts/run_synthesis.py --check`; see [tool setup, exact flow and scope](docs/SYNTHESIS.md). The 45 netlist checks are separate executions, not 45 new independent RTL coverage cases.

For optional **Windows GUI** recapture (interactive desktop + Pillow ≥11.2.1), run `python scripts/capture_gtkw.py fetch transfer configure timers pwm` after the build and before validation if source dumps have changed. The [manifest](docs/assets/waveforms/manifest.json) gives a single reproduction command per dump. [Partner bench testing](docs/CROSS_TEAM.md) is separate from the local regression; reproduce the pinned HAQ test with `python scripts/run_partner.py tests/partner/haq_flags.v --top tb_flags_reg`. A reciprocal partner design review remains pending.

## Final viva materials

- [Editable 16:9 presentation](docs/assets/presentation/TriSync_DSD8_Final_Viva.pptx) — 28 main slides plus 3 technical backup slides, with speaker notes embedded on every slide.
- [Slide-by-slide speaking notes](docs/FINAL_PRESENTATION_NOTES.md) and [final assessment checklist](docs/FINAL_SUBMISSION_CHECKLIST.md).
- Rebuild the deck with `python scripts/build_viva_presentation.py`; deck generation requires `python-pptx` and Pillow. These optional packages are not needed for the RTL regression.
- The video is **prepared but not recorded**. The report's tested GitHub Pages URL currently returns HTTP 404; the local static site is not claimed to be live.

## Repository map

* `rtl/`, `tb/` — hardware and benches. `tb_dsd8` is the existing golden-trace harness; `tb_dsd8_top` tests the real baseline ROM/wrapper and counts only active execution edges.
* `sim/` — multiply, popcount, bubblesort, walkthrough, compare_loop and interrupt_smoke; `sim/tests/` holds the forty stored ASM/HEX/trace sets. `tests/conformance/` holds the two public samples.
* `tools/dsd8asm.py`, `tools/dsd8sim.py` — starter assembler and instruction-level reference. Root scripts are project variants; `python dsd8asm.py sim/walkthrough.asm -o build/walkthrough.hex -v` emits a padded image and listing after the build directory exists.
* `docs/` — current engineering report, data, diagrams and captures. `doc/interrupt_addon.md` — register reference. [Bug history](docs/BUG_HISTORY.md) ties failures to fixes and tests.
* [Standalone browser simulator](DSD8_Interactive_Processor_Simulator.html) and `web/` — interactive teaching models. Use Icarus for measured waveforms and CPI.
