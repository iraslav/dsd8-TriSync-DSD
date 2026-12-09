# Actual PowerPoint text extraction

Source: `docs/reference/DSD8_PWM_Project_Presentation.pptx`

## ppt/slides/slide1.xml
DIGITAL SYSTEM DESIGN  |  PROJECT PRESENTATION
TrySync DSD-8
Processor + PWM Add-on
An RTL-level processor system with software-polled timer events and two independent complementary PWM channels.
CPU
TIMER
PWM
Verified in simulation  |  54 unique tests passed  |  Hardware implementation not claimed
01

## ppt/slides/slide2.xml
PROJECT OVERVIEW
Agenda
The presentation follows the design from the original CPU through add-ons and verification.
TrySync  |  RTL simulation project  |  Not physical inverter validation
02
01
Project scope and architecture
02
CPU datapath, ISA and control FSM
03
Timer/Counter and polling vs ISR
04
PWM channels, registers and timing
05
CPU-to-peripheral integration
06
Verification, waveforms and results
07
Standards, limitations and conclusion

## ppt/slides/slide3.xml
PROJECT OVERVIEW
Project scope and objectives
Three distinct parts: frozen baseline processor, Timer/Counter event add-on, and PWM add-on.
TrySync  |  RTL simulation project  |  Not physical inverter validation
03
Original processor
8-bit datapath
16-bit instructions
9-bit program counter
Baseline CPU and I/O preserved
Timer/Counter events
Ports 0x50?0x5F
Two 16-bit counters
Sticky event flags
Software polling; no auto-vectoring
Two-channel PWM
Ports 0x60?0x6A
Independent A/B settings
Complementary logic outputs
Programmable dead-time
Goal: demonstrate a complete processor system and verify its behavior with module tests, CPU integration, golden traces, and RTL syntax checks.
RTL / SIMULATION SCOPE

## ppt/slides/slide4.xml
ARCHITECTURE
System architecture block diagram
Existing CPU I/O signals are decoded by the optional wrapper; each add-on has a separate address range.
TrySync  |  RTL simulation project  |  Not physical inverter validation
04
Instruction memory
512 ? 16
DSD-8 CPU
PC ? decoder ? control ? ALU
registers ? flags ? I/O interface
Data memory
256 ? 8
instr
LD / ST
dsd8_interrupt_top
Address decode + read-data mux
Standard I/O bus
switches ? buttons ? LEDs ? display
Timer / Counter
0x50?0x5F  ?  polled status flags
PWM controller
0x60?0x6A  ?  A/B output pairs
The baseline dsd8_top remains available separately and does not include these optional add-ons.
Decoded peripheral routes

## ppt/slides/slide5.xml
PROCESSOR CORE
Inside the DSD-8 CPU
The control FSM coordinates the datapath; the retire interface supports trace-based verification.
TrySync  |  RTL simulation project  |  Not physical inverter validation
05
Program counter
9-bit address
Instruction decoder
opcode + fields
Control unit
5-state FSM
Register file
8 ? 8-bit
ALU
8-bit operations
Flags register
Z, N, C, V
Data memory
256 ? 8 bytes
Writeback mux
ALU / memory / I/O
Instruction memory is 512 ? 16. Data memory is 256 ? 8. Register-file reads are combinational; writes and architectural state updates are clocked.

## ppt/slides/slide6.xml
PROCESSOR CORE
Instruction set and execution flow
Every instruction is 16 bits; I/O instructions may wait for a peripheral.
TrySync  |  RTL simulation project  |  Not physical inverter validation
06
Opcode
Instruction groups
Function
0x0?0x3
NOP, LDI, LD, ST
Control / immediate / memory
0x4?0x8
ADD, SUB, AND, OR, XOR
Arithmetic and logic
0x9?0xB
SHL, SHR, CMP
Shifts and flags-only compare
0xC?0xD
JMP, conditional branches
Program flow
0xE?0xF
IN, OUT, HLT
I/O and stop
MULTI-CYCLE CONTROL FSM
FETCH
EXECUTE
IO_WAIT
WRITEBACK
HALTED
IO_WAIT repeats until io_ready = 1. HLT transitions to HALTED until reset.

