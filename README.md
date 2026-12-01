# TrySync DSD-8 Processor

TrySync is an 8-bit Harvard-architecture processor written in Verilog. The
baseline CPU and standard I/O system are complemented by optional timer/event
and complementary PWM peripherals. This README describes the RTL as
implemented; it does not claim hardware interrupt entry or FPGA verification.

## Features and architecture

- 8-bit datapath; 16-bit instructions; 9-bit program counter.
- 512 × 16-bit instruction memory and 256 × 8-bit data memory.
- Eight 8-bit registers (`R0`–`R7`) and `Z`, `N`, `C`, `V` status flags.
- 16 opcode values and a multi-cycle FSM (`FETCH`, `EXECUTE`, `IO_WAIT`,
  `WRITEBACK`, `HALTED`).
- Baseline standard I/O and optional software-polled timer/event and PWM
  add-ons.

```text
                  +--------------------------+
                  | Instruction memory       |
                  | 512 x 16                 |
                  +------------+-------------+
                               | instruction
                               v
+-------------+   +------------+-------------+   +------------------+
| 9-bit PC    |-->| CPU: decoder, control,   |<->| Data memory      |
|             |   | ALU, registers, flags    |   | 256 x 8          |
+-------------+   +------------+-------------+   +------------------+
                               | I/O requests
                               v
                  +-------------+------------+
                                | I/O requests
                                v
                  +-------------+------------+
                  | dsd8_interrupt_top       |
                  | address/read-data decode |
                  +-----+-----------+--------+
                        |           |
           +------------+--+     +--+-----------------+
           | Standard I/O |     | Optional add-ons   |
           | bus          |     |                    |
           +------+-------+     | 0x50-0x5F Timer    |
                  |             | 0x60-0x6A PWM      |
          switches/buttons     +----+-----------+----+
          LEDs / display            |           |
                                event flags   PWM outputs
```

The optional units are in `dsd8_interrupt_top`; the timer/event unit is not
connected to a CPU interrupt pin. The program polls status, checks the pending
source, handles the event in software, and clears its flag. The vector-base
field at `0x5A` is storage/readback only; it does not cause automatic
vectoring. The timer/event controller and PWM controller occupy disjoint I/O
ranges. The two PWM channel pairs are exposed as logic-level top-level outputs.

For detailed architecture, instruction formats, ALU semantics, and I/O
handshaking, see [final.md](./final.md). The add-on register reference is
[doc/interrupt_addon.md](./doc/interrupt_addon.md). For oral-exam preparation,
see [DSD8_TECHNICAL_VIVA_GUIDE.md](./DSD8_TECHNICAL_VIVA_GUIDE.md).

## Interactive browser simulator

Open [DSD8_Interactive_Processor_Simulator.html](./DSD8_Interactive_Processor_Simulator.html)
directly in a modern browser; it is a standalone file and needs no server or
installation. The default example configures both PWM channels through CPU
assembly writes. Its architecture section has separate diagrams for the
baseline `dsd8_top` and the extended `dsd8_interrupt_top` with Timer/Counter
and PWM. Use **Step clock**, **Step instruction**, or **Run** to watch the CPU
state machine, registers, I/O, timer polling, and PWM waveforms. Run advances
one simulated clock edge per interval (1 second by default); adjust the clock
delay slider to change the pace. Other examples demonstrate baseline arithmetic
and the software-polled timer. The page is an educational JavaScript model,
not a Verilog simulator; use the project regression and RTL testbenches for
implementation verification. The PWM panel can fast-forward the loaded program
until both channels are enabled, then shows the captured clock-cycle waveforms,
period boundaries, and calculated frequency/duty/dead-time characteristics. Its
frequency calculation assumes an illustrative 1 MHz clock.

## Instruction set

| Opcode | Instructions | Operation |
|---:|---|---|
| `0x0` | `NOP` | No operation |
| `0x1` | `LDI` | Load an 8-bit immediate |
| `0x2`–`0x3` | `LD`, `ST` | Read/write data memory |
| `0x4`–`0x8` | `ADD`, `SUB`, `AND`, `OR`, `XOR` | Register ALU operations |
| `0x9`–`0xA` | `SHL`, `SHR` | Logical shifts |
| `0xB` | `CMP` | Subtract for flags only |
| `0xC` | `JMP` | Absolute jump |
| `0xD` | `BEQ`, `BNE`, `BCS`, `BCC`, `BMI`, `BPL`, `BVS`, `BVC` | Conditional branch |
| `0xE` | `IN`, `OUT` | I/O read/write |
| `0xF` | `HLT` | Halt until reset |

