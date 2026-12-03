# Clock-level engineering supplement

**Sukkur IBA University, Pakistan · Digital System Design**

**TrySync DSD-8 · Muhammad Zuhaib, Farooq Ahmed, Abdul Wasia**

Measured 2026-12-03. See the [per-edge ledger](evidence/clock-cycles.md), [machine record](evidence/clock-level.json), [existing execution notebook](execution.html), and [module atlas](modules.html).

## 1. Explain the implemented machine

| Question | Actual hardware answer | Source |
|---|---|---|
| Why 8-bit? | General-purpose registers, ALU operands/results, RAM bytes, immediate data and I/O data are eight bits wide. This describes the principal **data** width, not every signal or the number of clocks per instruction. | [CPU](../rtl/dsd8_cpu.v), [ALU](../rtl/alu.v) |
| Why a 9-bit PC? | It selects one of 2^9 = 512 **instruction words**, addresses 000–1FF. Increment is +1 word; taken branches load the absolute IR[8:0] target. | [PC](../rtl/prog_counter.v) |
| Why 16-bit instructions? | Opcode and operand/address fields share a 16-bit encoded word. For example, R-format is 4 opcode + 3 destination + 3 source1 + 3 source2 + 3 reserved bits. Instruction width does not set arithmetic width. | [Decoder](../rtl/instr_decoder.v) |
| Why 512 ROM words? | `reg [15:0] mem [0:511]` is indexed by the 9-bit address. Capacity is 8192 bits = 1024 bytes, but the CPU addresses words, not those individual bytes. | [ROM](../rtl/instr_memory.v) |
| Why 256 RAM bytes? | `reg [7:0] mem [0:255]` is indexed by an 8-bit register value: 2^8 byte addresses. Harvard instruction and data spaces are separate, as is I/O port space. | [RAM](../rtl/data_memory.v) |
| How do eight registers operate? | `regs[0:7]` has two asynchronous read selectors and one rising-edge write port. All eight registers, including R0, are writable and reset to zero. Before a simultaneous write edge, a read observes the old value. | [RF](../rtl/register_file.v) |
| How does the ALU connect? | Read port 1 drives ALU A; read port 2 drives B. A single 9-bit arithmetic expression implements ADD, SUB and CMP. ALU/RAM/immediate/accepted-IN feed a four-input writeback mux. | [CPU](../rtl/dsd8_cpu.v), [ALU](../rtl/alu.v) |
| Who controls execution? | A five-state FSM latches opcode/condition at FETCH. The IR decoder is combinational. WB selects architectural write enables and retirement. ROM opcode/condition bypass the old IR during FETCH. | [Controller](../rtl/control_unit.v) |
| How do branches change PC? | Only the retiring WB edge advances or loads PC. BNE tests stored Z=0; taken loads the absolute target, otherwise PC+1. HLT holds its own PC and retires once. | [Controller](../rtl/control_unit.v), [PC](../rtl/prog_counter.v) |
| How does CPU I/O work? | IN/OUT encode an independent 8-bit port. EXECUTE/IO_WAIT hold the request until ready at an edge. OUT commits its peripheral effect on that accepting edge; IN latches the accepted byte and writes RF on the later WB edge. | [CPU](../rtl/dsd8_cpu.v), [bus](../rtl/io_bus.v), [extended wrapper](../rtl/dsd8_interrupt_top.v) |

### Schematics matching the source

![Complete CPU datapath](assets/datapath.svg)
![Actual five-state FSM](assets/fsm.svg)
![CPU and peripheral integration](assets/peripherals.svg)

The following detail diagrams expand the existing system schematics; they are source-level schematics, not synthesized netlists.

```mermaid
flowchart LR
    IR[IR fields] -->|rs1 3 bits| A[RF read selector 1]
    IR -->|rs2 or rd for ST/OUT| B[RF read selector 2]
    BANK[Eight writable 8-bit registers] --> A
    BANK --> B
    A -->|8-bit operand| ALU
    B -->|8-bit operand| ALU
    ALU -->|8-bit result| WB[WB mux: ALU / RAM / imm8 / io_sample]
    WB -->|wd; wa=rd; rf_we at rising edge| BANK
    A -->|8-bit RAM address| RAM[256 x 8 RAM]
    B -->|ST write byte| RAM
    RAM -->|asynchronous read| WB
    B -->|OUT byte| PORT[I/O bus]
    PORT -->|IN accepted on rd and ready| SAMPLE[8-bit io_sample register]
    SAMPLE --> WB
```