## ppt/slides/slide7.xml
PROCESSOR CORE
Port I/O is separate from data memory
IN and OUT access the port bus; LD and ST access the 256-byte data memory.
TrySync  |  RTL simulation project  |  Not physical inverter validation
07
Port
Access
Function
0x00
Read
Switches
0x01
Read
Buttons
0x02
Write
LEDs
0x10 / 0x11
Write
Seven-segment value / digit enables
0x40
R/W
Delayed SLOW_ECHO test peripheral
0x50?0x5F
R/W
Timer/Counter event add-on
0x60?0x6A
R/W
PWM registers
IN Rd, port
Read selected peripheral data into Rd.
OUT port, Rs
Present Rs as write data to the selected port.
These are I/O-mapped registers, not addresses in ordinary data memory.

## ppt/slides/slide8.xml
OPTIONAL PERIPHERAL
Timer/Counter event add-on
Two counters and sticky flags are exposed through ports 0x50?0x5F.
TrySync  |  RTL simulation project  |  Not physical inverter validation
08
Port
Purpose
0x50?0x51
Timer A count low/high
0x52?0x53
Timer A threshold low/high
0x54?0x55
Timer B count low/high
0x56?0x57
Timer B threshold low/high
0x58
Flags [3:0], enabled-pending bit 4
0x59
Write-one-to-clear flags
0x5A?0x5C
Enable/vector storage and timer controls
0x5D?0x5E
Software/manual source triggers
Program configures timer
Counter / threshold / enable
Timer match sets sticky flag
Only if source enable is set at event time
CPU polls 0x58, handles, clears 0x59
No automatic CPU interrupt entry

## ppt/slides/slide9.xml
INTERRUPT MODEL
ISR: what it means?and what this design implements
Be precise in the viva: the current add-on is polling-based, not a hardware ISR subsystem.
TrySync  |  RTL simulation project  |  Not physical inverter validation
09
Typical hardware interrupt service
Peripheral IRQ ? CPU saves context ? vector/ISR ? service ? return
Implemented DSD-8 flow
Timer flag ? software reads status ? branch/poll loop ? clear flag
A real ISR normally requires:
Hardware interrupt request path into CPU
CPU save/restore or defined context convention
Interrupt entry/vector selection and return mechanism
Current project behavior:
No CPU interrupt input or automatic entry
0x5A vector base is stored/read back only
Timer/event flags are serviced by ordinary IN/branch/OUT
Accurate wording: ?software-polled timer/event peripheral?; do not claim ?ISR implemented.?

## ppt/slides/slide10.xml
PWM ADD-ON
Two independent complementary PWM channels
The wrapper decodes 0x60?0x6A; each channel has independent timing state and outputs.
TrySync  |  RTL simulation project  |  Not physical inverter validation
10
CPU I/O signals
port ? data ? rd/wr
pwm_controller
Register decode + readback
pwm_channel A
period / duty / dead-time
pwm_channel B
separate counter / state
A high / A low
complementary outputs
B high / B low
complementary outputs
Port(s)
Register
0x60
Enable A bit 0, B bit 1
0x61?0x62 / 0x63?0x64
A period / A duty, low byte then high byte
0x65
A dead-time in clocks
0x66?0x67 / 0x68?0x69
B period / B duty, low byte then high byte
0x6A
B dead-time in clocks
All configuration bytes are readable. 16-bit writes are separate and not atomic; configure while disabled when needed.

## ppt/slides/slide11.xml
PWM TIMING
PWM frequency, duty and dead-time
For P > 0, phase_count visits 0 through P?1, so one PWM period is P clock cycles.
TrySync  |  RTL simulation project  |  Not physical inverter validation
11
T_pwm = P / f_clk
f_pwm = f_clk / P
When 0 < D < P and T < min(D, P?D):
High active = D?T   |   Low active = P?D?T   |   Blanking = 2T
Illustrative 1 MHz clock ? demonstration channel B: P=12, D=5, dead-time T=2
0
LOW
1
BLANK
2
BLANK
3
HIGH
4
HIGH
5
HIGH
6
BLANK
7
BLANK
8
LOW
9
LOW
10
LOW
11
LOW
B output
f = 1 MHz / 12 = 83.33 kHz. With T=2, the steady-state pattern has 3 high, 5 low, and 4 blank clocks per period.
If dead-time is as long as an active interval, that side?s pulse can disappear. These are RTL logic levels, not gate-driver safety guarantees.

