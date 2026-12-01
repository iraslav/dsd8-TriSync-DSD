# DSD-8 PWM Technical Defence Guide

This guide describes the implemented two-channel PWM add-on, its CPU
configuration path, its RTL state, verification evidence, and limitations.
The PWM outputs are digital logic levels for simulation/FPGA integration; this
guide does not claim inverter or gate-driver safety.

## 1. Place in the project

The original DSD-8 processor is an 8-bit CPU with 16-bit instructions and a
separate instruction and data memory. The Timer/Counter event add-on and PWM
add-on are separate peripherals around the original system. They do not add
instructions or modify `dsd8_cpu`, `dsd8_top`, or the standard `io_bus`.

```text
Instruction memory <----> DSD-8 CPU <----> Data memory
                             |
                        IN / OUT I/O
                             |
                             v
                    dsd8_interrupt_top
                    address/read mux
                     /             \
         ports 0x50-0x5F          ports 0x60-0x6A
       Timer/Counter events       pwm_controller
                                   /          \
                             pwm_channel A   pwm_channel B
                              /       \       /       \
                         A high    A low   B high    B low
```

The Timer/Counter flags are polled by software. There is no CPU interrupt
input, automatic vectoring, or preemption. The PWM block is independent of
that event path.

## 2. Modules and interfaces

### `dsd8_interrupt_top`

This optional system wrapper instantiates the same CPU, instruction memory,
and standard I/O bus used by the baseline, and adds both peripheral blocks.
The original CPU presents an 8-bit `io_port`, 8-bit `io_wdata`, `io_rd`,
`io_wr`, and consumes `io_rdata` and `io_ready`.

The wrapper checks whether the address is in `0x50`–`0x5F` or `0x60`–`0x6A`,
routes the selected read data back to the CPU, and combines the ready signals.
PWM outputs leave the wrapper as `pwm_a_high`, `pwm_a_low`, `pwm_b_high`, and
`pwm_b_low`.

### `pwm_controller`

| Port | Direction | Meaning |
|---|---|---|
| `clk` | input | Shared system clock; register and channel state updates on rising edge |
| `rst_n` | input | Active-low synchronous reset |
| `io_port` | input [7:0] | Current CPU I/O port address |
| `io_wdata` | input [7:0] | Byte written by an `OUT` operation |
| `io_rd` | input | CPU read request; controller read data is combinational |
| `io_wr` | input | CPU write request |
| `io_rdata` | output [7:0] | Selected register byte; zero for other addresses |
| `io_ready` | output | Constant one; the peripheral never stalls the CPU |
| PWM outputs | output | Registered complementary logic-level output pairs |

`io_rd` is not needed to select `io_rdata`: the read mux continuously reflects
the current address. `io_wr` qualifies synchronous register writes. The
wrapper routes the address/data/control signals, and the controller updates
only the matching PWM register.

### `pwm_channel`

Two instances of this module receive their own `enable`, 16-bit `period`,
16-bit `duty`, and 8-bit `deadtime`. Each instance has its own phase/dead-time
state and outputs, which is why channel A can be disabled or reconfigured
without changing channel B's counter or outputs.

## 3. PWM register map

All addresses are 8-bit I/O ports, not data-memory addresses. Period and duty
are 16-bit values accessed as separate low and high bytes.

| Port | Register | Width | Readback |
|---|---|---:|---|
| `0x60` | Enable A=`bit 0`, B=`bit 1` | 2 bits | Both enable bits |
| `0x61` | A period `[7:0]` | 8 | Yes |
| `0x62` | A period `[15:8]` | 8 | Yes |
| `0x63` | A duty `[7:0]` | 8 | Yes |
| `0x64` | A duty `[15:8]` | 8 | Yes |
| `0x65` | A dead-time | 8 | Yes |
| `0x66` | B period `[7:0]` | 8 | Yes |
| `0x67` | B period `[15:8]` | 8 | Yes |
| `0x68` | B duty `[7:0]` | 8 | Yes |
| `0x69` | B duty `[15:8]` | 8 | Yes |
| `0x6A` | B dead-time | 8 | Yes |

Period and duty byte writes are immediately visible; there is no shadow copy,
write latch, or atomic 16-bit commit. The software demonstration writes the
low byte first and high byte second, then enables both channels.

