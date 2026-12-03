# DSD-8 Processor and Add-ons: Technical Viva Guide

This guide covers the original DSD-8 processor, the Timer/Counter event
peripheral, and the complementary PWM peripheral. It is written from the
current RTL and verification report. The add-ons are verified at the RTL
simulation level; this is not a claim of synthesized, FPGA, gate-driver, or
power-stage validation.

## 1. One-minute project explanation

> DSD-8 is an 8-bit Harvard processor with 16-bit instructions, a 9-bit
> program counter, eight general-purpose registers, a multi-cycle control
> unit, and separate instruction and data memories. The original CPU and
> standard I/O design remain unchanged. An optional system wrapper adds a
> software-polled Timer/Counter event peripheral at I/O ports `0x50`–`0x5F`
> and a two-channel complementary PWM peripheral at `0x60`–`0x6A`. The CPU
> uses existing `IN` and `OUT` instructions to configure these peripherals.
> Regression tests compare the original processor against 40 golden traces
> and run focused peripheral and CPU integration tests.

## 2. System architecture and boundaries

```text
                    +-------------------------+
                    | Instruction memory      |
                    | 512 words x 16 bits     |
                    +------------+------------+
                                 | instruction
                                 v
      +-----------+     +--------+---------+     +-----------------------+
      | 9-bit PC  |---->| DSD-8 CPU core  |<--->| Data memory           |
      +-----------+     | decoder/control  |     | 256 bytes x 8 bits    |
                        | ALU/registers     |     +-----------------------+
                        +--------+---------+
                                 | existing I/O interface
                                 | port, data, read/write, ready
                                 v
                     +-----------+-------------+
                     | dsd8_interrupt_top      |
                     | address/read-data mux   |
                     +----+----------------+---+
                          |                |
                    0x50-0x5F          0x60-0x6A
                  +-------+-------+   +----+---------------+
                  | Timer/Counter|   | PWM controller     |
                  | event flags  |   |   |             |   |
                  +--------------+   | channel A   channel B |
                                     +---+---+-------+---+---+
                                         |   |       |   |
                                       A hi A low  B hi B low
                          Other ports -> unchanged standard I/O bus
```

### Three distinct parts

| Part | Purpose | Important modules |
|---|---|---|
| Original processor | Fetch, decode, execute, memory, and standard I/O | `dsd8_cpu`, `control_unit`, `instr_decoder`, `alu`, `prog_counter`, `register_file`, `flags_reg`, `data_memory`, `instr_memory`, `io_bus`, `dsd8_top` |
| Timer/Counter add-on | Counts, latches enabled events, exposes status and priority for software polling | `interrupt_controller` |
| PWM add-on | Generates two independent complementary logic-level output pairs | `pwm_controller`, two `pwm_channel` instances |

`dsd8_interrupt_top` combines the unchanged baseline CPU, memories, and
standard I/O with the two add-ons. The original `dsd8_top` does not instantiate
either add-on. The Timer/Counter does not connect an interrupt request to the
CPU; “IRQ” in its register names means a software-visible pending event, not
automatic CPU interrupt entry.

## 3. Original processor: concepts and modules

### Programmer-visible architecture

- 8-bit datapath; values wrap modulo 256.
- 16-bit instruction words; opcode is `instruction[15:12]`.
- 9-bit PC addresses 512 instruction words (`0x000`–`0x1FF`).
- Eight 8-bit registers, `R0`–`R7`.
- 256-byte data memory addressed by an 8-bit register value.
- Four flags stored as `{Z,N,C,V}`.
- Separate instruction and data memories: Harvard architecture.
- Multi-cycle FSM: `FETCH`, `EXECUTE`, optional `IO_WAIT`, `WRITEBACK`,
  `HALTED`.
- No stack pointer, call/return, multiply instruction, automatic interrupt
  entry, or hardware vector dispatch.

### RTL modules at a glance

