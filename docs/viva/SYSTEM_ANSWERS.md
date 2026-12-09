# Whole-system viva answers and no-notes drills

These are preparation materials, not evidence that a student attended or passed. Every member must understand every subsystem and then explain personally confirmed work. Read the [design report](../../doc/DESIGN_REPORT.md), [verification report](../../doc/VERIFICATION_REPORT.md), [demonstrations](../DEMONSTRATIONS.md) and actual RTL first. Hide this sheet during the timed rehearsal.

| Examiner prompt | Short technical answer | Show the proof |
| --- | --- | --- |
| Why 8-bit with 9-bit PC/16-bit IR? | Arithmetic operands/results and general registers are 8-bit. Address and instruction widths serve different jobs. | CPU/RF/ALU ports |
| Trace LDI R1,5 | `1205`: opcode 1, rd 1, immediate 05. FETCH captures ROM/IR; WB writes 05; flags unchanged. | Minimal 12-edge run |
| Trace ADD R3,R1,R2 | `4650` selects 05 and 03; ALU result 08; WB writes R3=08, ZNCV=0000 at 115 ns in the minimal program. | VCD/edge record |
| Why does CMP not write a register? | Opcode B enables flags only. Discard the subtraction byte; rf_we stays 0. | Controller CMP case |
| Carry after subtraction? | Ninth bit of `a+(~b)+1`. C=1 means no unsigned borrow: a≥b. | ALU and carry cases |
| What is signed overflow? | ADD: equal input signs, different result sign. SUB/CMP: different input signs, result sign different from A. | 7F+01, 80−01 |
| Is BMI signed less-than? | Not generally. Signed A<B needs N xor V; overflow can invert the apparent sign. | Public C29 boundary pairs |
| SHR on negative data? | Logical: 80→40; zero enters bit 7, old bit 0 becomes C. Arithmetic shift must be constructed. | C20/C22 |
| Two hundred wait clocks? | IO_WAIT holds IR, PC, RF, RAM, flags and request stable. Accept at a rising edge with ready=1; latch the IN byte. | Handshake bench/controller |
| Why latch IN separately? | Data is owed only on the accepting edge. RX read-to-clear or another volatile responder may change immediately afterwards. | Historical A6/DE defect |
| Does OUT retire at its bus write? | Peripheral acceptance occurs in EXECUTE/IO_WAIT; CPU retirement occurs later in WB. One instruction still produces one trace. | Current transfer VCD |
| ST operand asymmetry? | Address from rs1, data from the rd field in Format M. OUT also uses rd for its data. | rf_ra2_mux |
| Can I/O alter RAM or flags? | It uses separate port space. IN/OUT enable neither RAM nor flag writes. | C33/C35/UART scoreboards |
| Standard UART contract? | TX 20 ignores busy writes; an accepted RX 21 read clears valid; status 22 has busy/valid in bits 0/1. | Independent Hi! decoding |
| Why a serial shell? | The frozen top has no UART pins. Preserve it, expose RX/TX in an additional wrapper and request instructor clarification. | R21 exception |
| Standard versus optional timer? | 30/31 is a byte free-running counter with enable/clear. 50–5F is the optional dual 16-bit event system. | Coexistence bench |
| Hex display? | Value 10 is decoded to active-low abcdefg; enable 11 bit n gates digit n. Polarity and scan division are documented choices. | All glyphs and masks |
| PWM duty versus high time? | For T=0 and 0<D<P, high fraction is D/P. With sufficient stable intervals: high D−T, low P−D−T, both-off 2T. D=0 blanks both. | P12/D5/T2 counts 3/5/4 |
| Trace the CPU-to-PWM write | PC001 contains E161, `OUT 0x61,R0`. The request is accepted at 75 ns with port61/data10/ready1; the instruction retires at85 ns. PC013/ED60 enables both at615 ns and retires at625 ns. | Integrated clock ledger and VCD |
| What does the integrated program configure? | A=P16,D6,T1; B=P24,D9,T2; enable mask03. The eleven readbacks are stored in RAM F0–FA. | `interrupt_smoke.asm`, F0–FA memory writes |
| What do those integrated outputs measure? | A: 5 high, 9 low, 2 both-off clocks per16-clock period. B: 7 high, 13 low, 4 both-off per24-clock period. | Raw `tb_dsd8_interrupt_top` VCD |
| Is the conventional PWM picture proof? | No. It explains a counter/comparator model. The checked-in RTL and VCD establish this implementation's actual outputs. | Conceptual diagram versus integrated capture |
| Does 160 ns establish the FPGA period? | No. It is16 cycles in this simulation at a10 ns testbench clock. No board clock, pin constraint or physical measurement is supplied. | Simulation timescale and limitations |
| PWM independent from CPU? | Separate clocked phase engines continue while the CPU retires timer-polling instructions. | 52-edge/17-retirement capture |
| Is there an ISR? | No. Software polls 58, branches, reports and clears 59. No CPU IRQ pin, stack or automatic vector entry exists. | Top wiring |
| What proves conformance? | Compare all ten retirement fields with the unchanged reference; check RAM/peripheral side effects separately. Private grading remains unrun. | Legacy/public archives |
| R24/R25 proof? | 12,000 valid random trials plus 200 directed; all eight opcode bins and both operand corner counts reported. Not exhaustive. | Raw ALU coverage |
| What did synthesis add? | It caught ROM initialization defects missed by RTL simulation. Seven targets and 46 netlist executions now pass. | Retained failures/current netlists |
| Are 9101 cells FPGA utilization? | No: generic bit cells, without LUT/BRAM mapping, placement, routing, timing or power measurement. | Synthesis flow |
| Add ADDI? | There is no free opcode. Permission and encoding, assembler, reference, decoder, control, datapath, test and documentation changes are needed. | Specification §3.2 |
| Why cannot a taken self-branch escape? | It changes no flags/registers and repeats the same predicate. Without reset or IRQ it cannot escape. T26 needs clarification. | Matrix qualification |

## Ten-minute closed-note rehearsal

0:00–1:00: model and widths; 1:00–3:00: a randomly chosen instruction through actual RTL; 3:00–4:00: flags, memory and branches; 4:00–5:00: accepting I/O edge and UART; 5:00–6:00: PWM/event separation; 6:00–7:00: trace/ALU coverage; 7:00–8:00: one genuine bug; 8:00–9:00: CPI/synthesis limits; 9:00–10:00: examiner-selected troubleshooting and personally confirmed work. The partner asks unpredictable follow-ups. Repeat until the student can explain without reading.

For a concrete personal contribution, supply file/revision/test,what you changed or reviewed,expected versus actual signal,andone limitation. Do not substitute these prepared answers for an invented first-person reflection.