## 4. PWM waveform generation

### Phase counter and desired polarity

The 16-bit `phase_count` register starts at zero and, for period `P > 0`,
advances through `0..P-1`. The terminal comparison is `phase_count >= P-1`.
The `>=` comparison matters if software shortens a period while enabled: a
count already beyond the new terminal value returns to zero on the next clock
instead of counting until a 16-bit wrap.

The combinational `desired_high` wire is true exactly when:

```text
duty != 0 AND (duty >= period OR phase_count < duty)
```

For an ordinary setting `0 < D < P`, `phase_count < D` requests the high-side
polarity for D counts and the low-side polarity for the rest. A duty of zero is
handled as a safe off condition by the sequential block. A duty at least as
large as the period requests constant high-side polarity after any startup
dead-time.

For nonzero P:

```text
PWM period in clocks = P
PWM period in seconds = P / f_clk
PWM frequency = f_clk / P
Requested high-side fraction when T=0 and 0<D<P = D / P
```

If `P=0`, phase counting is disabled and both outputs are low. If `D=0`, both
outputs are also low; the complementary low output is not forced on in this
case.

### Complementary outputs and dead-time

The channel has:

- `pending_high`: polarity requested after the current blanking interval.
- `active_high`: polarity currently being driven.
- `output_active`: whether a polarity has been activated.
- `deadtime_count`: remaining blank-clock countdown.
- `pwm_high` / `pwm_low`: registered output levels.

When the requested polarity changes, the RTL first drives both outputs low.
For dead-time `T > 0`, it loads the countdown and activates the pending side
when the count expires. During the blank interval, both outputs are zero.
With `T=0`, the requested side activates immediately on that clock. The
sequence is repeated for both high-to-low and low-to-high changes. The modeled
outputs are never intentionally assigned one simultaneously with the other.

When a stable intermediate duty and `T < min(D, P-D)`, the steady-state widths
are:

```text
high-side active clocks = D - T
low-side active clocks  = P - D - T
blank clocks per period = 2T
```

Example from `sim/interrupt_smoke.asm`, using an illustrative 1 MHz clock:

| Channel | P | D | T | Frequency | High active | Low active | Blank per period |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 16 | 6 | 1 | 62.5 kHz | 5 clocks | 9 clocks | 2 clocks |
| B | 24 | 9 | 2 | about 41.67 kHz | 7 clocks | 13 clocks | 4 clocks |

This illustrates why the programmed comparator count is not exactly the
observed high-side duty when dead-time is enabled. If T is greater than or
equal to either desired interval, the corresponding output pulses may be
suppressed.

### Reset, disable, and live configuration

Reset is synchronous to `clk`: while `rst_n` is low at a rising edge, the
configuration registers and channel state are cleared, and both PWM outputs
are set low. Disable is also synchronous. When disabled, or when period or
duty is zero, the phase/dead-time sequence is stopped/reset and both outputs
are held low.

The live period and duty behaviors have directed test coverage:

- If period is shortened below the current count, phase returns to zero on
  the next channel clock.
- A duty update is sampled by the comparator on the next PWM clock. If it
  changes polarity, the normal dead-time sequence applies.
- The two 8-bit halves of a 16-bit register are not atomic; software should
  configure while disabled where a transient byte value is unacceptable.

All these controls are clocked digital behavior. The design has no asynchronous
fault shutdown, gate-driver interlock, overcurrent input, voltage sensing, or
physical hardware validation. Reset/disable response is not asynchronous.

## 5. CPU-to-PWM configuration path

The configuration chain is:

```text
Assembly instruction
  -> instruction memory
  -> CPU instruction decoder and control unit
  -> existing CPU I/O request: port, write data, read/write control
  -> dsd8_interrupt_top range decode and read-data mux
  -> pwm_controller byte register
  -> pwm_channel phase/comparator/dead-time logic
  -> complementary top-level output pins
```

The existing instruction encoding is used. DSD-8 `OUT` is opcode `0xE`, with
the source register and direction bit; `IN` uses the same opcode with the read
direction. `LDI` loads byte values. No PWM-specific instruction was added.
The actual source and generated instruction words are in
`sim/interrupt_smoke.asm` and `sim/interrupt_smoke.hex`.

