# Final viva presentation · slide-by-slide notes

**Deck:** [TriSync DSD-8 Final Viva](assets/presentation/TriSync_DSD8_Final_Viva.pptx) · 28 main slides plus 3 backup slides.

Each slide contains editable PowerPoint speaker notes. The notes below give a plain-English explanation, a narration prompt, and the evidence to cite. Confirm all member responsibilities before presenting them.

## Slide 01 — TriSync DSD-8 Processor

**Simple explanation:** A small processor, shown through real simulation evidence.

**Speaker notes:** Introduce the Sukkur IBA University team in order: Abdul Wasia (Department of Computer Systems Engineering, Group Leader), Farooq Ahmed (Department of Computer Systems Engineering), and Muhammad Zuhaib (Department of Electrical Engineering). Explain that the results come from digital simulation. The group leader confirmed signed-out YouTube playback; independent technical-content review remains pending.

**Evidence:** `Team members named in README.md; video status in docs/VIDEO.md; measured evidence in docs/evidence/`

## Slide 02 — What we will demonstrate

**Simple explanation:** We will follow the processor from its design rules to measured outputs.

**Speaker notes:** Preview the flow. Emphasize that the examples are tied to the checked-in assembly, HEX, VCD and test results, not just block diagrams.

**Evidence:** `docs/index.html · docs/execution.html · docs/results.html`

## Slide 03 — Why build a small processor?

**Simple explanation:** A small CPU lets us explain every signal and every result.

**Speaker notes:** Describe the course goal as understanding the contracts between PC, instruction memory, decoder, datapath and I/O. The add-on demonstrates that existing IN/OUT instructions can control a new peripheral.

**Evidence:** `DSD-8 specification · docs/IMPLEMENTATION_AUDIT.md`

## Slide 04 — Baseline specification and project scope

**Simple explanation:** The core stays compatible with its fixed instruction and bus rules.

**Speaker notes:** Point out that the add-ons are optional at the system boundary. The baseline interface and instruction encoding remain unchanged; this is not a claim that every optional item in the professor’s specification is implemented.

**Evidence:** `DSD8-Processor-Project-Specification.pdf §§2–8`

## Slide 05 — Group-leader-confirmed contributions

**Simple explanation:** These contribution summaries reflect group-leader confirmation.

**Speaker notes:** Use the contribution and reflection summaries in docs/TEAM.md. Distinguish them from individual signatures and from exclusive authorship. Speaking order is separate from project ownership.

**Evidence:** `docs/TEAM.md · docs/index.html#team`

## Slide 06 — Dated repository milestones, not invented durations

**Simple explanation:** The timeline shows when work was committed, not how long it took.

**Speaker notes:** Explain that the Gantt-style timeline is a verified commit chronology. The course schedule uses relative W11–W16 milestones; without an original team plan, no date compliance or individual durations are claimed.

**Evidence:** `docs/TEAM.md · docs/index.html#team`

## Slide 07 — Tools chosen for reproducible RTL evidence

**Simple explanation:** Each tool has a specific job in the verification workflow.

**Speaker notes:** Explain that Icarus provides simulation and syntax/elaboration checking; it does not prove synthesis or FPGA timing. Python compares all retirement fields. GTKWave screenshots are genuine captures, while the SVGs are generated directly from VCD values.

**Evidence:** `README.md · docs/VIDEO.md · .github/workflows/regression.yml`

## Slide 08 — One CPU, two optional peripheral extensions

**Simple explanation:** The add-ons attach to existing port I/O in a separate wrapper.

**Speaker notes:** Walk from the ROM to the CPU, then explain that data RAM is inside the core. The extended wrapper selects base I/O, timer/event or PWM read data by port range. It does not inject an interrupt into the CPU.

**Evidence:** `rtl/dsd8_top.v · rtl/dsd8_interrupt_top.v`

## Slide 09 — Where values move and where state changes

**Simple explanation:** The datapath computes; the controller decides when values commit.

**Speaker notes:** Describe combinational paths separately from clocked state. The register file, flags, PC and RAM update at clock edges. HLT holds the PC; the retirement interface records committed effects.