| Module | What it does | Important interface/state |
|---|---|---|
| `instr_memory` | Reads the 512 x 16-bit program image with `$readmemh`; combinational read | `addr[8:0]`, `data[15:0]`, `IMAGE` |
| `prog_counter` | Holds the next instruction address; increments or loads a jump/branch target | `pc[8:0]`, `pc_en`, `pc_load`, `branch_addr` |
| `instr_decoder` | Combinationally splits instruction bits into opcode and candidate fields | `opcode`, `rd`, `rs1`, `rs2`, `imm8`, `addr9`, `cond`, `port`, `io_dir` |
| `register_file` | Eight 8-bit registers, two combinational read ports, one synchronous write port | `regs[0:7]`, read addresses/data, write address/data/enable |
| `alu` | Arithmetic, logical, shift, and compare combinational logic | operands `a`,`b`; opcode; result and four flags |
| `flags_reg` | Retains `{Z,N,C,V}` when `flags_we` is asserted | synchronous `flags_out` |
| `data_memory` | 256 x 8-bit storage; combinational read and synchronous write | `mem[0:255]`, address, write enable/data |
| `control_unit` | FSM that sequences instructions and generates datapath controls | `state`, `next_state`, decoded opcode, flags, `io_ready` |
| `dsd8_cpu` | Connects decoder, control, PC, register file, ALU, flags, DMEM, and I/O signals | `instr_reg`, `pc_reg`, `in_fetch`, bus and retire signals |
| `io_bus` | Standard port decode, board I/O, and delayed SLOW_ECHO handshake | `io_port`, `io_rd`, `io_wr`, `io_ready`, `slow_busy` |
| `dsd8_top` | Baseline system: CPU + instruction memory + standard I/O bus | board switches/buttons/LEDs/display |

The register file reads return the old stored value during a simultaneous
read/write edge. Data memory is cleared on reset and also has a combinational
read path. The instruction memory initializes its contents from the selected
HEX image.

### Control flow and retire trace

Most ordinary instructions use fetch, execute, and writeback FSM states.
`IN`/`OUT` can remain in `IO_WAIT` while `io_ready` is low. The CPU holds the
request until ready and completes the I/O instruction afterward. The retire
interface reports the retiring PC and instruction and relevant register,
memory, and flag effects; conformance simulation compares this trace with a
golden trace.

### Instruction set summary

| Opcode | Instructions | Core function |
|---:|---|---|
| `0x0` | `NOP` | No operation |
| `0x1` | `LDI Rd, imm8` | Load an 8-bit constant |
| `0x2`–`0x3` | `LD`, `ST` | Read/write data memory |
| `0x4`–`0x8` | `ADD`, `SUB`, `AND`, `OR`, `XOR` | Arithmetic/logic |
| `0x9`–`0xA` | `SHL`, `SHR` | Shift left/right |
| `0xB` | `CMP Rs1, Rs2` | Subtract for flags only |
| `0xC` | `JMP addr9` | Unconditional absolute jump |
| `0xD` | Conditional branch | `BEQ`, `BNE`, `BCS`, `BCC`, `BMI`, `BPL`, `BVS`, `BVC` |
| `0xE` | `IN`, `OUT` | I/O port read/write |
| `0xF` | `HLT` | Halt until reset |

`MOV` and `NOT` are assembler conveniences that expand to existing `OR` and
`XOR` instructions; they are not additional opcodes.

### Instruction formats

The opcode is always `[15:12]`.

| Format | Fields |
|---|---|
| Register | opcode `[15:12]`, `rd [11:9]`, `rs1 [8:6]`, `rs2 [5:3]`, reserved `[2:0]` |
| Immediate | opcode, `rd [11:9]`, reserved bit `[8]`, `imm8 [7:0]` |
| Memory | opcode, data/destination register `[11:9]`, address register `[8:6]`, reserved `[5:0]` |
| Jump/branch | opcode, branch condition `[11:9]`, absolute `addr9 [8:0]` |
| Port | opcode, register `[11:9]`, direction `[8]`, port `[7:0]` |

For port instructions, direction 0 is `IN` and direction 1 is `OUT`.

Example:

```text
LDI R0, 0x10  -> 0x1010  (opcode 1, destination R0, immediate 0x10)
OUT 0x61, R0  -> 0xE161  (opcode E, source R0, direction 1, port 0x61)
```

The assembler generates the encoding; no new instruction was created for PWM.

### ALU and flags

The ALU uses one 9-bit adder for add/subtract/compare:

- Addition: `a + b`.
- Subtract/compare: `a + ~b + 1`.
- The low eight bits are the result.
- `C` is the ninth carry for addition; for subtraction/compare, `C=1` means
  no borrow, or unsigned `a >= b`.
- `V` indicates signed two's-complement overflow.
- `Z` is set when the 8-bit result is zero.
- `N` is result bit 7.
- `SHR` is logical: zero enters bit 7 and the old bit 0 becomes carry.
- `CMP` updates flags but does not write its subtraction result to a register.

