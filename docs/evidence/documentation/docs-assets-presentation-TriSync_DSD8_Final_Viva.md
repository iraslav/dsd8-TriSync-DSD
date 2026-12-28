# Actual PowerPoint text extraction

Source: `docs/assets/presentation/TriSync_DSD8_Final_Viva.pptx`

Historical extraction of the superseded deck; use the current PowerPoint and `docs/FINAL_PRESENTATION_NOTES.md` for the updated team and video status.

## ppt/slides/slide1.xml
DIGITAL SYSTEM DESIGN · FINAL VIVA
TrySync
DSD-8 Processor
RTL execution, dual PWM and reproducible verification
Muhammad Zuhaib  ·  Farooq Ahmed  ·  Abdul Wasia
Simulation evidence only · no FPGA board claim
ONE REAL EXECUTION
1205
LDI R1, 5
R1 = 05 at commit
REAL VCD · EXACT HEX · PASS LOG
28 main slides
+ 3 backup slides
Team-provided demo: youtu.be/VkzEDX9iVrg (review pending)

## ppt/slides/slide2.xml
01 · ROADMAP
What we will demonstrate
docs/index.html · docs/execution.html · docs/results.html
02
•
The specified CPU and its instruction path
•
Real LDI, ADD and compare/branch waveforms
•
CPU-programmed dual PWM and software-polled timer
•
Verification, measured CPI and honest boundaries

## ppt/slides/slide3.xml
02 · MOTIVATION
Why build a small processor?
DSD-8 specification · docs/IMPLEMENTATION_AUDIT.md
03
•
Make instruction execution visible, not abstract
•
Separate instruction, data and port address spaces
•
Verify both individual modules and whole programs
•
Add a useful peripheral without changing the ISA
One instruction word = 16 bits
One data byte = 8 bits
One shared clock edge is the commit boundary

## ppt/slides/slide4.xml
03 · REQUIREMENTS
Baseline specification and project scope
DSD8-Processor-Project-Specification.pdf §§2–8
04
•
8-bit data path; 16-bit instructions; 16 opcode values
•
9-bit word PC → 512 × 16 instruction ROM
•
Eight 8-bit registers; separate 256 × 8 data RAM
•
The course bus and retirement trace are the compatibility boundary
Baseline CPU
Polled timer/event add-on
Two-channel PWM add-on

## ppt/slides/slide5.xml
04 · TEAM RECORD
Responsibilities: confirm before assigning
docs/TEAM.md · docs/index.html#team
05
•
Three group members are named in the repository
•
Git history attributes selected commits to Abdul Wasia
•
The inspected history does not identify assignments for Muhammad Zuhaib or Farooq Ahmed
•
Git authorship is not proof of total design ownership
Use the editable team record for member sign-off
Do not turn proposed roles into historical claims

## ppt/slides/slide6.xml
05 · MILESTONES
Dated repository milestones, not invented durations
docs/TEAM.md · docs/index.html#team
06
•
Oct 20 — starter interfaces and public samples
•
Oct 27 — core, conformance artifacts and timer/event add-on
•
Nov 3 / Nov 19 — test runner and case accounting
•
Dec 1 — PWM, evidence audit and presentation preparation
Dates come from Git author dates
No original calendar schedule or time log was found
Supplied video link awaits access/content review; member sign-off pending

## ppt/slides/slide7.xml
06 · TOOLS
Tools chosen for reproducible RTL evidence
README.md · docs/VIDEO.md · .github/workflows/regression.yml
07
•
Icarus Verilog + vvp — compile and execute the Verilog benches
•
Python — assembler, reference model, regression and VCD evidence pipeline
•
GTKWave — inspect original VCD captures and signal timing
•
Git/GitHub — review source changes and preserve traceable results
Seven generic Yosys targets; no FPGA timing closure
No extra Python package is needed for the RTL regression

## ppt/slides/slide8.xml
07 · ARCHITECTURE
One CPU, two optional peripheral extensions
rtl/dsd8_top.v · rtl/dsd8_interrupt_top.v
08
•
Harvard instruction and data memories
•
Port I/O remains separate from LD/ST data memory
•
Timer uses 0x50–0x5F; PWM uses 0x60–0x6A
•
The CPU has no interrupt input or automatic vector entry
Instruction ROM\n512 × 16
DSD-8 CPU\n8-bit datapath
Data RAM\n256 × 8
Base I/O bus\nswitches · LEDs
Timer/event\n0x50–0x5F
PWM A/B\n0x60–0x6A
The optional wrapper adds peripherals on existing IN/OUT ports. No new opcode or CPU interrupt input.

