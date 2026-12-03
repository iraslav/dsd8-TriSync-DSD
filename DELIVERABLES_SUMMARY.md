# DSD-8 Project Deliverables Summary

**Verification date:** 2026-11-19

**Historical PWM milestone index.** Counts and GUI status below are for the previous run. The [current portfolio](docs/index.html), [published waves](docs/assets/waveforms/manifest.json) and [final delivery matrix](docs/IMPLEMENTATION_AUDIT.md#delivery-matrix) supersede this snapshot.
The original DSD-8 processor remains the baseline. Timer/Counter events and
PWM are separate optional peripherals connected through
`rtl/dsd8_interrupt_top.v`.

## Architecture and implementation

| Area | As-built behavior | Main files |
|---|---|---|
| Original processor | 8-bit CPU, 16-bit instruction path, standard I/O; no PWM-specific CPU or ISA changes | `rtl/dsd8_cpu.v`, `rtl/dsd8_top.v`, `rtl/io_bus.v` |
| Timer/Counter event add-on | Software-polled timer/event flags at ports `0x50`–`0x5F`; no automatic CPU interrupt entry or vectoring | `rtl/interrupt_controller.v` |
| Two-channel PWM add-on | Two independent complementary output pairs; 16-bit period/duty and 8-bit dead-time | `rtl/pwm_controller.v`, `rtl/dsd8_interrupt_top.v` |
| CPU demonstration | Configures A=`P16,D6,T1`, B=`P24,D9,T2`; reads PWM registers back, polls Timer A, updates LEDs, disables PWM, then halts | `sim/interrupt_smoke.asm`, `sim/interrupt_smoke.hex` |

The PWM register map is `0x60` enable bits; `0x61`–`0x62` A period;
`0x63`–`0x64` A duty; `0x65` A dead-time; `0x66`–`0x67` B period;
`0x68`–`0x69` B duty; and `0x6A` B dead-time. Multi-byte writes are separate
byte operations, not atomic shadow-register updates.

## Verification and waveform files

The final `python scripts/run_all.py` run reported:

| Category | PASS | FAIL | BLOCKED |
|---|---:|---:|---:|
| Unit/integration benches | 14 | 0 | 0 |
| Baseline conformance T01–T40 | 40 | 0 | 0 |
| Unique regression cases | 54 | 0 | 0 |
| Additional sample pipelines | 2 | 0 | 0 |
| RTL syntax lint | PASS | — | — |

Both sample pipelines are duplicates of T36/T37 by machine image and golden
trace and remain additional pipeline checks, not new unique test cases. The
standalone lint command `python scripts/run_all.py --lint-only` also passed.
See [TESTING_REPORT.md](./TESTING_REPORT.md) for individual benches,
edge-case coverage, environment, commands, and limitations.

Curated GTKWave save files:

- `sim/waves/PWM_Basic.gtkw`
- `sim/waves/PWM_Complementary_Deadtime.gtkw`
- `sim/waves/PWM_Two_Channel.gtkw`
- `sim/waves/PWM_CPU_Configuration.gtkw`

They select signals from the generated `tb_pwm_demo.vcd` and
`tb_dsd8_interrupt_top.vcd`. Selected paths were validated against the VCD
headers, and the associated benches assert timing, dead-time, register
readback, and output behavior. The GTKWave GUI itself was not visually
confirmed in this session.

## Technical documentation

- [README.md](./README.md) — project overview, register map, calculations,
  configuration, and test commands.
- [final.md](./final.md) — complete processor/add-on architecture and
  standards/design references.
- [doc/interrupt_addon.md](./doc/interrupt_addon.md) — Timer/Counter and PWM
  register and integration reference.
- [PWM_TECHNICAL_DEFENCE_GUIDE.md](./docs/reference/PWM_TECHNICAL_DEFENCE_GUIDE.md) — module
  and signal walkthrough, Verilog concepts, timing, viva questions, and
  research references.
- [DSD8_TECHNICAL_VIVA_GUIDE.md](./docs/reference/DSD8_TECHNICAL_VIVA_GUIDE.md) — complete
  processor, Timer/Counter, PWM, standards, testing, and demonstration viva
  reference.
- [TESTING_REPORT.md](./TESTING_REPORT.md) — actual final test results and
  remaining verification work.

## Boundaries and limitations

- Timer/Counter event handling is polled by software. There is no hardware
  interrupt entry or automatic vectoring.
- PWM reset/disable are synchronous. There are no fault inputs, gate-driver
  interlocks, overcurrent protection, analog validation, synthesis/timing
  closure, FPGA deployment, or physical inverter tests.
- No IEEE language-conformance certification is claimed. Icarus is used in
  the repository's `-g2005` conformance and `-g2012` unit/lint flows.
- `sim/waves/*.vcd`, simulation binaries, and `build/` outputs are ignored by
  Git. The bundled `tools/iverilog/` directory is ignored; the four curated
  PWM `.gtkw` save files are intentionally retained as small text deliverables.