**Evidence:** `rtl/dsd8_cpu.v · docs/assets/datapath.svg · docs/assets/fsm.svg`

## Slide 10 — Instruction encoding: fields have fixed jobs

**Simple explanation:** The assembler turns readable instructions into fixed 16-bit words.

**Speaker notes:** Show the R-format field boundaries and explain that reserved fields are emitted as zero. HEX values are from the actual walkthrough listing. CMP updates flags only; it does not write a register.

**Evidence:** `docs/execution.html · docs/evidence/walkthrough.lst`

## Slide 11 — FETCH → EXECUTE → WRITEBACK

**Simple explanation:** A normal instruction uses three active rising edges; I/O may stall.

**Speaker notes:** Be precise with terms. A clock cycle is an active edge interval; an instruction is the work that retires once. A normal instruction touches FETCH, EXECUTE and WRITEBACK edges. CPI is total active edges divided by retired instructions; stalls add edges for waiting I/O.

**Evidence:** `rtl/control_unit.v · docs/assets/fsm.svg · docs/results.html#performance`

## Slide 12 — LDI R1,5 · immediate to register

**Simple explanation:** R1 changes to 5 at the writeback/retire edge.

**Speaker notes:** Point at PC, IR, FSM state, write enable, write address and data in the VCD-derived plot. The fetch sample is at 65 ns and the write commits at the 85 ns edge; those displayed times alone are not a cycle count. Include the fetch, execute and commit edges.

**Evidence:** `docs/assets/waveforms/ldi.svg · docs/assets/waveforms/tb_dsd8_top.vcd.gz · docs/evidence/execution.json`

## Slide 13 — ADD R3,R1,R2 · operands to writeback

**Simple explanation:** The actual ALU result is 8, written into R3 at commit.

**Speaker notes:** Trace the two register-file reads into the ALU and then the writeback data to R3. At 125 ns the instruction is fetched, at 135 ns the FSM is in WRITEBACK setup, and at 145 ns the edge commits R3=08. The trace matches the course model.

**Evidence:** `docs/assets/waveforms/add.svg · docs/assets/waveforms/tb_dsd8_top.vcd.gz · docs/execution.html`

## Slide 14 — CMP + BNE loop · verified count-down

**Simple explanation:** The loop exits after adding three ones and reaching zero.

**Speaker notes:** Explain that the test program is a supplementary demonstration, not one of the forty baseline cases. The assembled eight-word program retires sixteen instructions because the loop repeats. The BNE branch is taken twice; the final CMP sets Z, the last BNE falls through, and the course model and RTL traces match.

**Evidence:** `sim/compare_loop.asm · sim/compare_loop.hex · docs/evidence/compare_loop.trace · docs/assets/waveforms/branch_loop.svg`

## Slide 15 — Register file, ALU and flags

**Simple explanation:** The flags connect ALU results to later conditional branches.

**Speaker notes:** Use the T26 compare loop to connect Z to BNE, and contrast with the walkthrough CMP/BEQ. Remind the examiner that MOV and NOT are assembler conveniences rather than ISA opcodes.

**Evidence:** `rtl/alu.v · rtl/flags_reg.v · docs/assets/waveforms/flags.svg`

## Slide 16 — Real UART echo, timer and hexadecimal display

**Simple explanation:** Complete synthesizable standard I/O is checked beyond the CPU trace.

**Speaker notes:** Use dsd8_uart_top for real serial pins; the frozen original top has no UART pins and holds RX idle. The displayed view is a fresh RTL capture, not the historical GTKWave transfer image. Show RX-valid polling at22, read21 clearing valid, captured input and OUT20 starting TX. The independent bench decodes Hi! and verifies unchanged RAM and I/O flags. The standard byte counter and hexadecimal scanner are implemented in io_bus; optional events/PWM retain their own disjoint ports. The current echo waits before acknowledgment,0–7edges,without blocking other ports.

**Evidence:** `docs/STANDARD_IO.md · docs/evidence/spec/uart-echo.svg · tb/tb_uart_echo.v`

## Slide 17 — PWM goals and honest scope

**Simple explanation:** PWM adds independently controlled digital outputs to the processor system.