## ppt/slides/slide9.xml
08 · DATAPATH AND CONTROL
Where values move and where state changes
rtl/dsd8_cpu.v · docs/assets/datapath.svg · docs/assets/fsm.svg
09
•
PC selects a word from ROM; IR holds the fetched instruction
•
The register file supplies two operands to the ALU
•
Writeback selects ALU, RAM, immediate or sampled I/O data
•
The FSM controls enables, muxes and branch loads
PC
9-bit
ROM
16-bit word
IR + Decode
fields
Register File
2 read / 1 write
ALU
8-bit + ZNCV
Writeback
ALU / RAM / I/O
Data RAM
256 × 8
FSM drives enables, mux selects, PC loads and I/O requests.

## ppt/slides/slide10.xml
09 · ISA
Instruction encoding: fields have fixed jobs
docs/execution.html · docs/evidence/walkthrough.lst
10
•
R: opcode[15:12], rd[11:9], rs1[8:6], rs2[5:3], reserved[2:0]
•
I: opcode, destination, reserved bit, immediate[7:0]
•
J: opcode, condition[11:9], absolute address[8:0]
•
P: opcode, register, direction, port[7:0]
ADD R3,R1,R2  →  4650
LDI R1,5       →  1205
BEQ 0x00A      →  D00A
The assembler turns readable instructions into fixed 16-bit words.

## ppt/slides/slide11.xml
10 · INSTRUCTION TIMING
FETCH → EXECUTE → WRITEBACK
rtl/control_unit.v · docs/assets/fsm.svg · docs/results.html#performance
11
•
FETCH captures the instruction and its address
•
EXECUTE performs the selected operation or issues I/O
•
WRITEBACK commits register, flag, memory and PC effects
•
IO_WAIT repeats only while a requested transfer is not ready
FETCH
EXECUTE
WRITEBACK
IO_WAIT
Ready returns the request to WRITEBACK. Without a stall, execution is FETCH → EXECUTE → WRITEBACK.
HLT retires once and holds the PC until reset.

## ppt/slides/slide12.xml
11 · CPU DEMONSTRATION
LDI R1,5 · immediate to register
docs/assets/waveforms/ldi.svg · docs/assets/waveforms/tb_dsd8_top.vcd.gz · docs/evidence/execution.json
12
•
PC 001 fetches HEX 1205
•
Decoder selects destination R1 and immediate 05
•
The 85 ns retiring edge writes R1 = 05
•
Three active edges belong to this normal instruction
001: 1205  LDI R1,5
rf_we = 1
rf_addr = 1
rf_data = 05

## ppt/slides/slide13.xml
12 · CPU DEMONSTRATION
ADD R3,R1,R2 · operands to writeback
docs/assets/waveforms/add.svg · docs/assets/waveforms/tb_dsd8_top.vcd.gz · docs/execution.html
13
•
PC 003 fetches HEX 4650
•
R1 = 05; R2 = 03; ALU result = 08
•
R3 changes only on the 145 ns retiring edge
•
ZNCV = 0000 for this result
001: 1205  LDI R1,5
002: 1403  LDI R2,3
003: 4650  ADD R3,R1,R2

## ppt/slides/slide14.xml
13 · BRANCH AND LOOP
CMP + BNE loop · verified count-down
sim/compare_loop.asm · sim/compare_loop.hex · docs/evidence/compare_loop.trace · docs/assets/waveforms/branch_loop.svg
14
•
SUB decrements R1; CMP compares it with reset-zero R0
•
BNE returns to PC 003 while Z = 0
•
The loop retires 16 instructions, including two taken branches
•
Final state: R1 = 00, R2 = 03; RTL trace matches reference
003: 4498  ADD R2,R2,R3
004: 5258  SUB R1,R1,R3
005: B040  CMP R1,R0
006: D203  BNE LOOP

## ppt/slides/slide15.xml
14 · DATAPATH DETAILS
Register file, ALU and flags
rtl/alu.v · rtl/flags_reg.v · docs/assets/waveforms/flags.svg
15
•
Eight 8-bit registers; two combinational reads and one synchronous write
•
ADD/SUB/logic/shift operations return one 8-bit result
•
Z, N, C and V are updated by arithmetic, logic and compare operations
•
CMP discards the byte result and changes flags only
SUB/CMP: C=1 means no unsigned borrow
CMP R1,R0 → Z=1 when R1 is zero
Branches test selected flag predicates