The program configures A to period 16, duty 6, dead-time 1 and B to period 24,
duty 9, dead-time 2. It enables both via `OUT 0x60, R6` with `R6=3`, reads
ports `0x61` through `0x6A` and `0x60` back with `IN`, and stores those bytes
at data memory `0xF0` through `0xFA`. After the Timer A polling demonstration,
it writes zero to `0x60` and halts.

Run the assembly and full integration check:

```powershell
python dsd8asm.py sim\interrupt_smoke.asm -o sim\interrupt_smoke.hex -v
python scripts/run_all.py --unit-only
```

`tb_dsd8_interrupt_top.v` asserts the values saved in data memory, confirms
that both channels produced high and low intervals without overlap, and
checks that both enable bits and outputs are low at halt.

## 6. GTKWave demonstrations

Generate both demonstrations from the repository root:

```powershell
python scripts/run_wave.py tb_pwm_demo --no-view
python scripts/run_wave.py tb_dsd8_interrupt_top --no-view
```

Each command produces a VCD and GTKWave save file below `sim\waves`. The
standalone `tb_pwm_demo.vcd` uses A=`P8,D3,T0` for an easy-to-read basic
waveform and B=`P12,D5,T2` for complementary dead-time and independent
channel operation. Its test asserts all 48 cycles of A timing and all 48
channel B phase states: phases 3–5 high, phases 8–11 and 0 low, with phases
1–2 and 6–7 blank. It also checks no simultaneous output highs and requires
exactly two blank cycles at each B transition. The integration VCD includes
the CPU I/O request path and register updates.

The curated save files are:

| View | Signals to follow |
|---|---|
| `PWM_Basic.gtkw` | Clock, A phase, A period/duty, desired polarity, A outputs |
| `PWM_Complementary_Deadtime.gtkw` | B phase, desired/pending/active polarity, dead-time counter, B outputs |
| `PWM_Two_Channel.gtkw` | Both phases, periods, duties, and output pairs |
| `PWM_CPU_Configuration.gtkw` | CPU port/write signals, PWM register values, both outputs |

Open the corresponding `.vcd` and `.gtkw` in GTKWave. The first three use
`tb_pwm_demo.vcd`; the CPU view uses `tb_dsd8_interrupt_top.vcd`.

## 7. Verilog constructs used in this RTL

- `module ... endmodule` defines each reusable hardware block and its ports.
- `input` and `output` describe module connections. `wire` represents a
  continuously driven connection; `reg` is the Verilog procedural variable
  type used for values assigned in `always` blocks. A `reg` declaration by
  itself does not necessarily mean a physical register.
- `assign` describes continuous combinational logic, such as `io_ready` and
  the desired polarity expression.
- `always @(*)` describes combinational procedural logic and should assign
  outputs on all paths; the read mux uses a `case` with a default.
- `always @(posedge clk)` describes edge-triggered sequential logic.
- `<=` is a nonblocking assignment. Sequential state updates take effect
  together after the current clock event, avoiding procedural ordering
  artifacts between related registers.
- The `if`/`else` priority in the clocked block selects reset, disabled, or
  normal operation. Reset and disable are synchronous because they are tested
  only within the rising-edge process.
- Module instances connect register values and output signals by named ports.
  The two `pwm_channel` instances have independent state.

The files use `.v` Verilog-style syntax. Unit and integration compilation and
the RTL syntax check use Icarus `-g2012`; baseline conformance compilation uses
`-g2005`. This project tests the source with those modes; it does not claim an
IEEE compliance certification.

## 8. Standards and design references

### Formal language standards