```mermaid
flowchart LR
    A[A 8 bits] --> SUM[9-bit shared add expression]
    B[B 8 bits] --> BMUX[B or bitwise NOT B]
    SUB[op is SUB or CMP] --> BMUX
    SUB -->|carry in| SUM
    BMUX --> SUM
    A --> LOGIC[AND / OR / XOR / logical shifts]
    B --> LOGIC
    SUM --> MUX[opcode-selected 8-bit result]
    LOGIC --> MUX
    MUX --> ZN[Z: result equals 0; N: result bit 7]
    SUM --> CV[C: carry or no borrow; V: signed overflow]
    ZN --> FLAGS[ZNCV register: WB flags_we only]
    CV --> FLAGS
```

Memory wiring: PC[8:0] → ROM[0:511][15:0] → IR; RF.rs1[7:0] → RAM[0:255][7:0]. ROM initializes once from HEX and reads combinationally. RAM reads combinationally and writes on WB's rising edge; reset clears every byte. There is no runtime ROM write port. [All actual module pins and reset behavior](modules.html) and the [ISA/control table](execution.html) remain the primary detailed reference.

## 2. Demonstrations A and B: exact minimal LDI/ADD program

[Assembly](../sim/ldi_add.asm) → [512-word padded HEX](../sim/ldi_add.hex) → [real Icarus capture](assets/waveforms/viva-add.vcd.gz) → [edge ledger](evidence/clock-cycles.md).

```asm
LDI R1, 5       ; 000: 1205 = 0001 | 001 | 0 | 00000101
LDI R2, 3       ; 001: 1403
ADD R3, R1, R2  ; 002: 4650 = 0100 | 011 | 001 | 010 | 000
HLT            ; 003: F000
```

![ROM, decoder, FSM, ALU and real writeback](assets/waveforms/viva-add.svg)

| Instruction | FETCH edge | EXECUTE edge | WB edge and actual effect |
|---|---|---|---|
| LDI R1,5 | 35 ns: PC=000, ROM=1205; IR captures 1205; opcode=1, rd=1, imm8=05 after settling | 45 ns: EXECUTE→WB; RF remains unchanged at this edge | **55 ns**: rf_we=1, wb_sel=2, wa=1, wd=05; R1 receives 05, PC→001 |
| LDI R2,3 | 65 ns: ROM/IR=1403 at PC=001 | 75 ns | **85 ns**: R2 receives 03, PC→002 |
| ADD R3,R1,R2 | 95 ns: ROM/IR=4650 at PC=002, opcode=4, rd=3, rs1=1, rs2=2 | 105 ns: A=05, B=03, ALU=08 | **115 ns**: wb_sel=0, rf_we=1, flags_we=1; R3 receives 08; **Z=N=C=V=0**; PC→003 |
| HLT | 125 ns: F000 | 135 ns | **145 ns**: one retirement, no writes, PC holds 003; state→HALTED |

This is **12 active edges / 4 retired instructions = 3.00 CPI**, not 4 clocks. RF values in the JSON are reconstructed from real RTL retirement writes and cross-checked against the course reference model; the actual ALU read ports independently expose the loaded 05 and 03. Arrays are not portrayed as direct VCD probes. The older walkthrough has an extra `LDI R0,0x2A`, so its corresponding LDI/ADD writes remain at 85/145 ns. Do not combine those time axes.

## 3. Demonstration C: three-iteration CMP/BNE loop

The existing [assembly](../sim/compare_loop.asm) was recaptured on the real ROM/top wrapper with reset released on a falling edge: [new VCD](assets/waveforms/viva-loop.vcd.gz). This avoids using the legacy conformance harness's reset-release race for cycle measurement. The existing [branch waveform](assets/waveforms/branch_loop.svg) is a separate older capture of the same program.

| PC | HEX | Instruction |
|---|---|---|
| 000 | 1203 | LDI R1,3 |
| 001 | 1400 | LDI R2,0 |
| 002 | 1601 | LDI R3,1 |
| 003 | 4498 | ADD R2,R2,R3 |
| 004 | 5258 | SUB R1,R1,R3 |
| 005 | B040 | CMP R1,R0 |
| 006 | D203 | BNE 003 |
| 007 | F000 | HLT |

| Iteration | R2 after ADD / edge | R1 after SUB / edge | CMP commit; ZNCV | BNE commit; next PC |
|---|---|---|---|---|
| 1 | 01 / 145 ns | 02 / 175 ns | 205 ns; 0010 | 235 ns; taken →003 |
| 2 | 02 / 265 ns | 01 / 295 ns | 325 ns; 0010 | 355 ns; taken →003 |
| 3 | 03 / 385 ns | 00 / 415 ns | 445 ns; 1010 | 475 ns; not taken →007 |

