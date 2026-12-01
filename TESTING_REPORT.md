# DSD-8 Processor and PWM Verification Report

**Verification date:** 2026-11-19
**Project root:** `E:\University\BE-CSE Vll\DSD\Project DSD`
**Scope:** Baseline regression, Timer/Counter add-on, PWM unit and CPU
integration, sample assembly pipelines, RTL syntax check, and generated VCD
signal validation.

## 1. Result summary

| Category | PASS | FAIL | BLOCKED | Result |
|---|---:|---:|---:|---|
| Unit/integration benches | 14 | 0 | 0 | PASS |
| Baseline conformance cases T01–T40 | 40 | 0 | 0 | PASS |
| Unique test cases | 54 | 0 | 0 | PASS |
| Additional sample pipelines | 2 | 0 | 0 | PASS |
| RTL syntax lint | — | — | — | PASS |

Both sample pipelines are additional checks that match baseline T36/T37 by
machine image and golden trace. They are reported separately and are not
double-counted as unique cases. Overall master-runner result: **PASS**.

## 2. Environment and HDL mode

| Item | Observed value |
|---|---|
| Operating system | Windows |
| Python | 3.14.7 |
| GNU Make | 4.4.1 |
| Icarus Verilog | 12.0 development build, `s20150603-1539-g2693dd32b` |
| Simulator | Icarus `iverilog` compile and `vvp` runtime |
| Waveform viewer | Bundled GTKWave; VCDs and save files generated, GUI visual inspection incomplete |

The unit/integration runner and RTL syntax check use Icarus `-g2012`, selecting
its IEEE 1800-2012 language generation. The conformance runner uses `-g2005`,
selecting IEEE 1364-2005 mode. A successful Icarus compile is not a formal
language compliance certificate. The project lint target is an RTL syntax
check, not a separate style, synthesis, timing, or safety analysis.

The repository path contains spaces. `python scripts/run_all.py` handles the
bundled Windows Icarus launcher through the repository's temporary drive
mapping helper. No dependencies were installed.

## 3. Unit and integration testbenches

| Testbench | Result | Verified scope |
|---|---|---|
| `tb_alu.v` | PASS | Directed ALU operations and flags |
| `tb_alu_example.v` | PASS | ALU example results |
| `tb_alu_random.v` | PASS | 12,200 random/directed vectors with no mismatch |
| `tb_control_unit.v` | PASS | FSM states, decode, and branch control |
| `tb_data_memory.v` | PASS | Data-memory reset and access |
| `tb_dsd8_interrupt_top.v` | PASS | CPU configures PWM A/B, reads back registers, polls Timer A, updates LEDs, disables PWM, halts |
| `tb_flags_reg.v` | PASS | Flag update and hold behavior |
| `tb_instr_decoder.v` | PASS | Instruction field decoding |
| `tb_interrupt_controller.v` | PASS | Timer modes, flags, masking, priority, and software triggers |
| `tb_io_bus.v` | PASS | Baseline I/O decode and ready handshake |
| `tb_prog_counter.v` | PASS | Reset, increment, load, and wrap |
| `tb_pwm_controller.v` | PASS | PWM register map, exact timing, dead-time, boundaries, and live changes |
| `tb_pwm_demo.v` | PASS | Exact basic PWM and complementary dead-time demonstration |
| `tb_register_file.v` | PASS | Register reads and writes |

**Subtotal: 14 PASS, 0 FAIL, 0 BLOCKED.**

### PWM-specific checks

- Independent A and B register settings, phase counters, and outputs.
- Exact A and B period/duty sequences with zero dead-time.
- Exact A-channel waveform and B-channel `P12,D5,T2` phase placement:
  three high clocks, five low clocks, and four blank clocks per period.
- Complementary non-overlap and exact blank-cycle counts on both switching
  directions.
- Low-byte/high-byte readback for period and duty registers.
- Zero period, zero duty, duty equal to period, and duty greater than period.
- Small periods `P=1` and `P=2`, including exact `P=2,D=1` alternation.
- Maximum period `P=0xFFFF`: one `D=1` high-side sample per 65,535-clock
  period, checked across a complete counter wrap.
- Maximum duty `D=0xFFFF` and maximum dead-time `T=0xFF`.
- Long dead-time `T=3` against a two-clock high interval: no high pulse passes,
  low-side operation continues, and complementary outputs do not overlap.
- Live period update from 10 to 4 while the phase count is 6: phase returns to
  zero on the next channel clock instead of waiting for 16-bit overflow.
- Live duty update while enabled: exact clock on which the comparator change
  takes effect.
- Disable/re-enable, reset while PWM is active, and safe low outputs after
  reset/disable.

## 4. CPU-to-PWM integration

The program `sim/interrupt_smoke.asm` uses existing `LDI`, `OUT`, `IN`, and
`ST` instructions. It writes:

