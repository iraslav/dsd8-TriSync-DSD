# DSD-8 Timer/Counter and PWM Add-ons

The add-ons are isolated from the frozen baseline. They do not modify
`dsd8_cpu`, `io_bus`, or `dsd8_top`; instantiate `dsd8_interrupt_top` for a
system that adds the timer/event controller and PWM controller. The first is a
software-polled timer/event source, not a CPU interrupt-entry implementation.

```text
Assembly IN/OUT
      |
      v
unchanged DSD-8 CPU --> existing I/O interface --> dsd8_interrupt_top decoder
                                                   |             |
                                             0x50-0x5F       0x60-0x6A
                                          timer/event       pwm_controller
                                                               |       |
                                                         pwm_channel A  pwm_channel B
                                                           |   |         |   |
                                                        A high/low     B high/low
```

`dsd8_interrupt_top` uses the CPU's existing `io_port`, `io_wdata`, `io_rd`,
and `io_wr` signals. It selects peripheral read data by address and combines
the ready indications. Writes reach a controller on the existing clock edge;
no new instruction or CPU interrupt signal is added.

## Files

- `rtl/interrupt_controller.v` implements ports `0x50`–`0x5F`.
- `rtl/pwm_controller.v` implements two complementary PWM channels at ports
  `0x60`–`0x6A`.
- `rtl/dsd8_interrupt_top.v` combines the unchanged CPU and standard I/O bus
  with both add-on controllers and exposes the PWM output pairs.
- `tb/tb_interrupt_controller.v` checks timer, flag, source-priority, and
  masking behavior.
- `tb/tb_pwm_controller.v` checks register access, exact period/duty timing,
  complementary behavior, per-channel dead-time, independent channel operation,
  reset, live reconfiguration, and boundary behavior.
- `tb/tb_pwm_demo.v` checks exact 8-clock PWM timing on channel A and
  two-clock complementary dead-time on channel B while creating a compact
  waveform for GTKWave.
- `sim/interrupt_smoke.asm` and `tb/tb_dsd8_interrupt_top.v` exercise CPU
  programming of both PWM channels alongside polling and clearing a Timer A
  event through the new system top.

## Register behavior

| Port | Access | Behavior |
|---|---|---|
| `0x50`–`0x51` | R/W | Timer A counter, low byte then high byte |
| `0x52`–`0x53` | W | Timer A threshold, low byte then high byte |
| `0x54`–`0x55` | R/W | Timer B counter, low byte then high byte |
| `0x56`–`0x57` | W | Timer B threshold, low byte then high byte |
| `0x58` | R | IRQ flags in bits 0–3; bit 4 is the OR of enabled pending flags |
| `0x59` | W | Write 1 to clear corresponding IRQ flag in bits 0–3 |
| `0x5A` | R/W | IRQ enables in bits 0–3; vector base in bits 7–4 |
| `0x5B` | R | Highest-priority enabled pending source (0–3) |
| `0x5C` | W | Timer A enable/mode/load in bits 0/1/2; Timer B in 3/4/5 |
| `0x5D` | W | Write bit 0 to trigger the enabled event source |
| `0x5E` | W | Write bit 0 to trigger the enabled manual source |
| `0x5F` | W | Reserved |

Timer mode 0 counts up and sets its sticky flag when the next count equals the
threshold. A `0x5C` load strobe copies the threshold into its counter; system reset instead clears both. Mode 1 counts down to zero; on
terminal count it sets the flag and disables that timer. The counter can be
read or written while stopped or running. Timer/event flags are latched only when their corresponding IRQ-enable bit is
set. If a latched source is later masked, its flag remains visible in bits 0–3
but is excluded from bit 4 and priority selection until re-enabled or cleared.
The vector-base nibble is stored and read back for software use; the CPU does
not automatically vector to a handler.
The controller does not drive a CPU interrupt pin. Software may use `0x5B` for dispatch; the single-source smoke program polls `0x58` and clears A through `0x59` without reading the source ID.

## PWM registers and outputs

The PWM register block is separate from the timer/interrupt address range:

| Port | Access | Behavior |
|---|---|---|
| `0x60` | R/W | Enable bits: channel A in bit 0, channel B in bit 1 |
| `0x61`–`0x62` | R/W | Channel A period in system-clock cycles, low byte then high byte |
| `0x63`–`0x64` | R/W | Channel A high-side duty count, low byte then high byte |
| `0x65` | R/W | Channel A dead-time in system-clock cycles (0–255) |
| `0x66`–`0x67` | R/W | Channel B period in system-clock cycles, low byte then high byte |
| `0x68`–`0x69` | R/W | Channel B high-side duty count, low byte then high byte |
| `0x6A` | R/W | Channel B dead-time in system-clock cycles (0–255) |