CMP computes R1−R0, commits flags but never enables RF writes. R0 remains its reset zero. The decrement already sets Z on the final iteration; CMP explicitly recomputes it. HLT retires at 505 ns. All **16 retirement records** match the course functional model; **48 active edges**, zero stalls, CPI=3.00. Every intermediate RF snapshot and all FETCH/EXECUTE/WB edges are in the [ledger](evidence/clock-cycles.md).

## 4. Demonstrations D and E: RAM and delayed I/O

Reuse the verified [walkthrough](../sim/walkthrough.asm), not another implementation.

* **ST:** `005:3800 ST [R0],R4` selects address R0=2A and byte R4=05 through the second-read-address mux. FETCH 185 ns → EXECUTE 195 ns → **WB 205 ns** with dmem_we=1; RAM[2A] becomes 05 at that edge.
* **LD:** `006:2A00 LD R5,[R0]` fetches at 215 ns, executes at 225 ns, and at **235 ns** writes RAM[2A]=05 to R5 via wb_sel=1. The asynchronous read does not itself modify RAM. [Real memory waveform](assets/waveforms/memory.svg).
* **OUT:** `00A:EB40 OUT 0x40,R5` fetches at 305 ns. The **315 ns EXECUTE accepting edge** stores 05 in the echo peripheral; CPU WB retires OUT at 325 ns without an RF write.
* **IN:** `00B:EC40 IN R6,0x40` fetches at 335 ns. Ready is low at 345, 355, 365 and 375 ns. EXECUTE enters IO_WAIT; PC/IR/request hold. **385 ns** accepts 05 into io_sample; **395 ns WB** writes it into R6. [Real delayed-I/O waveform](assets/waveforms/transfer.svg).
* **Peripheral output:** `00E:ED02 OUT 0x02,R6` eventually accepts 05 at **455 ns**, updating the LED latch; an additional stalled request edge accounts for the fifth stall in this program. [Actual final-output waveform](assets/waveforms/halt.svg). The [volatile-response bench](assets/waveforms/response.svg) additionally checks that a later idle-bus DE cannot replace the accepted A6.

The [ledger](evidence/clock-cycles.md) includes port, data, ready, state, RF writes, flags, RAM writes and settled LEDs on **all 47 walkthrough edges**. Reading it across supplies Assembly → HEX → FETCH → EXECUTE/WAIT → WRITEBACK → actual result for each instruction.

## 5. Clock cycles, instruction cycles and CPI

The testbench toggles clk every 5 ns: period = 10 ns, simulated frequency = 100 MHz. A clock cycle is the interval between successive rising edges. The instruction cycle includes FETCH, EXECUTE, any IO_WAIT edges and WRITEBACK. Decode and the ALU are combinational paths, not additional clock states. With no stall an instruction occupies three clock intervals/active sampling edges; the numerical difference between its first and last sampling timestamps spans only two periods. Count the edges rather than dividing that difference by the period.

The controller asserts retire in WB; the **ending rising edge** commits it. A request stalled with ready low adds an edge. The final IO_WAIT edge with ready high accepts data and is **not** itself a stalled-request edge. A timer polling branch is a retired instruction, not a bus stall. CPU data width and instruction latency are independent design choices.

| Program | Active execution edges | Instructions retired, including HLT | Stalled request edges | Measured CPI |
|---|---|---|---|---|
| Exact LDI/ADD | 12 | 4 | 0 | 3.000000 |
| Three-iteration loop | 48 | 16 | 0 | 3.000000 |
| Walkthrough | 47 | 14 | 5 | 3.357143 |
| Multiply | 153 | 51 | 0 | 3.000000 |
| Popcount | 132 | 44 | 0 | 3.000000 |
| Bubblesort | 1434 | 478 | 0 | 3.000000 |
| T34 echo | 14 | 4 | 2 | 3.500000 |
| Timer/PWM smoke | 225 | 75 | 0 | 3.000000 |

The original six-profile [dataset](evidence/performance.json) is unchanged numerically; two supplementary teaching runs are reported separately. Reset and post-halt observation are excluded. Current bottlenecks are serialized three-state execution, software loop instruction count and global echo busy stalls. Prefetch, port-local busy or optimized assembly would need new measured traces before any speedup claim.

## 6. Direct proof of autonomous PWM during timer polling

![CPU retirement, timer count and both PWM engines in one real capture](assets/waveforms/concurrent-pwm.svg)

This figure uses **one integrated RTL capture**, not two juxtaposed experiments. CPU → LDI → RF byte → OUT → base-ready-qualified strobe → port decoder → PWM register bank → independent phase counter → comparator → dead-time/output registers. The source is [dsd8_interrupt_top](../rtl/dsd8_interrupt_top.v) and [pwm_controller](../rtl/pwm_controller.v).