| Channel | Period | Duty count | Dead-time |
|---|---:|---:|---:|
| A | 16 clocks | 6 clocks | 1 clock |
| B | 24 clocks | 9 clocks | 2 clocks |

It enables both channels via `0x60`, reads ports `0x61`–`0x6A` and `0x60`
back with `IN`, stores the bytes in data memory `0xF0`–`0xFA`, runs the
Timer A polling example, writes the LED value `0xA5`, clears the timer flag,
disables both PWM channels, and halts.

`tb_dsd8_interrupt_top.v` confirms the readback bytes, both channels' high and
low activity, no simultaneous high complementary outputs, final disabled
outputs/enables, LED `0xA5`, and cleared Timer A flag. The assembly image was
reassembled and matched the 512-word `sim/interrupt_smoke.hex` exactly.

## 5. Baseline conformance and sample pipelines

All **T01–T40** baseline golden-trace comparisons passed. No baseline CPU
instructions, processor state, trace expectations, or golden image/trace files
were modified for the PWM work.

| Additional pipeline | Result | Duplicate of |
|---|---|---|
| `sample01_multiply.asm` | PASS | T36 image and trace |
| `sample02_popcount.asm` | PASS | T37 image and trace |

The pipelines still assemble, run the reference simulator, execute RTL, and
compare traces. Their duplication is determined from generated images and
golden traces, independently of DUT pass/fail.

## 6. Lint and commands

The full regression and its integrated lint passed:

```powershell
python scripts/run_all.py
```

The explicit standalone supported lint command also passed:

```powershell
python scripts/run_all.py --lint-only
```

Additional verification commands run:

```powershell
python scripts/run_all.py --unit-only
python dsd8asm.py sim\interrupt_smoke.asm -o sim\interrupt_smoke.hex -v
python scripts/run_wave.py tb_pwm_demo --no-view
python scripts/run_wave.py tb_dsd8_interrupt_top --no-view
python -m py_compile scripts\run_wave.py scripts\run_all.py scripts\run_unit_tests.py scripts\run_conformance.py
git diff --check
```

## 7. Timing reference and waveforms

For period `P > 0`, `phase_count` cycles `0..P-1`:

```text
T_pwm = P / f_clk
f_pwm = f_clk / P
requested high fraction (T=0, 0<D<P) = D / P
steady-state high width with dead-time T = D - T
steady-state low width with dead-time T = P - D - T
blank clocks per period = 2T
```

At an illustrative 1 MHz clock, demo A (`P16,D6,T1`) runs at 62.5 kHz with
5 high, 9 low, and 2 blank clocks. Demo B (`P24,D9,T2`) runs at about
41.67 kHz with 7 high, 13 low, and 4 blank clocks. When T equals or exceeds
either desired interval, that side's active pulse can be suppressed.

Generated waveform data and views:

| View | GTKWave save file | Source VCD |
|---|---|---|
| Basic PWM | `sim/waves/PWM_Basic.gtkw` | `sim/waves/tb_pwm_demo.vcd` |
| Complementary outputs/dead-time | `sim/waves/PWM_Complementary_Deadtime.gtkw` | `sim/waves/tb_pwm_demo.vcd` |
| Independent channels A and B | `sim/waves/PWM_Two_Channel.gtkw` | `sim/waves/tb_pwm_demo.vcd` |
| CPU I/O configuration path | `sim/waves/PWM_CPU_Configuration.gtkw` | `sim/waves/tb_dsd8_interrupt_top.vcd` |

The save-file signal paths were checked programmatically against their VCD
headers. The testbench assertions verify the expected timing and output
responses. **GTKWave GUI visual inspection was not completed**: during the
attempt, the viewer became inaccessible/off-screen. Open the listed VCD and
matching `.gtkw` save file manually to complete visual confirmation.

## 8. Scope, safety, and Git hygiene

- The original `dsd8_cpu.v`, `dsd8_top.v`, `io_bus.v`, and
  `interrupt_controller.v` were not changed during the PWM completion work.
  Baseline and Timer/Counter tests remain in the full passing regression.
- `rtl/dsd8_interrupt_top.v` provides the optional add-on address decode and
  peripheral integration. PWM register range `0x60`–`0x6A` is separate from
  Timer/Counter `0x50`–`0x5F`.
- Period and duty bytes are not atomic; configure while disabled where a
  transient byte value is unacceptable. Live changes are synchronous and can
  change pulse timing.
- Outputs are synchronous logic levels only. No fault input, asynchronous
  shutdown, gate-driver interlock, overcurrent protection, analog behavior,
  hardware timing closure, FPGA deployment, or physical inverter test is
  demonstrated.
- No baseline golden HEX or trace was changed. No paths are staged in Git.
  `build/`, `*.vcd`, `*.vvp`, and `tools/iverilog/` are ignored; curated
  `PWM_*.gtkw` files are small text deliverables.