Only `ADD`, `SUB`, `AND`, `OR`, `XOR`, `SHL`, `SHR`, and `CMP` update flags.
Loads, stores, I/O, and branches preserve the previous flags.

### Standard I/O

I/O port addressing is a separate address space from data memory:

| Port | Access | Function |
|---:|:---:|---|
| `0x00` | Read | Eight switches |
| `0x01` | Read | Five buttons in bits `[4:0]` |
| `0x02` | Write | Latched LEDs |
| `0x10` | Write | Seven-segment value |
| `0x11` | Write | Digit enables |
| `0x40` | Read/write | Delayed `SLOW_ECHO` test peripheral |

Unmapped reads return zero and writes are discarded. The normal bus is ready
immediately; `SLOW_ECHO` asserts a delay through `io_ready`, exercising the
CPU wait state.

## 4. Timer/Counter event add-on

### What it is and is not

The timer/event unit produces counters and sticky event flags. The program
must poll the status port, decide what to do, and clear the flag. There is no
CPU interrupt wire, automatic handler entry, interrupt stack, or automatic
vectoring. The vector-base field is storage/readback for software only.

### Timer/event register map

| Port | Access | Meaning |
|---:|:---:|---|
| `0x50`–`0x51` | R/W | Timer A counter low/high |
| `0x52`–`0x53` | W | Timer A threshold low/high |
| `0x54`–`0x55` | R/W | Timer B counter low/high |
| `0x56`–`0x57` | W | Timer B threshold low/high |
| `0x58` | R | Flags `[3:0]`; enabled-pending summary in bit 4 |
| `0x59` | W | Write 1 to clear corresponding sticky flag |
| `0x5A` | R/W | Source enable bits `[3:0]`; vector-base nibble `[7:4]` |
| `0x5B` | R | Highest-priority enabled pending source ID |
| `0x5C` | W | Timer enables, modes, and threshold-load controls |
| `0x5D` | W | Trigger enabled event source by writing bit 0 |
| `0x5E` | W | Trigger enabled manual source by writing bit 0 |
| `0x5F` | Reserved | No implemented function |

At `0x58`, bits 0/1/2/3 are Timer A, Timer B, software event, and manual
source flags. Bit 4 means at least one enabled source is pending. A flag can
remain visible in bits 0–3 after masking, but does not contribute to pending
bit 4 or priority selection while disabled.

At `0x5A`, source enables are Timer A bit 0, Timer B bit 1, event bit 2, and
manual bit 3. The high nibble stores the vector base, but the CPU does not
consume it.

At `0x5C`, Timer A enable/mode/load are bits 0/1/2; Timer B enable/mode/load
are bits 3/4/5. In mode 0, a timer counts up and a source flag is set when the
next count equals its threshold, provided its enable bit is set at that time.
The timer continues counting; it is not an automatically periodic reload
timer. In mode 1, a threshold-load control initializes the counter and it
counts down to zero, then stops and sets the source flag if enabled.

Priority is Timer A, Timer B, software event, manual. With none pending,
`0x5B` returns zero, so software must test status bit 4 before interpreting
source ID zero as Timer A.

## 5. Two-channel complementary PWM add-on

### Modules and data path

`pwm_controller` contains the port decode and configuration registers. It
instantiates two independent `pwm_channel` blocks, each with a separate phase
counter, dead-time counter, pending/active polarity, and output pair. The
wrapper selects addresses and routes reads/writes. No CPU-specific PWM logic
is present.

### PWM port map

| Port | Register |
|---:|---|
| `0x60` | Enable A bit 0, B bit 1 |
| `0x61`–`0x62` | A period low/high |
| `0x63`–`0x64` | A duty low/high |
| `0x65` | A dead-time in clocks |
| `0x66`–`0x67` | B period low/high |
| `0x68`–`0x69` | B duty low/high |
| `0x6A` | B dead-time in clocks |

All data bytes are readable. The period and duty values are 16 bits, while
dead-time is 8 bits. Low/high byte writes are separate and not atomic; there
are no shadow registers. Configure with the channel disabled when transient
mixed-byte values would be unsafe.

### Counter, frequency, and duty

For stable period `P > 0`, `phase_count` cycles through `0..P-1`:

```text
PWM period in clocks = P
T_pwm = P / f_clk
f_pwm = f_clk / P
requested high fraction for T=0 and 0<D<P = D / P
```