The parser measures the interval **1665–2175 ns**, from the first timer-threshold write through software event clearing: **52 active edges**, **17 instruction retirements**, **zero PWM configuration writes**. Timer A is enabled at the setup of 36 of those edges. The CPU retires two status IN instructions, two ANDs and both taken/not-taken polling branches while both PWM phase counters advance on every edge.

| Concurrent channel | Configuration P/D/T | Actual high rises within measured interval | Actual full periods | Measured both-off gaps |
|---|---|---|---|---|
| A | 16 / 6 / 1 | 1755, 1915, 2075 ns | 160, 160 ns = 16 clocks | Six complete gaps, each 1 clock |
| B | 24 / 9 / 2 | 1845, 2085 ns | 240 ns = 24 clocks | Five complete gaps, each 2 clocks |

For each observed active edge, phase_after = (phase_before+1) mod P. The checker tests non-overlap at **every recorded output change after the first synchronous reset edge**, not just a sampled subset. This is digital simulation evidence of autonomy and complementary non-overlap. It does not imply analog voltage, motor drive or FPGA timing closure.

### Period-255 sweep and reconfiguration

Both channels have **16-bit period/duty**, **8-bit dead-time** and independent enable bits. With P>0 the comparator requests high when D≠0 and (D≥P or phase<D). D=0 intentionally holds **both** outputs off. For 0<D<P and zero dead-time, high fraction is D/P; D=128 at P=255 is **128/255 = 50.196…%**, rather than exactly 50%. P is a length of 255 clocks (0…254), not an inclusive 0…255 terminal count.

| P=255, T=0 | Measured high / low / both-off clocks | Measured duty |
|---|---|---|
| D=0 | 0 / 0 / 255 | 0.0% |
| D=64 | 64 / 191 / 0 | 25.1% |
| D=128 | 128 / 127 / 0 | 50.2% |
| D=191 | 191 / 64 / 0 | 74.9% |
| D=255 | 255 / 0 / 0 | 100.0% |

[All five measured waveforms](execution.html#pwm-duty), [VCD-derived counts](evidence/pwm-duty-sweep.json), [live change waveform](assets/waveforms/live.svg), [disable waveform](assets/waveforms/disable.svg), and [register map](index.html#addons). At the simulated 10 ns clock, P=255 gives 2.55 µs or approximately 392.157 kHz. Nonzero dead-time removes high/low pin-active time from the comparator's requested duty; it is not a simple inverter. Live byte writes are not shadow-latched: disable before multi-byte reconfiguration for coherence. Reset and disable drive both pins low on a synchronous channel edge.

## 7. Separate timer/event explanation

[Timer RTL](../rtl/interrupt_controller.v) has two 16-bit counts and thresholds. Ports 50/51 and 54/55 read/write counts; 52/53 and 56/57 write thresholds. 5C enables/modes/loads the two counters. Count-up runs modulo 65536 and creates a sticky event on an enabled threshold match; it does not automatically reload. Count-down can load the threshold, decrement to zero, raise its enabled event and disable itself. The 5C control write pauses that cycle's automatic counting.

5A programs source enables; event creation is gated by those enables. 58 reads raw sticky flags plus enabled-pending bit 4; 59 is write-one-to-clear. 5B reads fixed-priority source ID (A, B, event, manual); source 0 requires checking pending to distinguish A from none. 5D/5E trigger software events. Masking an existing flag does not clear it; disabling a timer does not clear it either.

In the smoke program the timer enable OUT is accepted at 1815 ns; status IN accepts 00 at 1845 ns and 11 at 1965 ns. Software executes AND/BEQ, reports LED=A5 at 2115 ns, and clears A's event at 2175 ns. [Timer count/match/W1C waveform](assets/waveforms/timers.svg), [polling waveform](assets/waveforms/poll.svg), [priority waveform](assets/waveforms/priority.svg). The stored vector nibble has no path to CPU interrupt entry: **there is no CPU IRQ input, ISR, vector dispatch or automatic context save**.

## Reproduce

```powershell
python scripts/build_evidence.py
python scripts/build_clock_evidence.py
python scripts/render_report.py
python scripts/validate_report.py
python scripts/run_wave.py tb_dsd8_top --asm ldi_add --no-view
python scripts/run_wave.py tb_dsd8_top --asm compare_loop --no-view
```

The final two commands produce ordinary `.vcd`/`.gtkw` files for live inspection. Retained originals and JSON hashes support offline rechecking. The supplementary captures do not inflate the 58-case baseline ledger.