`MOV` and `NOT` are assembler conveniences rather than additional opcodes.
Instructions are 16 bits; the assembler and instruction-field table are
described in [final.md](./final.md).

## Standard I/O map

| Port | Access | Function |
|---:|:---:|---|
| `0x00` | R | Eight switches |
| `0x01` | R | Five buttons in bits `[4:0]` |
| `0x02` | W | Latched LEDs |
| `0x10` | W | Seven-segment value, low seven bits |
| `0x11` | W | Digit enables, low four bits |
| `0x40` | R/W | Delayed `SLOW_ECHO` test peripheral |

Other read ports return zero and writes are discarded. `io_ready` allows
`SLOW_ECHO` to stall the CPU while it is busy.

## Timer/event add-on

Use the optional `rtl/dsd8_interrupt_top.v` wrapper. The key registers are:

| Port(s) | Function |
|---|---|
| `0x50`–`0x51`, `0x54`–`0x55` | Timer A/B 16-bit counters (low byte, high byte) |
| `0x52`–`0x53`, `0x56`–`0x57` | Timer A/B thresholds |
| `0x58` | Sticky source flags in bits 0–3; bit 4 is enabled-pending |
| `0x59` | Write one to clear source flags |
| `0x5A` | Source enables in bits 0–3; vector-base nibble in bits 7–4, read/write |
| `0x5B` | Priority-selected enabled source ID |
| `0x5C` | Timer enable, direction/mode, and threshold-load controls |
| `0x5D`–`0x5E` | Software event and manual-source triggers |

The flags are software-polled. The CPU has no interrupt signal, automatic
handler entry, or vectoring logic. Timer mode 0 counts up and matches the
threshold; mode 1 counts down from the threshold and stops at zero. See the
add-on reference for full bit-level behavior and examples.

## PWM add-on

The optional wrapper exposes two complementary PWM pairs:
`pwm_a_high`/`pwm_a_low` and `pwm_b_high`/`pwm_b_low`. Ports `0x60`–`0x6A`
configure each channel independently:

| Port | Function |
|---:|---|
| `0x60` | Enable A in bit 0 and B in bit 1 |
| `0x61`–`0x62` | Channel A period, low byte then high byte |
| `0x63`–`0x64` | Channel A high-side duty count, low byte then high byte |
| `0x65` | Channel A dead-time in clocks |
| `0x66`–`0x67` | Channel B period, low byte then high byte |
| `0x68`–`0x69` | Channel B high-side duty count, low byte then high byte |
| `0x6A` | Channel B dead-time in clocks |

For period `P > 0`, the counter visits `0..P-1`, so
`f_pwm = f_clk / P`. For `0 < D < P` with dead-time disabled, the requested
high-side duty fraction is `D/P`. With nonzero dead-time `T`, both switching
edges insert `T` blank clocks; once settled and when `T` is shorter than both
intervals, the high and low active widths are `D-T` and `P-D-T`. For example,
at an illustrative 1 MHz clock, channel A's demonstration values
`P=16, D=6, T=1` produce a 62.5 kHz period, 5 high-side clocks, 9 low-side
clocks, and two blank clocks per period. The configured duty is the comparator
count, not the realized high-side fraction when dead-time is enabled.

Write both bytes and dead-time while disabled, then enable with bit 0 (A) or
bit 1 (B) at `0x60`. Byte writes are individually visible, not atomically
shadowed. A live period decrease below the current phase count wraps to phase
zero on the next PWM clock; live duty changes affect the next comparator
sample. Zero period or zero duty holds both outputs low. Duty at least the
period requests continuous high-side output after startup dead-time.

These are logic-level signals only. The PWM RTL does not replace inverter
gate drivers, independent hardware interlocks/protection, or board-level
validation. See [doc/interrupt_addon.md](./doc/interrupt_addon.md) for the full
register map and behavior, and
[PWM_TECHNICAL_DEFENCE_GUIDE.md](./PWM_TECHNICAL_DEFENCE_GUIDE.md) for module
details and viva preparation.

## Repository layout