Period and duty registers are 16-bit values written low byte first and high
byte second through separate 8-bit ports. Writes take effect individually;
there is no shadow register or atomic 16-bit commit. Configure while disabled
to avoid transient settings, then set the enable bit at `0x60`. `0x60` reads
back both enable bits; all period, duty, and dead-time bytes are readable.

For period `P > 0`, the counter cycles through `0..P-1`, yielding
`f_pwm = f_clk/P` and `T_pwm = P/f_clk`. With `0 < D < P` and zero dead-time,
high-side output is requested for `D` clocks per period, or `D/P` of the
period. When a stable intermediate duty and dead-time `T` satisfy
`T < min(D, P-D)`, the active high-side and low-side widths are respectively
`D-T` and `P-D-T`; there are two blank intervals of `T` clocks per period.
For example, the CPU demo uses A=`P16,D6,T1` and B=`P24,D9,T2`. At an
illustrative 1 MHz clock, their periods are 16 us and 24 us (62.5 kHz and
about 41.67 kHz). After settling, A has 5 high-side, 9 low-side, and 2 blank
clocks; B has 7 high-side, 13 low-side, and 4 blank clocks. These figures are
digital RTL behavior, not a gate-driver or power-stage guarantee.

Zero period or zero duty holds both outputs low. Duty greater than or equal to
period requests a continuous high-side output after startup dead-time. The
period wrap uses `phase_count >= period-1`, so decreasing the period below the
current phase count restarts at zero on the next PWM clock rather than waiting
for 16-bit overflow. A live duty write affects the next comparator sample.
Dead-time may suppress an active pulse when it is as long as or longer than
the requested high or low interval. Reset and disable synchronously hold both
outputs low and clear the phase/dead-time sequence. The outputs are registered,
synchronous logic-level signals, not asynchronous emergency shutdown signals.

## CPU configuration demonstration

The assembled `sim/interrupt_smoke.asm` uses implemented DSD-8 instructions:

```assembly
LDI R0, 0x10
OUT 0x61, R0       ; Channel A period low = 16
LDI R0, 6
OUT 0x63, R0        ; Channel A duty low = 6
LDI R0, 1
OUT 0x65, R0        ; Channel A dead-time = 1
; The program also writes channel B's period 24, duty 9, and dead-time 2.
LDI R6, 3
OUT 0x60, R6        ; Enable both channels
LDI R6, 0xF0
IN R4, 0x61
ST [R6], R4         ; Store readback using ordinary data-memory instructions.
```

The full smoke program reads back ports `0x61`–`0x6A` and `0x60`, stores the
bytes at data-memory addresses `0xF0`–`0xFA`, runs the timer polling example,
then writes zero to `0x60` before halting. `tb_dsd8_interrupt_top.v` verifies
the readback bytes, both channels' activity, no simultaneous complementary
outputs, and the final disabled state. Assemble it with
`python dsd8asm.py sim\\interrupt_smoke.asm -o sim\\interrupt_smoke.hex -v`.

The top-level outputs are `pwm_a_high`, `pwm_a_low`, `pwm_b_high`, and
`pwm_b_low`. These are logic-level simulation/RTL outputs, not power-stage
drivers. Inverter hardware requires suitable gate drivers, independent
hardware interlocks/protection, and board-level validation; the PWM block
alone does not provide those protections.

## Verification

Run the unit and integration testbenches, including both add-on tests:

```powershell
make test
```

Run the complete regression and lint:

```powershell
make all
```

The master command includes the controller test and processor-level polling
integration test, which configures both PWM channels through the CPU while
Timer A is running. It also executes all baseline golden-trace comparisons,
checks the additional assembly sample toolchain, and runs RTL lint. Sample
programs whose images and reference traces duplicate baseline cases are
reported separately and not added again to the unique test-case total.

Generate the compact two-channel PWM demonstration and GTKWave layout with:

```powershell
python scripts/run_wave.py tb_pwm_demo --no-view
python scripts/run_wave.py tb_dsd8_interrupt_top --no-view
```

The first waveform is driven by meaningful exact timing assertions in
`tb/tb_pwm_demo.v`; the second follows CPU port writes, register updates, and
outputs in the integration test. Curated views are provided for basic PWM,
complementary dead-time, independent channels, and CPU configuration. Open
each `.vcd` with the matching `.gtkw` file in GTKWave.