1. **IEEE Std 1364-2005, _IEEE Standard for Verilog Hardware Description
   Language_.** Defines the Verilog HDL language. IEEE SA lists approval in
   2005 and publication in 2006. The conformance runner's `-g2005` option
   selects this language generation in Icarus.
   [IEEE SA record](https://standards.ieee.org/standard/1364-2005.html)

2. **IEEE Std 1800-2012, _IEEE Standard for SystemVerilog—Unified Hardware
   Design, Specification, and Verification Language_.** Defines SystemVerilog
   syntax and semantics for RTL and verification. Icarus `-g2012` is used for
   unit/integration test compilation and RTL syntax checks.
   [IEEE SA record](https://standards.ieee.org/standard/1800-2012.html)

3. **Icarus Verilog, _iverilog Command Line Flags_.** Documents the actual
   `-g2005` and `-g2012` language-generation flags used by the repository.
   This is tool documentation, not a normative standard.
   [Icarus documentation](https://steveicarus.github.io/iverilog/usage/command_line_flags.html)

### PWM design reference

4. **Marlyn Rosales and Nima Eskandari, Texas Instruments, _C2000 ePWM
   Developer's Guide_, Application Report SPRAD12A, July 2022, revised
   February 2023 (Revision A).** This
   application note explains counter time-base, compare-based pulse widths,
   and dead-band submodules in TI C2000 ePWM. DSD-8 uses the general time-base,
   compare, and complementary dead-time concepts, but has its own implementation
   and register interface. It does not claim TI peripheral equivalence or
   power-stage safety.
   [Texas Instruments report](https://www.ti.com/lit/an/sprad12a/sprad12a.pdf)

The IEEE items above are formal language standards. The Icarus document is
simulator documentation. The TI application note is a technical design
reference. Port addresses, register layout, signal names, and reset/update
behavior are project-specific decisions, not requirements from those sources.
No DOI or separate formal PWM/dead-time standard is claimed.

## 9. Viva questions and answers

**Q1. Why use a separate PWM add-on top instead of changing the CPU?**  
The CPU already has byte-wide `IN`/`OUT` operations. A peripheral can be
programmed through the existing I/O interface, preserving baseline processor
RTL and instruction behavior.

**Q2. How is the PWM frequency calculated?**  
The counter visits P values (`0` through `P-1`), so one period is P clocks and
`f_pwm = f_clk/P`. It is not `f_clk/(P+1)` for this implementation.

**Q3. Is the programmed duty exactly the high-side output duty with dead-time?**  
No. For a stable intermediate configuration with dead-time T shorter than both
intervals, the high-side width is `D-T`; the low-side width is `P-D-T`.
Dead-time reduces both active widths.

**Q4. How are simultaneous high-side and low-side values avoided?**  
On a polarity change the channel first drives both outputs low, counts the
configured dead-time, then activates the pending polarity. This is a property
of the modeled RTL outputs, not proof of physical gate-driver safety.

**Q5. What does duty zero do?**  
It holds both outputs low. The low output is not forced on, which avoids
interpreting “zero requested duty” as an active complementary low-side signal.

**Q6. What happens when duty is at least the period?**  
The desired polarity is continuously high-side. If dead-time is nonzero, the
first activation waits through startup dead-time; there are no repeated
switching transitions afterward.

**Q7. What happens if software lowers period while the current count is larger?**  
The `>= period-1` terminal condition returns the phase counter to zero on the
next PWM clock. Without that condition it could otherwise wait for 16-bit
overflow.

**Q8. Are 16-bit writes atomic?**  
No. Low and high bytes are separate writes. Software should configure while
the channel is disabled to avoid a transient mixed value.

**Q9. Is reset asynchronous?**  
No. Reset and disable are synchronous, checked on a rising clock edge. This
RTL does not provide an asynchronous emergency shutdown.

**Q10. Does the timer add-on interrupt the CPU?**  
No. Software polls its status registers. The PWM controller is separate and
does not depend on timer flags.

**Q11. How does the integration test prove CPU configuration?**  
The assembled CPU program writes the PWM ports, reads them back with `IN`,
stores values in data memory, and the integration test checks those bytes,
both output pairs' activity, no overlap, and final disabled state.

**Q12. Does passing Icarus lint prove the design is safe or synthesized?**  
No. The lint target is an RTL syntax check. The regression does not establish
formal completeness, synthesis, timing closure, FPGA operation, gate-driver
behavior, or physical safety.

## 10. Related project documents

- `README.md` — setup and short project overview.
- `doc/interrupt_addon.md` — Timer/Counter and PWM register quick reference.
- `TESTING_REPORT.md` — results from the actual latest run.
- `final.md` — complete processor and add-on architecture description.