| Path | Contents |
|---|---|
| `rtl/` | CPU datapath/control, memories, I/O, and add-on modules |
| `tb/` | Unit, integration, and conformance testbenches |
| `sim/tests/` | 40 baseline `.hex` images and golden traces |
| `tests/conformance/` | Two additional deterministic assembly samples |
| `sim/` | Example programs and simulation artifacts |
| `sim/waves/` | Existing VCD evidence and GTKWave save files |
| `scripts/` | Test runners, waveform helper, and utilities |
| `tools/` | Bundled Icarus Verilog and GTKWave binaries |
| `doc/` | Current add-on reference |

`dsd8asm.py` assembles programs. `dsd8sim.py` is the golden reference
simulator used for the additional samples. `final.md` is the detailed
architecture and toolchain guide.

## Requirements and setup

- Windows (the bundled Icarus executables are Windows builds), Python 3, and
  GNU Make for the documented `make` commands.
- Icarus Verilog and GTKWave are bundled under `tools/iverilog/app/`; they do
  not need to be installed separately.
- From the repository root, confirm Python and Make are available:

```powershell
python --version
make --version
```

The master runner temporarily maps the repository to an unused drive letter
when the Windows path contains spaces, then removes that mapping on exit. This
works around the bundled Icarus launcher’s path parsing without moving the
project or leaving a permanent alias.

## Build, simulation, and tests

Run the complete regression and RTL syntax check:

```powershell
make all
```

The master runner executes each discovered unit/integration testbench, all 40
baseline golden-trace comparisons, both additional assembly sample pipelines,
and `make lint`. The samples have identical machine images and golden traces
to baseline cases T36 and T37, so they are reported as two additional
toolchain/pipeline checks but are not double-counted as unique test cases.
The regression therefore has 54 unique cases (14 unit/integration and 40
baseline). It prints individual PASS/FAIL/BLOCKED results and exits nonzero if
any case or pipeline check fails or is blocked. Use the focused targets when
needed:

```powershell
make test
make conformance
make lint
```

To assemble and simulate a program manually:

```powershell
python dsd8asm.py sim\multiply.asm -o sim\multiply.hex -v
python dsd8sim.py sim\multiply.hex -t sim\multiply_gold.trace
```

The `tb_dsd8` testbench accepts `+IMAGE=<hex-file>` and `+TRACE=<trace-file>`.
`make wave TB=tb_alu` or `make wave TB=tb_dsd8 TEST=T36` creates a VCD and
opens GTKWave when available. Run
`python scripts/run_wave.py tb_pwm_demo --no-view` to generate a compact
two-channel PWM demonstration waveform. Use
`python scripts/run_wave.py tb_dsd8_interrupt_top --no-view` for the CPU-to-I/O
configuration path. The regression does not regenerate waveforms; see
[TESTING_REPORT.md](./TESTING_REPORT.md) for verification results and manual
inspection instructions. Curated save files separate basic timing, complementary
dead-time, dual-channel behavior, and CPU register programming.

## Example programs

- `sim/multiply.asm`: repeated addition; **R3 = 91 (`0x5B`)**.
- `sim/popcount.asm`: counts set bits in `0xB7`; **R2 = 6**.
- `sim/bubblesort.asm`: initializes and sorts eight bytes; final data memory is
  **1, 2, 3, 4, 5, 7, 8, 9**.
- `sim/interrupt_smoke.asm`: configures both PWM channels, reads configuration
  back into data memory, configures Timer A, polls its status, updates the LEDs
  to **`0xA5`**, clears the flag, disables PWM, and halts.

The two `tests/conformance/sample*.asm` programs are included in
`make conformance`; the sample suite compares the RTL trace with the software
reference simulator. The multiply, popcount, and bubble-sort examples were
also assembled and simulated against the RTL during final verification.

## Verification status

The most recent full regression result and environment are recorded in
[TESTING_REPORT.md](./TESTING_REPORT.md). Simulation and syntax checks do not
establish formal specification coverage, FPGA synthesis, timing closure, or
physical-hardware operation.

## Known limitations and future work

- Timer/event handling is polling-based. Hardware interrupt requests and
  automatic vector dispatch are not implemented.
- `0x5A` stores/readbacks the vector-base nibble; the CPU does not use it.
- The baseline system top and instruction memory do not have standalone
  unit benches; they are exercised through integration/conformance tests.
- GTKWave GUI inspection, synthesis, FPGA implementation, and board-level
  verification remain separate activities.
- Potential follow-up work includes broader timer boundary/mode coverage,
  direct top-level tests, an optional hardware interrupt architecture, and
  FPGA validation.