## ppt/slides/slide12.xml
INTEGRATION
CPU-to-PWM configuration path
No new instruction was added: the demo uses existing LDI, OUT, IN and ST operations.
TrySync  |  RTL simulation project  |  Not physical inverter validation
12
Assembly
LDI R0, 0x10
OUT 0x61, R0
CPU
Fetch ? decode ? control
io_port / io_wdata / io_wr
Wrapper
Decode 0x60?0x6A
Select PWM readback
PWM block
Update register byte
Run phase + dead-time
Pins
pwm_a_high/low
pwm_b_high/low
Demo configuration
Channel
Period
Duty count
Dead-time
A
16 clocks
6 clocks
1 clock
B
24 clocks
9 clocks
2 clocks
The assembly reads registers back with IN, stores bytes at DMEM 0xF0?0xFA, polls Timer A, updates LEDs to 0xA5, clears the flag, disables PWM, then halts.

## ppt/slides/slide13.xml
TESTING
Verification strategy and coverage
Focused module benches are combined with full-program golden-trace comparisons.
TrySync  |  RTL simulation project  |  Not physical inverter validation
13
Unit / integration tests
14 benches
CPU + add-ons
Baseline conformance
40 programs
DUT trace vs golden trace
Toolchain pipelines
2 samples
assemble ? simulate ? compare
PWM-focused edge cases include:
P=0xFFFF full-period check; T=0xFF maximum dead-time; P=1 and P=2 small periods
Zero / maximum duty, long dead-time pulse suppression, independent channels
Live period/duty writes, reset while active, enable/disable, CPU register readback
Regression result: 54 unique PASS ? 0 FAIL ? 0 BLOCKED ? RTL lint PASS
2 sample pipelines also PASS; their images/traces duplicate T36 and T37, so they are not counted twice.

## ppt/slides/slide14.xml
SIMULATION EVIDENCE
Waveform demonstrations
Generated VCDs and curated save files are available; visual GUI review should be done before taking screenshots.
TrySync  |  RTL simulation project  |  Not physical inverter validation
14
View
VCD
GTKWave layout
Basic PWM
tb_pwm_demo.vcd
PWM_Basic.gtkw
Complementary dead-time
tb_pwm_demo.vcd
PWM_Complementary_Deadtime.gtkw
Independent A/B
tb_pwm_demo.vcd
PWM_Two_Channel.gtkw
CPU I/O configuration
tb_dsd8_interrupt_top.vcd
PWM_CPU_Configuration.gtkw
Run from the project root in PowerShell
python scripts\run_all.py
python scripts\run_wave.py tb_pwm_demo --no-view
python scripts\run_wave.py tb_dsd8_interrupt_top --no-view
Open the generated VCD with its matching .gtkw file. Confirm period, duty, both-low dead-time, no complementary overlap, and CPU register writes/readback.

## ppt/slides/slide15.xml
TOOLS & REFERENCES
HDL standards and technical references
Tool modes are reported as configured; a successful compile is not a compliance certificate.
TrySync  |  RTL simulation project  |  Not physical inverter validation
15
Reference
Project use
IEEE Std 1364-2005 ? Verilog HDL
Icarus -g2005 used by baseline conformance runner
IEEE Std 1800-2012 ? SystemVerilog
Icarus -g2012 used by unit/integration and syntax lint
Icarus Verilog command-line documentation
Documents language-generation flags and simulator use
Rosales & Eskandari, TI SPRAD12A, 2022; rev. Feb 2023
Design reference for time-base, compare and dead-band concepts
Standards links
IEEE 1364-2005: standards.ieee.org/standard/1364-2005.html
IEEE 1800-2012: standards.ieee.org/standard/1800-2012.html
TI ePWM guide: ti.com/lit/an/sprad12a/sprad12a.pdf
Register addresses, CPU architecture and PWM behavior are project-specific decisions; no IEEE compliance or hardware safety claim is made.

## ppt/slides/slide16.xml
WRAP-UP
Conclusion and honest limitations
The project is complete for the stated RTL simulation scope.
TrySync  |  RTL simulation project  |  Not physical inverter validation
16
Verified
Original 40 baseline traces pass
14 unit/integration benches pass
PWM CPU configuration/readback pass
Full runner and RTL syntax lint pass
Not established
No automatic hardware ISR/vectoring
No synthesis / timing closure / FPGA demo
No physical inverter or gate-driver test
GTKWave GUI visual check still recommended
Final claim: ?A two-channel complementary PWM add-on verified at RTL level in simulation.?
Thank you  |  Questions?
Project guide: DSD8_TECHNICAL_VIVA_GUIDE.md  ?  Results: TESTING_REPORT.md