## ppt/slides/slide16.xml
15 · STANDARD I/O
Real UART echo, timer and hexadecimal display
docs/STANDARD_IO.md · docs/evidence/spec/uart-echo.svg · tb/tb_uart_echo.v
16
•
UART 20/21/22: TX busy, RX read-to-clear, status polling
•
Actual RX stimulus H, i, !; independent TX decode verifies Hi!
•
Standard timer 30/31 is separate from optional 50–5F
•
Hex display 10/11; all glyphs, masks and echo waits tested

## ppt/slides/slide17.xml
16 · PWM CONTRIBUTION
PWM goals and honest scope
rtl/pwm_controller.v · docs/evidence/pwm.json
17
•
Two independently programmed complementary channels
•
16-bit period and duty; 8-bit dead-time per channel
•
Memory-mapped through existing I/O ports, no new opcode
•
Verified as digital RTL output signals only
Not a power stage
No analog voltage was measured
No FPGA board or pin constraint is verified

## ppt/slides/slide18.xml
17 · PWM ARCHITECTURE
Two independent phase engines
rtl/pwm_controller.v · rtl/dsd8_interrupt_top.v
18
•
CPU writes the register bank through ports 0x60–0x6A
•
Each channel has its own phase and dead-time counters
•
Comparator requests high when phase_count < duty
•
The registered output logic inserts both-off transition windows
CPU I/O
OUT / IN
Registers
60–6A
Channel A
phase + compare
Channel B
phase + compare
A high / low
complementary
B high / low
complementary
shared clk / reset
RTL logic outputs only; no inverter, load or voltage measurement.
desired_high = duty != 0 &&
    (duty >= period || phase_count < duty);

## ppt/slides/slide19.xml
18 · PWM CONFIGURATION
CPU programming and register map
rtl/pwm_controller.v · docs/assets/waveforms/configure.svg · docs/evidence/smoke-io.tsv
19
•
0x60: enable A bit 0, B bit 1
•
A: period 61/62, duty 63/64, dead-time 65
•
B: period 66/67, duty 68/69, dead-time 6A
•
Writes are byte-wise; configure with channel disabled
LDI R0,16
OUT 0x61,R0   ; period A low
...
LDI R6,3
OUT 0x60,R6   ; enable A+B
IN R4,0x61    ; read back
The CPU configures PWM using ordinary LDI, OUT and IN instructions.

## ppt/slides/slide20.xml
19 · PWM MEASUREMENT
Period 255 · measured duty sweep
docs/assets/waveforms/pwm-duty-*.svg · docs/evidence/pwm-duty-sweep.json
20
•
Period = 255 clocks; dead-time = 0
•
D=0: both outputs off; high=0
•
D=64/128/191: 64/128/191 high clocks per period
•
D=255: 255 high clocks; one complete 100% digital high

## ppt/slides/slide21.xml
20 · PWM SAFETY BEHAVIOR
Complementary outputs and dead-time
docs/assets/waveforms/pwm-gtkw.png · docs/evidence/pwm.json · tb/tb_pwm_controller.v
21
•
Each A/B channel has a separate period and duty
•
Dead-time T inserts T clocks with both outputs low at each switch
•
The bench checks non-overlap, reset, enable/disable and long dead-time
•
A long T can suppress a short pulse

## ppt/slides/slide22.xml
21 · CPU INTEGRATION
PWM keeps running while the CPU continues
docs/assets/waveforms/concurrent-pwm.svg · docs/evidence/clock-level.json · docs/CLOCK_LEVEL_ENGINEERING.md
22
•
OUT 0x60 enables the channels after register programming
•
1665–2175 ns: 52 edges, 17 retirements, zero PWM writes
•
A repeats every 160 ns; B every 240 ns while CPU polls Timer A
•
Measured blank gaps: A one clock; B two clocks; no overlap

## ppt/slides/slide23.xml
22 · TIMER/EVENT ADD-ON
Software polling, not automatic interrupts
rtl/interrupt_controller.v · docs/assets/waveforms/poll.svg · docs/IMPLEMENTATION_AUDIT.md
23
•
Two 16-bit timer/event blocks are exposed on 0x50–0x5F
•
CPU reads status at 0x58, writes one-to-clear at 0x59
•
Smoke program polls, reports LEDs=A5 and clears the flag
•
No CPU IRQ input, ISR entry or vector dispatch exists

## ppt/slides/slide24.xml
23 · VERIFICATION STRATEGY
Small tests, whole-program traces, evidence
scripts/run_all.py · scripts/build_evidence.py · scripts/validate_report.py
24
•
Self-checking unit benches cover modules and boundaries
•
Forty baseline images are compared retirement-by-retirement
•
Two sample pipelines pass but duplicate T36/T37
•
VCD values are re-counted and checked against evidence records
1
Directed benches
module contracts
2
40 baseline images
course trace compare
3
VCD recount
edges and outputs
4
Report validator
links + provenance
Regression cases, unique program traces, supplementary pipelines and evidence artifacts are reported as separate counts.

