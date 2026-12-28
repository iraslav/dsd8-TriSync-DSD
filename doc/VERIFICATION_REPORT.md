# TrySync DSD-8 — Verification Report

Sukkur IBA University · Digital System Design · 4 December 2026

Abdul Wasia (Group Leader) and Farooq Ahmed · Department of Computer Systems Engineering

Muhammad Zuhaib · Department of Electrical Engineering

## 1. Test plan, authority and result interpretation

This report follows doc/verification_report_template.md and the binding specification §8.5 R24/R25 and §9.3 deliverable3 [1]. The goal is bounded, reproducible evidence of correct modules, instruction execution, peripheral side effects and synthesis behavior. It does not claim exhaustive formal proof, an instructor private score or personally performed student work without confirmation. The review started from instructor main1338f029 after PRs2/3 merged. Exact source hashes identify tested RTL even when evidence precedes its recording commit [2].

The existing suite was preserved and rerun. Targeted tests then drove missing standard peripheral contracts: read/write decoding, immediate/variable acceptance, UART status and real receive stimulus, timer enable/clear/wrap and hexadecimal scanning. The original core/ISA and stored legacy golden traces were not changed. The full regression returned 22 unit/integration benches + 40 local trace comparisons = 62 unique baseline cases, zero FAIL/BLOCKED. Two sample pipelines duplicate T36/T37 and remain separate. A public C01–C40 campaign exercises the original §8.4 contracts with stronger stimulus. Its overlapping programs are not added to the 62-case total.

Verification layers are: isolated self-checking modules; constrained-random ALU/reference comparisons; in-order ten-field trace comparison; real-top RAM/output side-effect scoreboards; line-level UART decode; VCD-derived edge/width/CPI measurement; generic synthesis and netlist simulation. Narrow affected tests ran before the full regression. Compilation errors, missing verdicts/golden files and timeouts return nonzero or explicitBLOCKED. Assertions in new benches use fatal failures. The original trace harness remains unchanged; the added contract harness releases reset away from the sampling edge.

The independent public UART exercise is non-halting by design, as AppendixB.4 specifies. Success requires three received bytes, three independently decoded correct output frames, valid clearing, preserved RAM/flags and continued polling. A watchdog firing is failure, never success. The course ISA model has no wall-clock UART status; C40 uses externally observed accepted input/status as an adapter around that unchanged model and separately checks genuine serial side effects. This qualification prevents a cycle model from being silently substituted for the golden ISA model.

<!-- pagebreak -->

## 2. Unit and integration coverage

| Module / layer | Self-checking bench | Stimulus / expected and actual result | Known gap |
| --- | --- | --- | --- |
| ALU | tb_alu, tb_alu_example, tb_alu_random | Arithmetic, logic, shifts, CMP; 12,200 vectors; zero mismatches | Not exhaustive 65,536 pairs/op |
| Register file | tb_register_file | All registers/reset/dual reads/old-before-write behavior PASS | No analog timing |
| Decoder | tb_instr_decoder | Field extraction,five formats,worked encodings PASS | Reserved nonzero undefined |
| PC | tb_prog_counter | Enable,load,reset,1FFwrap PASS | No physical timing |
| ROM | tb_instr_memory | Sparse000/1FF,padded image/combinational read PASS | Missing simulation file intentionally leavesNOP |
| Flags | tb_flags_reg | Reset priority,hold,ZNCVorder PASS | Bounded directed/random stimulus |
| RAM | tb_data_memory | All 256 addresses, reset, walking writes/readback PASS | Reset-pin extension needs instructor acceptance |
| Control | tb_control_unit | Opcodes, waits, 8 conditions × 16 flag words PASS | No unbounded formal proof |
| CPU | tb_cpu_handshake | Read/write stalls, accepted A6, idle DE, retire counts PASS | Finite wait scenarios |
| Baseline top | tb_dsd8_top | Real ROM, ST/LD, delayed I/O, LED05, HLT quiescence PASS | Original top lacks serial pins |
| I/O bus | tb_io_bus, tb_standard_io | 1085 accesses, all ports, 16 glyphs, 16 masks, all 0–7 waits PASS | Board polarity/scan choice not physically measured |
| UART | tb_uart | All 256 bytes, independent TX bit decoding, serial RX loopback PASS | Baud drift/metastability MTBF unmeasured |
| Serial system | tb_uart_echo | Scripted Hi!, RX valid/read-clear, TX busy, RAM/flags PASS | Real FPGA/adapter absent |
| PWM/channel | tb_pwm_controller, tb_pwm_demo, tb_pwm_duty_sweep | Independent periods, duty, dead-time, readback, limits, 65535 wrap, live writes PASS | No analog/power interlock claim |
| Event timers | tb_interrupt_controller | Threshold, downcount, masks, W1C, priority PASS | No CPU IRQ/automatic vector |
| Extended top | tb_dsd8_interrupt_top, tb_standard_optional | PWM setup/readback, timer poll/clear, LED A5; standard timer isolation PASS | Software polling latency |