`desired_high` is true when duty is nonzero and either duty is at least period
or the phase count is less than duty. Therefore:

- `P=0`: both outputs stay low.
- `D=0`: both outputs stay low.
- `0<D<P`: high side is requested for `D` phase counts.
- `D>=P`: high side is requested continuously after startup dead-time.

The wrap condition is `phase_count >= period - 1`. If software reduces the
period below the current counter, this condition restarts phase at zero on the
next clock instead of waiting for 16-bit overflow. A live duty change affects
the next comparator sample.

### Complementary operation and dead-time

At each requested polarity transition, the active side turns off and both
outputs are driven low. The controller waits the configured dead-time before
activating the pending polarity. It performs this at both switching
directions. For `T < min(D, P-D)` after settling:

```text
high-side active clocks = D - T
low-side active clocks  = P - D - T
blank clocks per period = 2T
```

The CPU demo configures A=`P16,D6,T1` and B=`P24,D9,T2`. At an illustrative
1 MHz clock, A is 62.5 kHz with 5 high, 9 low, and 2 blank clocks; B is about
41.67 kHz with 7 high, 13 low, and 4 blank clocks. These are digital RTL
values. If dead-time is as long as or longer than an interval, its pulse may
be suppressed.

Disable and reset are synchronous to the rising clock edge and hold both
outputs low. The outputs do not provide an asynchronous emergency shutdown.
This RTL has no fault input, physical interlock, overcurrent protection,
gate-driver model, or power-stage validation. “Complementary” describes the
intended logic-level output relation, not certified hardware safety.

### CPU-to-PWM configuration chain

```text
LDI / OUT assembly
 -> instruction fetch and decoder
 -> control unit asserts I/O request
 -> existing io_port/io_wdata/io_wr signals
 -> dsd8_interrupt_top selects 0x60-0x6A
 -> pwm_controller updates selected byte register
 -> pwm_channel evaluates phase, duty and dead-time
 -> pwm_a_* and pwm_b_* output pins
```

For CPU readback, `IN` presents the port address; the wrapper selects the PWM
read-data output and the CPU writes it to a register. The integration demo
stores each byte at DMEM `0xF0`–`0xFA` and the testbench checks all values.

## 6. Verilog constructs used in this project

- `module` declares a hardware block and its ports.
- `input`, `output`, and `wire` declare module connections and continuously
  driven nets.
- `reg` is a Verilog procedural variable type. A `reg` declaration alone does
  not guarantee a physical flip-flop; assignment context determines behavior.
- `assign` expresses continuous combinational logic.
- `always @(*)` describes combinational procedural logic. Assign outputs on
  every path to avoid unintended latches.
- `always @(posedge clk)` describes a rising-edge sequential process.
- `<=` is a nonblocking assignment. Sequential state changes are scheduled
  together, which models clocked hardware without relying on statement order
  between registers.
- A `case` is useful for address/opcode selection; its `default` branch should
  define behavior for unrecognized values.
- Named module instantiation connects a parent signal to a child port. The
  PWM has two separately instantiated `pwm_channel` blocks.
- The project uses active-low synchronous reset `rst_n` in the clocked blocks.
  Synchronous reset only takes effect at an active clock edge.

## 7. Standards and simulator modes

### Formal language standards