## ppt/slides/slide25.xml
24 · RESULTS
62 local baseline cases passed
docs/evidence/spec/current.json · docs/CONFORMANCE_REPORT.md · docs/CROSS_TEAM.md
25
•
22 self-checking benches + 40 repository golden traces = 62
•
Two additional sample pipelines passed, but duplicate T36/T37
•
Zero failed or blocked; Icarus syntax/elaboration PASS
•
Separately: public HAQ flags bench PASS, 3000 random cycles
62
baseline cases
22
self-checking benches
40
baseline traces
2
duplicate pipelines
62 baseline PASS; public contracts counted separately.

## ppt/slides/slide26.xml
25 · PERFORMANCE
CPI is measured, not guessed
docs/evidence/spec/current.json · docs/compliance.html#performance
26
•
CPI = active rising edges / retired instructions
•
Reset and post-HLT drain are excluded; I/O wait edges are measured
•
Five baseline profiles compare with the course model
•
The extended smoke is measured against its integration scoreboard
interrupt_smoke
3.00
0 st
walkthrough
3.21
3 st
multiply
3.00
0 st
popcount
3.00
0 st
bubblesort
3.00
0 st
tests/T34
3.75
3 st
The bars show CPI (not total runtime); amber marks a workload with I/O stalls.

## ppt/slides/slide27.xml
26 · ENGINEERING LESSONS
Bugs found because edges were measured
docs/BUG_HISTORY.md · docs/assets/waveforms/response.svg
27
Volatile IN
Capture on rd && ready; avoid sampling the later idle bus.
Idle ready
Qualify acknowledge by an active request.
Coverage bins
Use bounded random values and assert all trials were counted.
Evidence: before/after tests and failure observations are recorded in docs/BUG_HISTORY.md.

## ppt/slides/slide28.xml
27 · LIMITS AND CONCLUSION
What is proven—and what remains open
docs/IMPLEMENTATION_AUDIT.md · docs/FINAL_SUBMISSION_CHECKLIST.md · docs/SYNTHESIS.md
28
•
Verified here: RTL simulation for included tests and measured examples
•
Open: private grader, partner system test / signed review, formal proof
•
Generic synthesis complete; FPGA mapping/timing/PCB remain open
•
Team video supplied; signed-out playback/content review and member sign-off are pending
Design PDF 8 pages; Verification PDF 5 pages
Timer software-polls; it does not vector the CPU
Digital PWM only; no analog output claim

## ppt/slides/slide29.xml
BACKUP A · TRACE
Walkthrough HEX at the important edges
docs/evidence/execution.json · docs/evidence/walkthrough.trace
29
•
LDI R1,5 commits 05 at 85 ns
•
ADD R3,R1,R2 commits 08 at 145 ns
•
CMP R5,R1 sets Z; BEQ at PC 008 loads PC 00A
•
The walkthrough later stalls on port 0x40
001  1205  LDI R1,5     65→85 ns
002  1403  LDI R2,3     95→115 ns
003  4650  ADD R3,R1,R2 125→145 ns
007  B148  CMP R5,R1   245→265 ns
008  D00A  BEQ 0x00A   275→295 ns
00A  EB40  OUT 0x40,R5 305→325 ns
00B  EC40  IN R6,0x40 335→395 ns

## ppt/slides/slide30.xml
BACKUP B · PWM DATA
Measured PWM cases and edge behavior
docs/evidence/pwm-duty-sweep.json · docs/evidence/pwm.json
30
•
D=0 turns both pins off in this RTL
•
For 0 < D < P, dead-time subtracts from active pin widths
•
D≥P requests continuous high after startup behavior
•
A long dead-time may suppress a pulse

## ppt/slides/slide31.xml
BACKUP C · GENERIC SYNTHESIS
Real netlists and measured generic resources
docs/SYNTHESIS.md · docs/evidence/synthesis/summary.json · scripts/run_synthesis.py
31
•
dsd8_cpu: 5713 cells / 2169 FF bits
•
dsd8_interrupt_top: 9101 cells / 2499 FF bits
•
dsd8_uart_top: 6493 cells / 2279 FF bits
•
interrupt_controller: 980 cells / 80 FF bits
•
io_bus: 687 cells / 110 FF bits
•
pwm_controller: 1426 cells / 140 FF bits
•
uart: 266 cells / 45 FF bits
Seven tops: zero inferred latch cells
40 CPU traces + six netlist benches PASS
Generic bit cells, not FPGA LUTs or timing closure