Every required module is exercised by a self-checking bench; new UART and wrapper are also covered. Per-bench logs and discovered filenames are retained in the current manifest [2]. Tests report expected outcomes, reject mismatches, and use reset/stimulus edge discipline. Passing a waveform screenshot is not the criterion: automatic scoreboards and trace equality determine verdicts.

<!-- pagebreak -->

## 3. Random ALU coverage and standard-I/O evidence

The ALU test independently models byte arithmetic, signed overflow, no-borrow carry, logic and shifts. It first checks 5×5×8=200 directed boundary combinations, then 12,000 constrained-random operand/opcode trials. All eight opcode bins must be positive and sum to exactly 12,000. Unknown stimuli are fatal. A/B bins below count random trials only; directed coverage is additional. Raw current-run counts are embedded by the PDF builder [2].

{{ALU_COVERAGE}}

R25 requires observed corners on both operands, not an unsupported assertion of coverage. Marginal A/B counts do not establish every pair in the random stream. The separate directed matrix does exercise all25corner pairs for each of eight operations. Carry/overflow semantics are also checked in public C15–C21. Logical SHR of80must yield40; CMP updates flags without RF writes; IN/OUT preserve preexistingV in C35. C29 verifies software signed ordering for25ordered boundary pairs, including overflow cases.

The standard I/O bench observes echo wait-bin counts 62,65,65,64,64,64,64,64 for delays 0–7 across 512 echo transfers. It checks request qualification, continuous LED transactions, all 256 port reads, reset/retention, timer counting/clearing, all 16 glyphs and 16 digit masks. UART receives 69 from an actual serial waveform, retains it during overrun, reports valid, returns 69 on accepting read and clears valid. Empty reads return 00. Busy writes cannot replace an in-flight 48 frame. The UART unit independently decodes all 256 TX bytes and loops them through the real RX circuit.

The system echo injects 48,69,21; independent output decoding observes exactly Hi!, with 60 status polls, three RX reads, three TX frames and 246 retirements. New VCDs preserve real wires and acceptance [2]. The frozen baseline top has no external UART pins; this test uses the additional serial shell. That limitation is explicit rather than represented as an empty model passing receive tests.

<!-- pagebreak -->

## 4. Conformance, integration and netlist verification

The generated report [3] supplies case, contract, image/source, expected/actual trace, verdict, first difference and side effects. Legacy T01–T40 are preserved byte-for-byte. Public C01–C39 use the unmodified course assembler/simulator and real dsd8_top. Each run compares all 256 RAM bytes, LEDs and display registers with reference state. C40 uses the documented external-input adapter and independent serial scoreboard. All 40 public executions pass bounded tests; C26 taken-loop escape interpretation remains PARTIAL, and private images/stimulus remain BLOCKED.

Strengthened checks include all 64 MOV pairs, all 256 unwritten bytes, full walking ones, all eight branch conditions both ways, JMP forward/back/000/last-used, 25 signed ordered pairs, 256 echo iterations and full-block max/min. C39 scans eight bytes including 00,FF,7F,80 and returns min00/maxFF. No stored gold is rewritten to make the DUT pass. New expectations are generated before DUT simulation and archived alongside actual output. C36/C37 overlap existing demonstrations and are not independent additions to baseline totals.

