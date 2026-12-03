# Testbenches

The testbenches cover individual modules, timer/event and PWM peripherals, the
timer CPU-level polling integration, and complete baseline instruction traces.

## Run the tests

From the project root:

```powershell
make test
make conformance
```

`make test` discovers every `tb_*.v` except `tb_dsd8.v`, which is the
conformance harness used by `make conformance`. The unit runner recognizes the
PASS formats currently printed by the benches, reports each PASS/FAIL/BLOCKED
result, and returns a nonzero exit code for a failed or blocked bench.
`make all` runs both groups and the RTL lint check.

## Coverage

- ALU: 200 directed corner combinations, 12,000 bounded-random vectors, and the worked
  example in `tb_alu_example.v`.
- Datapath/control: program counter, register file, flags, decoder, data
  memory, and control unit.
- I/O: standard ports and the `io_ready` handshake.
- Timer/event add-on: standalone timer/flag/masking/priority checks and a
  processor integration program that configures PWM, reads back registers,
  polls the timer, updates LEDs, clears the flag, disables PWM, and halts.
- PWM add-on: register access, complementary output behavior, configurable
  dead-time in both switching directions, exact period/duty checks through
  period `0xFFFF`, maximum dead-time `0xFF`, small-period and zero/boundary
  cases, live period/duty changes, reset, independent channel operation, and
  processor-level register readback.
- PWM waveform demonstration: `tb_pwm_demo.v` verifies 48 exact A-channel
  cycles and repeated B-channel transitions with two blank clocks, and is the
  source for the curated PWM GTKWave views.
- PWM duty sweep: `tb_pwm_duty_sweep.v` verifies all 255 phase clocks for
  duties 0, 64, 128, 191 and 255 at period 255 with zero dead-time, including
  exact high/low/both-off output counts.
- Complete CPU: `tb_dsd8.v` loads a program with `+IMAGE=<path>`, writes its
  retire trace to `+TRACE=<path>`, and is used by golden-trace comparisons.

`tb_dsd8_top` directly exercises the baseline wrapper/ROM, `tb_instr_memory`
checks a sparse image at both endpoints without a clock, and `tb_cpu_handshake`
checks volatile read responses, stable requests and retirement across stalls.
The timer add-on test verifies software polling, not automatic hardware
interrupt entry or vectoring.
The PWM test verifies RTL logic levels only; it does not verify inverter
drivers, protection circuitry, FPGA timing, or board-level behavior.