1. **IEEE Std 1364-2005, _IEEE Standard for Verilog Hardware Description
   Language_.** Defines the Verilog HDL language. The baseline conformance
   runner compiles with Icarus `-g2005`, selecting that language generation.
   [IEEE SA record](https://standards.ieee.org/standard/1364-2005.html)

2. **IEEE Std 1800-2012, _IEEE Standard for SystemVerilog—Unified Hardware
   Design, Specification, and Verification Language_.** Defines SystemVerilog
   design and verification semantics. Unit/integration and RTL syntax checks
   use Icarus `-g2012`.
   [IEEE SA record](https://standards.ieee.org/standard/1800-2012.html)

Icarus command-line documentation describes these `-g` options:
[Icarus Verilog command flags](https://steveicarus.github.io/iverilog/usage/command_line_flags.html).
The repository's lint is an Icarus syntax check. Passing it does not certify
complete IEEE language conformance, synthesis, timing, or safety.

### PWM design reference

Marlyn Rosales and Nima Eskandari, Texas Instruments, _C2000 ePWM Developer's
Guide_, Application Report SPRAD12A, July 2022, revised February 2023
(Revision A). It describes a C2000 time-base, counter-compare, action-qualifier,
and dead-band peripheral. DSD-8 uses the general counter/compare and
complementary dead-time ideas, but has a project-specific design and register
map; it is not the TI ePWM implementation.
[Texas Instruments document](https://www.ti.com/lit/an/sprad12a/sprad12a.pdf)

The port maps, register semantics, CPU architecture, reset behavior, and PWM
dead-time logic are project-specific decisions, not standards-defined
interfaces. No DOI, safety certification, or custom standard is claimed.

## 8. Verification evidence and what it proves

Historical PWM milestone run (2026-11-19). For the current results, added benches, handshake correction and actual GUI captures use the [engineering report](../index.html) and [current verification ledger](../results.html):

| Category | Result |
|---|---:|
| Unit/integration testbenches | 14 PASS, 0 FAIL, 0 BLOCKED |
| Baseline conformance | 40 PASS, 0 FAIL, 0 BLOCKED |
| Unique regression total | 54 PASS, 0 FAIL, 0 BLOCKED |
| Additional sample pipelines | 2 PASS, both duplicate T36/T37 by image and trace |
| RTL syntax lint | PASS |

The PWM testbench includes exact `P=0xFFFF` timing over a full period,
`T=0xFF`, small periods, zero and maximum duty cases, a dead-time longer than
the high pulse interval, live period/duty updates, independent channels,
reset, disable/re-enable, and complementary non-overlap assertions. The CPU
integration test checks configuration writes, readable values, output
activity, and final disable.

The baseline T01–T40 comparisons demonstrate that original program traces
still match the stored reference suite. Timer/Counter standalone and
integration tests pass alongside them.

Generated VCDs:

- `sim/waves/tb_pwm_demo.vcd`
- `sim/waves/tb_dsd8_interrupt_top.vcd`

Curated GTKWave save files:

- `sim/waves/PWM_Basic.gtkw`
- `sim/waves/PWM_Complementary_Deadtime.gtkw`
- `sim/waves/PWM_Two_Channel.gtkw`
- `sim/waves/PWM_CPU_Configuration.gtkw`

Their selected paths were validated against the VCD headers, and waveform
testbenches assert the expected values. The GTKWave GUI itself was not
visually inspected in the reported run. No synthesis, formal property proof,
static timing analysis, FPGA deployment, or physical board/power-stage testing
was performed.

See [TESTING_REPORT.md](../../TESTING_REPORT.md) for the detailed test record and
[PWM_TECHNICAL_DEFENCE_GUIDE.md](./PWM_TECHNICAL_DEFENCE_GUIDE.md) for a
PWM-specific module and viva guide.

## 9. Demonstration procedure

From the project root in PowerShell:

1. Assemble the CPU integration demo:

   ```powershell
   python dsd8asm.py sim\interrupt_smoke.asm -o sim\interrupt_smoke.hex -v
   ```

2. Run the full verification:

   ```powershell
   python scripts/run_all.py
   ```

3. Generate the compact standalone and CPU integration waveforms:

   ```powershell
   python scripts/run_wave.py tb_pwm_demo --no-view
   python scripts/run_wave.py tb_dsd8_interrupt_top --no-view
   ```

4. Open each VCD with its matching `.gtkw` save file in GTKWave. For the
   curated presentation views, use the four `PWM_*.gtkw` files listed above.

5. Explain the port map, period/frequency equation, duty comparison, dead-time,
   CPU I/O path, Timer/Counter polling model, standards modes, and limits
   before describing it as a physical power controller. Accurate claim:
   **RTL-level PWM behavior passed the stated simulation tests**.

## 10. Likely viva questions and concise answers

**Q1. What is the DSD-8 data width and instruction width?**  
The datapath is 8 bits and each instruction word is 16 bits.

**Q2. Why is the PC 9 bits?**  
The instruction memory has 512 words; nine address bits cover `0x000` to
`0x1FF`.

**Q3. Why is this Harvard architecture?**  
Instruction memory and data memory are separate modules and separate address
spaces.

**Q4. How many registers are available to assembly?**  
Eight general-purpose 8-bit registers, `R0`–`R7`.

**Q5. How does an instruction execute?**  
The PC selects the instruction, the decoder separates its fields, the control
FSM sequences the datapath, and writeback commits results. I/O can add wait
cycles; retire indicates completion.

**Q6. What do Z, N, C, and V mean?**  
Zero result, result bit 7, carry/no-borrow, and signed overflow, respectively.

**Q7. What does carry mean after subtraction?**  
The ALU implements subtraction with two's complement; `C=1` means no borrow,
so unsigned `a >= b`.

**Q8. Does `CMP` write a register?**  
No. It performs subtraction for flags only.

**Q9. Are `MOV` and `NOT` CPU opcodes?**  
No. They are assembler forms expanded to existing `OR` and `XOR` operations.

**Q10. What is the difference between `IN`/`OUT` and `LD`/`ST`?**  
`IN`/`OUT` access the separate port I/O space. `LD`/`ST` access data memory.

**Q11. Why does the CPU need `io_ready`?**  
It lets a slow peripheral hold the I/O instruction until it can accept or
return data. `SLOW_ECHO` demonstrates this wait path.

**Q12. What is a sticky Timer/Counter flag?**  
It remains set until software clears it, recording that an enabled event
occurred; it is not an event count.

**Q13. Is this a hardware interrupt controller?**  
It is a timer/event flag and priority peripheral used by polling software.
There is no interrupt request connection, automatic CPU handler entry, or
vectoring.

**Q14. What does the vector base do?**  
It is stored and read back, but the CPU does not use it to jump to a handler.

**Q15. Why use a 16-bit PWM phase count?**  
It represents the full programmed period range through `0xFFFF`.

**Q16. How do you calculate PWM frequency?**  
The counter visits P phase values, so `T=P/f_clk` and `f_pwm=f_clk/P`.

**Q17. How does duty control the high-side output?**  
For `0<D<P`, the comparator requests high when `phase_count < D`.

**Q18. What happens when duty is zero?**  
Both complementary outputs stay low.

**Q19. What is the purpose of dead-time?**  
The RTL inserts an all-low interval between requested polarity changes. It
models non-overlap in the logic outputs; physical hardware still requires
appropriate drivers and protection.

**Q20. Is the resulting high time exactly D when dead-time is enabled?**  
No. In stable intermediate operation, high active time is `D-T` and low
active time is `P-D-T`, if T is shorter than both intervals.

**Q21. Are the PWM channels independent?**  
Yes. Each has separate configuration registers, phase/dead-time state, enable
bit, and output pair.

**Q22. How does the CPU configure PWM without a special instruction?**  
It uses existing `LDI` and `OUT` operations. The wrapper decodes the port and
the PWM controller writes its addressed register.

**Q23. Are the period and duty writes atomic?**  
No. Low and high bytes are separate writes. Configure while disabled when
transient combinations matter.

**Q24. What defect was fixed in live period updates?**  
When a period was shortened below the phase count, equality-only wrap could
wait until counter overflow. The `>= period-1` condition restarts phase at
zero on the next clock.

**Q25. What does reset do to PWM? Is it asynchronous?**  
It clears configuration and outputs synchronously on a rising clock edge. It
is not an asynchronous safety shutdown.

**Q26. Which HDL/simulator modes are used?**  
The unit/lint flows use Icarus `-g2012` (IEEE 1800-2012 generation); baseline
conformance uses `-g2005` (IEEE 1364-2005 generation).

**Q27. What did lint verify?**  
The supported lint command syntax-checked the RTL with Icarus. It did not
prove formal correctness, synthesis quality, timing closure, or safety.

**Q28. What do the 40 conformance tests show?**  
The baseline programs' RTL retire traces match their stored golden traces for
the tested cases.

**Q29. What is not verified?**  
GTKWave GUI appearance, synthesis, formal completeness, static timing,
FPGA deployment, analog output, gate-driver interlocking, and physical
inverter behavior are not verified.

**Q30. What is the safest accurate project claim?**  
The two-channel PWM behavior, register interface, CPU configuration/readback,
and stated simulation cases passed RTL-level verification; physical hardware
safety and implementation are not established.

## 11. Related documentation

- [README.md](../../README.md) — project quick start and overview.
- [final.md](../../final.md) — architecture and programmer-visible ISA details.
- [doc/interrupt_addon.md](../../doc/interrupt_addon.md) — add-on register
  reference.
- [TESTING_REPORT.md](../../TESTING_REPORT.md) — detailed test results.
- [PWM_TECHNICAL_DEFENCE_GUIDE.md](./PWM_TECHNICAL_DEFENCE_GUIDE.md) — PWM
  signal/register walkthrough and focused viva questions.