Two §9.3 demonstrations run the real CPU/ROM/bus: multiply retires 51 instructions in 153 clocks, LED5B; popcount retires 44 in 132, LED06. Sort uses 478 instructions including 24 preload instructions; output is 1,2,3,4,5,7,8,9. Exact ADD uses 12 edges, R3=08; the loop uses 48 edges, 16 retirements, taken/taken/fallthrough. Walkthrough 45/14/3 and T34 15/4/3 reflect corrected pre-ack echo. Six profiles are independently recounted from VCDs [2].

Fresh PWM measurements count 0/64/128/191/255 high clocks at period255 and zero dead-time. Separate nonzero-dead-time and concurrent CPU/event/PWM measurements pass. Smoke executes 225 clocks, LED A5, configuration readbacks, flag clear and HLT. Coexistence additionally exercises standard timer/echo while optional PWM/events operate.

Seven Yosys targets have no inferred latch cells. Forty synthesized CPU traces and six netlist benches pass, including independently decoded serial Hi! on public pins [4]. Resource counts come from actual mapped JSON/stat reports. No technology mapping, SDF, timing closure, FPGA or physical PWM claim follows. The pinned HAQ flags bench separately passes five directed checks and 3000 random cycles; it is not signed reciprocal review.

<!-- pagebreak -->

## 5. Bugs, closure argument and remaining risk

| Bug / module | Found by | Root cause and correction | Regression / duration |
| --- | --- | --- | --- |
| Volatile accepted IN / CPU | Unit test | Live bus at WB gave DE instead of accepted A6; sample acknowledged byte | tb_cpu_handshake; unknown duration |
| Idle ready / bus | Unit test | Acknowledgment without request; qualify by active request | tb_io_bus; unknown |
| ALU random coverage / bench | Review of bins | Signed random index lost valid cases; use bounded indices and bin sum | tb_alu_random; unknown |
| Duplicate counts / runner | Review | T36/T37 pipelines counted twice; compare canonical image/trace | Separate pipeline summary; unknown |
| ROM frontend / ROM | Synthesis inspection | Simulation fopen not synthesizable; separate paths | Retained diagnostic; unknown |
| Zero ROM / netlist | Integration test | Zero-fill dominated lowering; read padded image only | System netlist 225 clocks; unknown |
| Missing standard I/O / bus | Specification inspection | Partial port map/raw segments; add UART, timer, hex driver | New standard/serial benches; unknown |
| Echo acceptance / bus | Specification inspection | Delay after acknowledgment and global busy; pre-ack port-local wait | All wait bins, continuous access, C34; unknown |

The expanded bug log [5] records observed failure, discovery category, test/finder evidence, root cause, correction, fixing revision and unknown historical durations explicitly. Original negative-control failures and ROM diagnostics remain preserved; they are not current regression failures. No finding is attributed to a student's personal discovery without evidence. The available data support conclusions about fault mechanisms and useful tests, but do not support a statistical minutes-versus-days claim because historical resolution times were not recorded.

Closure is justified for the stated digital contracts by complementary checks: unit models isolate arithmetic/control; traces catch instruction-by-instruction state differences; top-level scoreboards catch OUT side effects omitted from traces; serial decoding verifies a real received/transmitted byte; VCD measurement independently checks timing/counts; netlist execution catches synthesis divergence. Tests can still miss sequences outside their stimulus, correlated model mistakes, CDC/analog behavior or vendor implementation effects. Those limits are stated explicitly.

Open actions are instructor acceptance of the RAM reset extension and serial-shell interpretation; T26 clarification; private-grader execution; three genuine ownership/reflection signatures; partner-review findings/responses/approval; a recorded 5–10-minute video; and 10-minute individual no-notes defences. Audio and the original LMS announcement were absent. No source-backed PCB mandate was found. If a later physical demonstration is required, the team must provide board, part, clock, pins, constraints and actual measurements.

### References

[1] Original specification v1.0 §§2–9 and AppendicesA–C; kickoff slides19–32; doc/verification_report_template.md. [2] docs/evidence/spec/current.json, raw command and bench logs, source hashes, retained VCDs, current ALU coverage. [3] docs/CONFORMANCE_REPORT.md and docs/evidence/spec/contracts.zip. [4] docs/SYNTHESIS.md and docs/evidence/synthesis/summary.json. [5] docs/BUG_HISTORY.md, doc/BUG_LOG.md and docs/CROSS_TEAM.md. All are repository-relative, inspectable artifacts; no private grade or external approval is inferred.