**Speaker notes:** State exactly what is implemented and measured: digital waveforms, register readback, dead-time and reset behavior. Do not claim motor control, inverter safety, voltage, PCB or board validation.

**Evidence:** `rtl/pwm_controller.v · docs/evidence/pwm.json`

## Slide 18 — Two independent phase engines

**Simple explanation:** Each output pair uses its own phase and complementary-output logic.

**Speaker notes:** Describe the shared clock and separate channel state. The phase visits zero through period minus one. The comparator requests a side; the registered dead-time state machine ensures the two outputs are not high together.

**Evidence:** `rtl/pwm_controller.v · rtl/dsd8_interrupt_top.v`

## Slide 19 — CPU programming and register map

**Simple explanation:** The CPU configures PWM using ordinary LDI, OUT and IN instructions.

**Speaker notes:** Use the register map and then point to the real CPU integration capture. The CPU writes the enable register, continues retiring instructions and reads back the period bytes; the phase engines operate independently of instruction execution.

**Evidence:** `rtl/pwm_controller.v · docs/assets/waveforms/configure.svg · docs/evidence/smoke-io.tsv`

## Slide 20 — Period 255 · measured duty sweep

**Simple explanation:** Duty values were simulated and counted over full periods.

**Speaker notes:** Read the five VCD-derived rows. For D=64, the measured high/low counts are 64/191; D=128 gives 128/127; D=191 gives 191/64. At D=0 this RTL holds both outputs low. These are logic-level counts, not measured analog voltage.

**Evidence:** `docs/assets/waveforms/pwm-duty-*.svg · docs/evidence/pwm-duty-sweep.json`

## Slide 21 — Complementary outputs and dead-time

**Simple explanation:** The two outputs are not simple Boolean inverses during dead-time.

**Speaker notes:** Point at the B-channel blanking counter and both-off interval. The unit demo measures B as period 12, duty 5, dead-time 2: 3 high, 5 low and 4 both-off clocks. Never claim physical switching-device safety from this digital simulation.

**Evidence:** `docs/assets/waveforms/pwm-gtkw.png · docs/evidence/pwm.json · tb/tb_pwm_controller.v`

## Slide 22 — PWM keeps running while the CPU continues

**Simple explanation:** The peripheral produces pulses independently of the instruction sequence.

**Speaker notes:** This is one integrated RTL capture showing CPU retirement, status reads, timer count and both PWM engines together. The displayed cut is 1500–2020 ns; the full measured interval is 1665–2175 ns. Seventeen instructions retire during 52 active edges, with no writes to PWM configuration. A high rises at 1755, 1915 and 2075 ns; B at 1845 and 2085 ns. The parser verifies phase advance every edge, the actual periods, one/two-clock both-off gaps and no recorded output overlap after reset. Polling is software execution, not a hardware ISR.

**Evidence:** `docs/assets/waveforms/concurrent-pwm.svg · docs/evidence/clock-level.json · docs/CLOCK_LEVEL_ENGINEERING.md`

## Slide 23 — Software polling, not automatic interrupts

**Simple explanation:** A status flag is polled by software; the CPU is never preempted.

**Speaker notes:** Correct the common misunderstanding: the project add-on is a timer/event peripheral with software polling, not a hardware interrupt controller that automatically enters an ISR. Its vector field is storage only.

**Evidence:** `rtl/interrupt_controller.v · docs/assets/waveforms/poll.svg · docs/IMPLEMENTATION_AUDIT.md`

## Slide 24 — Small tests, whole-program traces, evidence

**Simple explanation:** The verification flow checks both components and complete programs.

**Speaker notes:** Explain that the reported unit total and baseline total are distinct. The sample pipelines are not counted as unique cases. Report links, source hashes and measured edge data are validated by the report checker.

**Evidence:** `scripts/run_all.py · scripts/build_evidence.py · scripts/validate_report.py`

## Slide 25 — 62 local baseline cases passed

**Simple explanation:** Sixty-two baseline cases pass; public contracts and peer stimulus are separate.

**Speaker notes:** Twenty-two benches plus forty unchanged legacy traces produce62local baseline PASS. Forty public C01–C40 contract executions pass their bounded checks and strengthen missing coverage; they overlap legacy cases and are not added as40independent cases. C26 self-loop escape remains an interpretation caveat; private stimulus remains unavailable. Two samples duplicate T36/T37. The unchanged public HAQ flags bench also passes five directed plus3000random cycles; this is not signed reciprocal review or a private grade.

**Evidence:** `docs/evidence/spec/current.json · docs/CONFORMANCE_REPORT.md · docs/CROSS_TEAM.md`

## Slide 26 — CPI is measured, not guessed

**Simple explanation:** Programs with stalls or different instruction mixes have different CPI.

**Speaker notes:** Multiply is153/51=3.00CPI. Corrected pre-ack echo T34 is15/4=3.750 with3stalls; walkthrough45/14=3.214286 with3stalls. Six profiles are freshly recounted; the older47/14 and14/4figures are historical. Reset and drain are excluded,retiringHLT included. Current values come from source-hashed VCDs.

**Evidence:** `docs/evidence/spec/current.json · docs/compliance.html#performance`

## Slide 27 — Bugs found because edges were measured

**Simple explanation:** A passing-looking output can hide a timing or measurement bug.

**Speaker notes:** Explain each before/after result from the bug ledger. The input bug required a volatile responder that changed data after acceptance. The coverage bug was not a DUT failure; it was invalid stimulus accounting, corrected by bounded random generation and a sum assertion.

**Evidence:** `docs/BUG_HISTORY.md · docs/assets/waveforms/response.svg`

## Slide 28 — What is proven—and what remains open

**Simple explanation:** We can defend the simulation evidence, not claim unperformed hardware work.

**Speaker notes:** Seven generic Yosys targets and 46 netlist executions passed, including serial Hi!. The engineering report is 41 pages; the design and verification PDFs are 8 and 5 pages. The optional Basys 3 LED wrapper passed RTL simulation. See docs/ARTIX7_FPGA.md for the Vivado and JTAG steps, which have not been run. The group leader confirmed signed-out YouTube playback. Independent video content review, member signatures, reciprocal review and the individual ten-minute no-notes defence remain open. RAM reset, serial pins, self-loop escape and private grading remain qualified.

**Evidence:** `docs/IMPLEMENTATION_AUDIT.md · docs/FINAL_SUBMISSION_CHECKLIST.md · docs/SYNTHESIS.md`

## Slide 29 — Walkthrough HEX at the important edges

**Simple explanation:** This backup retains the historical 3-Dec walkthrough timing; current echo differs.

**Speaker notes:** Use this slide if an examiner asks for exact instruction words, flags or times. The fetch/retire times are listed in docs/evidence/execution.json; the full instruction-by-instruction ledger is docs/execution.html.

**Evidence:** `docs/evidence/execution.json · docs/evidence/walkthrough.trace`

## Slide 30 — Measured PWM cases and edge behavior

**Simple explanation:** Programmed duty and measured pin-high time differ when dead-time is enabled.

**Speaker notes:** Use the exact measured table. The period-255 sweep has zero dead-time, so nonzero duty counts match the high pin counts. Other experiments show dead-time reduces active high and low durations. No analog voltage measurement exists.

**Evidence:** `docs/evidence/pwm-duty-sweep.json · docs/evidence/pwm.json`

## Slide 31 — Real netlists and measured generic resources

**Simple explanation:** Synthesis builds a real generic circuit, and netlist simulation checks its behavior.

**Speaker notes:** These measured counts come from Yosys 0.71 synth -noabc and are inserted directly from the checked source-hashed manifest. Count module instances, including both PWM engines. Generic RAM mapping contributes 2048 FF bits to the CPU. The image-bound full system passes in 225 active clocks with LED A5. The first synthesis attempt failed on fopen; a first correction loaded zeros and failed at 300 clocks. Separate synthesis-only padded-image loading fixes both issues. Retained logs show the failures and the passing netlist. No vendor mapping, place/route, SDF, physical frequency or timing closure is claimed. Reproduce with python scripts/run_synthesis.py --yosys yowasp-yosys; verify archived evidence with --check.

**Evidence:** `docs/SYNTHESIS.md · docs/evidence/synthesis/summary.json · scripts/run_synthesis.py`
