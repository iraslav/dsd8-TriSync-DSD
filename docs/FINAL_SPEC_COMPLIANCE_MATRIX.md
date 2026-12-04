# Final original-specification compliance matrix

**Authority:** [original specification v1.0](../DSD8-Processor-Project-Specification.pdf), read all 32 pages; [kickoff](../DSD-8%20Processor%20Project%20Kickoff.pdf), all 34 slides. Audit base: instructor `main` `1338f029` (PRs #2 and #3 merged). Work branch: `fix/final-spec-compliance-2026-12-04`.

Statuses describe bounded, reproducible evidence, not an instructor grade. VERIFIED COMPLETE is local engineering closure for the stated contract; PARTIAL retains a named limitation. Private test files, signed ownership, oral examination, reciprocal review, the original e-learning announcement and the audio are unavailable. The retained 18-item checklist is user-supplied, not an authenticated verbatim announcement. No recording/transcript is invented.

## R1–R25 (PDF pages 6–26)

| Source and clause | Exact requirement | Current implementation | Direct evidence | Status | Defect | Required fix | Final proof |
| --- | --- | --- | --- | --- | --- | --- | --- |
| §2.2 R1 | Eight general-purpose 8-bit registers R0–R7; all freely readable/writable | Eight-register RF | `tb_register_file`, C01/C03/C08 | VERIFIED COMPLETE | None observed | None | [Public traces](evidence/spec/contracts.zip) |
| §2.2 R2 | R0 is not special or hardwired zero | R0 uses ordinary RF write path | C01, C03, RAM programs | VERIFIED COMPLETE | None observed | None | Same archive |
| §2.3.3 R3 | Exactly ADD SUB AND OR XOR SHL SHR CMP modify flags; all others preserve all four | WB opcode 4–B drives flags_we | ALU/flags/control benches; C04/C14/C27/C35/C40 | VERIFIED COMPLETE | Local T35 originally omitted IN | New C35 exercises both delayed directions after V=1 | [C35/C40 traces](evidence/spec/contracts.zip) |
| §2.4 R4 | 512×16 ROM, 000–1FF, hexadecimal initialization, no instruction writes | Real instr_memory plus parameterized image | ROM bench; real-top programs; netlist tests | VERIFIED COMPLETE | Previous synthesis init defect already fixed | Retain diagnostic/fix | [Synthesis](SYNTHESIS.md) |
| §2.4 R5 | 256-byte RAM, 00–FF, full 8-bit register addressing | Asynchronous read, synchronous write RAM | RAM unit; C09/C13 | VERIFIED COMPLETE | Local T13 covered only four locations | C13 covers all 256 | [C13 trace](evidence/spec/contracts.zip) |
| §2.5 R6 | Reset PC=000, all RF/flags/RAM=0, halted=0; start IMEM[0] | Synchronous reset of architectural storage | Module/core/top benches; C09 | VERIFIED COMPLETE | Original harness releases at sampling edge | New contract harness uses three reset edges and negedge release | [Harness](../sim/tb_spec_contract.v) |
| §2.5 R7 | Synchronous active-low rst_n asserted at least two clocks | Positive-edge resets | New benches use three edges | VERIFIED COMPLETE | Legacy harness retained as supplied locally | Use new race-free harness for measurements | Same harness |
| §2.6 R8 | HLT stops PC, retires no further instruction, remains halted until reset | HALTED state after retiring HLT | Top/handshake tests | VERIFIED COMPLETE | None observed | None | [Tests](../tb/tb_dsd8_top.v) |
| §2.6 R9 | Halted CPU changes no register, flag or memory | WB enables suppressed | Top quiescence checks, trace comparison | VERIFIED COMPLETE | Peripherals may continue independently | Explain CPU/peripheral distinction | Same test |
| §3.1 R10 | Assembler writes reserved bits zero; nonzero reserved behavior undefined | Original assembler retained | Independently assembled public images and decoder checks | VERIFIED COMPLETE | No trap required | Do not invent illegal-opcode rules | [Contract generator](../scripts/run_spec_contracts.py) |
| §3.4.4 R11 | IN/OUT honor ready; stall PC/RF/flags/request until accepted | Accepted-byte latch plus IO_WAIT | Volatile-input bench, C34/C35 | VERIFIED COMPLETE | Previous late-IN defect fixed; echo previously delayed after ack | New pre-ack echo | [RTL](../rtl/io_bus.v) |
| §4.2 R12 | Required module names and §5 port names/widths exactly | All names and frozen CPU/top pins retained | Named-port elaboration; interface inspection | PARTIAL | PDF §5.9 has no rst_n but R16 demands reset; current RAM adds rst_n | Instructor accept documented reset extension or supply authoritative corrected interface | [RAM](../rtl/data_memory.v); original template explicitly acknowledges ambiguity |
| §4.3 R13 | Retire in order, exactly one line per instruction | Three-state nominal core, IO_WAIT, HALTED | All ten fields of legacy/public traces | VERIFIED COMPLETE | None observed | None | [Conformance](CONFORMANCE_REPORT.md) |
| §5.6 R14 | RF reset zero; combinational reads; old data on writing edge, new next cycle | No bypass, nonblocking write | `tb_register_file` | VERIFIED COMPLETE | None observed | None | [Bench](../tb/tb_register_file.v) |
| §5.7 R15 | Pure combinational ALU; shared 9-bit ADD/SUB adder, or justified alternative | One shared arithmetic expression with complemented B | RTL inspection, 12,200 checked vectors | VERIFIED COMPLETE | None observed | None | [ALU](../rtl/alu.v), coverage log |
| §5.9 R16 | All 256 RAM bytes clear to 00 on reset | Parallel synchronous clear | Full-address unit check, C09 | VERIFIED COMPLETE | Interface ambiguity separately at R12 | None functionally | [RAM test](../tb/tb_data_memory.v) |
| §5.10 R17 | Branch cond/flags exactly §3.3; pc_load only if taken | Eight predicates | 8×16 control-unit combinations; C24/C25 | VERIFIED COMPLETE | Local T24/T25 insufficient | New all-eight taken and fallthrough programs | [Public contract results](evidence/spec/results.json) |
| §6.3 R18 | Read port1=rs1; ST read port2=rd field | ST/OUT mux selects rd | RAM, C10–C12, C31/C33 | VERIFIED COMPLETE | None observed | None | [CPU mux](../rtl/dsd8_cpu.v) |
| §7.1 R19 | Hold direction/port/data until rising-edge ready; no architectural changes waiting | IO_WAIT and latched IR | Long-wait/volatile bench and variable-delay tests | VERIFIED COMPLETE | None observed in CPU | None | [Handshake bench](../tb/tb_cpu_handshake.v) |
| §7.1 R20 | No low-request gap required; ready only with request | Request-qualified combinational ack | Continuous LED transfers, idle tests, repeated echo | VERIFIED COMPLETE | Prior idle ack fixed; new echo supports consecutive transactions | Test sustained requests | [Standard bench](../tb/tb_standard_io.v) |
| §7.2 R21 | Reserved 00–3F map as table; unmapped read=00, writes discarded; never indefinite ready-low | Switch/button/LED, hex scan, UART, standard timer, pre-ack echo | All ports/glyphs/masks/waits; serial Hi!; coexistence | PARTIAL | Frozen top has no serial pins; baseline RX held idle | Serial-capable wrapper supplied; instructor confirm desired physical connection without changing frozen top | [Standard I/O](STANDARD_IO.md), real UART wrapper/test |
| §8.2 R22 | One in-order ten-field line per retirement including HLT, none afterwards | Trace combinationally describes committing edge | Legacy 40 + public traces, top HLT | VERIFIED COMPLETE | Private stimulus unavailable | No private score claimed | [Generated report](CONFORMANCE_REPORT.md) |
| §8.2 R23 | Fields 5/6/8/9 zero when corresponding write enable zero | Qualified zero defaults | Every trace field compared | VERIFIED COMPLETE | None observed | None | Same traces |
| §8.5 R24 | Self-check every §5 module; ≥10,000 random ALU pairs covering eight operations; written report | Existing module tests + 4 new benches; 12,000 random + 200 directed | Regression, ALU bins, 5-page report | VERIFIED COMPLETE | Formal report was previously absent | Completed and page/render checked | [Verification PDF](reports/TrySync_Verification_Report.pdf), [editable source](../doc/VERIFICATION_REPORT.md) |
| §8.5 R25 | Demonstrate 00/01/7F/80/FF on both operands as coverage evidence | Measured A and B counters, eight opcode bins sum to 12,000 | `tb_alu_random` log | VERIFIED COMPLETE | Earlier invalid random indexes fixed historically | Retain raw bin counts | [Coverage](evidence/alu-coverage.txt) |

## Section-by-section obligations and exceptions

| Source and clause | Exact requirement | Current implementation | Direct evidence | Status | Defect | Required fix | Final proof |
| --- | --- | --- | --- | --- | --- | --- | --- |
| §2.1 | 8-bit data,16-bit instruction,9-bit PC,512×16 ROM,256×8 RAM,256 separate I/O ports,no stack | Unchanged processor | Source, module tests | VERIFIED COMPLETE | None observed | None | RTL/core traces |
| §2.3.1–2 | C=ninth adder bit; SUB/CMP C=1 means no borrow; sign-bit overflow equations | Shared adder and sign logic | Directed/random ALU | VERIFIED COMPLETE | None observed | None | ALU coverage and C15–C17 |
| §3.1–3.2 / Appendix A | Five field formats, all sixteen opcodes exactly defined | Existing decoder/assembler | Decoder bench, all program types | VERIFIED COMPLETE | None observed | None | Public expected/actual traces |
| §3.3 | Eight single-flag branch predicates; signed less-than uses N≠V | No ISA extensions | C24/C25; C29 all 25 boundary ordered pairs | VERIFIED COMPLETE | Original local signed test used BMI alone | New software N xor V decision paths | C29 trace and Python signed-result check |
| §3.4 | Arithmetic, logical SHR, CMP no RF write, memory routing, absolute 9-bit wrap, I/O semantics | Existing core | Unit/core/public tests | VERIFIED COMPLETE | None observed in core | None | Legacy + public programs |
| §3.5–3.6 | Worked encodings and assembly labels/convenience forms | Original tools retained | Real assembled programs, LDI/ADD ledgers | VERIFIED COMPLETE | Aliases MOV/NOT do set flags via OR/XOR | Explain alias side effects | Clock-level notebook |
| §4.1–4.3 | Required hierarchy and annotated architecture; chosen in-order microarchitecture | Multi-cycle FETCH/EXECUTE/WB + IO_WAIT/HALTED | Datapath/FSM diagrams | VERIFIED COMPLETE | Ownership not a technical inference | Separate signed ownership below | [Diagrams](assets/datapath.svg) |
| §5.1–5.8,5.10 | Frozen pins for top/core/PC/ROM/decoder/RF/ALU/flags/control | Preserved; IMAGE parameters are compatible extensions | Named-port benches | VERIFIED COMPLETE | Original top omits serial pins | Additional shell, no replacement | `dsd8_uart_top` |
| §5.9 | RAM port list lacks reset | Current RAM adds rst_n as acknowledged by original report template | Original PDF versus source/template | BLOCKED | Contradictory R16/interface | Instructor clarification | No false exact-interface claim |
| §6.1 | Recommended FSM may be minimal FETCH/EXECUTE/WRITEBACK | Current three nominal cycles | Measured traces | VERIFIED COMPLETE | Recommendation is not a five-state mandate | None | Actual control table in design report |
| §6.2–6.3 | Complete implemented control-signal table; correct CMP/ST/OUT routing | All sixteen opcodes, IN/OUT split | Control unit plus cycle-qualified report table | VERIFIED COMPLETE | Former website table was compact | Full table now supplied | [Design PDF](reports/TrySync_Design_Report.pdf), [source](../doc/DESIGN_REPORT.md) |
| §7.1–7.2 | Standard complete peripheral behavior and handshake | Synthesizable bus/UART; display polarity explicitly chosen | Standard bench + UART frame decoding | PARTIAL | Baseline board shell has no external UART pins | Use serial shell; confirm hardware mapping if required | [I/O contract](STANDARD_IO.md) |
| §7.3 / B.4 | Polled RX-valid, receive read, TX echo; scripted Hi!, non-halting loop | Original seven-instruction loop | Independent wire-level Hi! scoreboard and traces | VERIFIED COMPLETE | Local T40 was not echo | New real serial exercise | C40, `tb_uart_echo` |
| §8.1–8.3 | Golden trace comparison and first differing line; preserve supplied harness | Original local harness preserved; added race-free harness | Public generator uses unchanged course model | VERIFIED COMPLETE | Official private harness/images unavailable | Report scope | Generated report/archive |
| §8.4 T1 | T01–T08 contracts including every MOV pair | C01–C08 | All 64 MOV pairs | VERIFIED COMPLETE | Original T03 chained only seven | Added full pair program | Public archive |
| §8.4 T2 | T09–T14 incl all never-written bytes and walking ones all addresses | C09–C14 | Full RAM side effects and traces | VERIFIED COMPLETE | Original T13 four addresses | Added full-address loops | Public archive |
| §8.4 T3 | T15–T22 incl carry/borrow/overflow and constructed arithmetic SHR | C15–C22 + ALU bins | Multiple signed shift boundaries | VERIFIED COMPLETE | None observed after new coverage | None | Public archive |
| §8.4 T4 except T26 | T23–T30 flow, all conditions, unsigned/signed,256-loop | Strengthened C23–C30 | Traces and terminal assertions | VERIFIED COMPLETE | Weak original branch tests | Added faithful public cases | Public archive |
| §8.4 T26 | A branch to itself, executed once then escaped | False conditional self-target executes once; no hidden IRQ | C26 | PARTIAL | A taken unchanging self-loop cannot self-escape in frozen ISA | Instructor clarify intended stimulus/reset intervention | No fabricated completion |
| §8.4 T5 | Separate I/O/RAM, unmapped defaults,0–7 waits,IN/OUT flags | C31–C35 + standard bus test | All bytes/flags and peripheral side effects checked | VERIFIED COMPLETE | Missing IN flag and varied delays in local cases | New programs/scoreboards | Public archive, standard log |
| §8.4 T6 / B.1–B.3 | Multiply,popcount,sort,max/min entire block | C36–C39, actual top | LED5B/06; sorted eight bytes; min00/maxFF across eight | VERIFIED COMPLETE | Original T39 checked only two of three | New complete block traversal | Public traces/VCDs |
| §8.4 official forty | Reproduce supplied official traces exactly | Forty legacy traces + public contracts | Both reported separately | BLOCKED | Private suite not in public starter | Instructor run private suite | No grade asserted |
| §8.5 bug log | Every actual defect,discovery method,time-to-fix | Preserved history plus compliance findings | Before/after sources, tests | PARTIAL | Historical durations/individual finder unavailable | Unknown values explicitly retained; found-by categories complete | [Graded bug log](../doc/BUG_LOG.md), f17de7a fixes B11/B12 |
| Appendix B | Demo multiply51,popcount44,sort454 plus preload24,nonhalting UART | Existing programs retained plus UART | Real top and new wire stimulus | VERIFIED COMPLETE | 478 sort total includes24 preload | Explain counting | Current performance ledger |

## Milestones, deliverables and grading (PDF §9; kickoff slides 24–32)

Absolute milestone dates were not supplied. Relative deadlines are authoritative; historical timeliness cannot be reconstructed from current passing tests. No retrospective milestone tag is created. The PDF milestone row weights (6% each and10% M6) differ from its §9.2 aggregate milestone weight20%; instructor must resolve any grading interpretation.

| Source and clause | Exact requirement | Current implementation | Direct evidence | Status | Defect | Required fix | Final proof |
| --- | --- | --- | --- | --- | --- | --- | --- |
| §9.1 M1 end W11 | Written team ownership; annotated block diagram;16-opcode table;directories;initial CI | Names,diagrams,source,CI present | [Team dated Git record](TEAM.md) | PARTIAL | No original signed ownership/date/tag | All three confirm own files; supply original schedule | Member confirmation forms |
| §9.1 M2 end W12 | ALU,RF,decoder with self-checks and random ALU | Present; earliest upload27Oct2026 | Unit logs | PARTIAL | On-time milestone tag absent | Instructor assess actual history | Current functional proof only |
| §9.1 M3 end W13 | Fetch,T05/T01/T23,trace format | Present | Legacy and public traces | PARTIAL | No original deadline tag | Assess historical delivery separately | Current trace proof |
| §9.1 M4 end W14 | First30 contracts;populated bug log | Legacy tests existed; public coverage strengthened4Dec2026 | New report/history | PARTIAL | Some original local tests weaker than contracts; no dated tag | Retain honest late closure | Current traces |
| §9.1 M5 end W15 | All40;verification draft;partner review answered in writing | Public40;module peer test | [Peer provenance](CROSS_TEAM.md) | PARTIAL | Private suite and reciprocal review unavailable | Partner review and instructor grader | [Review packet](PARTNER_REVIEW_PACKET.md) |
| §9.1 M6 W16 | Final repository,reports,demo,individual defence | Engineering package being completed | PR and reports | PARTIAL | Human examination not performed | Demonstrate/defend in person | Viva materials are preparation only |
| §9.2 | Conformance30%,milestones20%,verification20%,design15%,individual15%;defence scales team share1.0–0.4 | Priorities followed | Source PDFp27 | NOT APPLICABLE | Marks assigned by professor | No self-awarded score | Matrix is not a grade |
| §9.3 D1 | rtl/tb/sim/doc/scripts;CI all unit+conformance,nonzero failure exit | Present,22 discovered benches,40 legacy plus public contracts | Windows run and CI | PARTIAL | Linux final CI not yet run | Publish and verify CI | PR checks |
| §9.3 D2 | Script-generated conformance report;failures include first differing line | Generated public and legacy outputs | [Report](CONFORMANCE_REPORT.md) | VERIFIED COMPLETE | Official private report unavailable | Instructor private run separate | Expected/actual/log archive |
| §9.3 D3 | 4–6-page verification report,test plan,unit/ALU coverage,closure,found-by bug log | 5-page final PDF and editable Markdown | Every page rendered; text/bounds checked | VERIFIED COMPLETE | Former formal PDF absent | Completed | [Verification PDF](reports/TrySync_Verification_Report.pdf), [validation](reports/validation.json) |
| §9.3 D4 | 6–10-page design report,FSM,implemented control table,≥5 decisions/rejected alternatives | 8-page final PDF; eight evidence-supported decisions | Every page rendered; text/bounds checked | VERIFIED COMPLETE | Former formal PDF absent | Completed | [Design PDF](reports/TrySync_Design_Report.pdf), [source](../doc/DESIGN_REPORT.md) |
| §9.3 D5 | At least two T6 programs,results visible LEDs/display/terminal | Multiply5B and popcount06 on real top | C36/C37 console/VCD; original programs retained | VERIFIED COMPLETE | Physical-board requirement absent in originals | Team presents real simulations | [Demonstrations](DEMONSTRATIONS.md) |
| §9.3 D6 | Individual oral defence10min/member,no notes | Three rehearsal packets to prepare | No attendance/defence claimed | BLOCKED | Human participation | Each student rehearses and attends | Signed human record only |
| §9.4 | Explain flags_we,200-cycle stall,CMP,trace timing,ADDI impact,overflow bin limits | Prepared answers grounded in RTL | Viva and clock-level materials | PARTIAL | Understanding cannot be certified by generated text | No-notes rehearsal per student | Individual oral assessment |
| Kickoff28–32 | CODEOWNERS,true identities,PR review,tagged grading,lint/unit/conformance,pre-push certification | Existing CI;feature PR;no invented owners | Git workflow | PARTIAL | Named A/B/C mapping and historic tags absent;Verilator not locally installed | Team supplies genuine ownership; Linux lint check | Human approval remains open |

## Retained e-learning checklist (not authenticated original)

| Source and clause | Exact requirement | Current implementation | Direct evidence | Status | Defect | Required fix | Final proof |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Retained EL01 | Introduction | Existing report + formal reports | README/site | VERIFIED COMPLETE | No source authentication | Supply announcement | Editable report |
| Retained EL02 | Team/task delegation | Names and confirmation prompts | TEAM.md | PARTIAL | Ownership unconfirmed | Individual signatures | Human forms |
| Retained EL03 | Implementation Gantt | Dated Git events,relative milestones | TEAM.md,matrix | PARTIAL | Original plan absent | Supply dated plan | No invented schedule |
| Retained EL04 | Tools/selection reasons | Real compiler/Python/Yosys versions and rationale | Evidence manifests | VERIFIED COMPLETE | Personal tool use unknown | Students confirm own use | Logs |
| Retained EL05 | System requirements | R1–R25 and clause matrix | This file | VERIFIED COMPLETE | Technical exceptions explicitly retained | Instructor clarify exceptions | Matrix/evidence |
| Retained EL06 | Additional-part introduction | PWM,timer/event separated from standardtimer | Report/site | VERIFIED COMPLETE | None | None | Real add-on tests |
| Retained EL07 | Development process | Real history and decisions | BUG_HISTORY.md | VERIFIED COMPLETE | No fabricated historical rationale | None | Source commits |
| Retained EL08 | Module implementation | Source atlas plus new bus/UART | RTL/docs | VERIFIED COMPLETE | None | None | Unit tests |
| Retained EL09 | Gradual integration | Unit→core→top→extended tests | Logs | VERIFIED COMPLETE | None | None | Real captures |
| Retained EL10 | Bugs/solutions | Genuine diagnostics preserved | Bug log | VERIFIED COMPLETE | Times unknown | Keep unknown | Regression tests |
| Retained EL11 | Testbench strategy | Directed/random/trace/side effects | 5-page Verification Report | VERIFIED COMPLETE | None for local documented scope | Private grading separate | [Page audit](reports/validation.json) |
| Retained EL12 | Own-testbench performance | 62 local baseline;separate public contracts | Logs/current metrics | VERIFIED COMPLETE | Not private grade | None | Raw results |
| Retained EL13 | Another group's bench | Pinned HAQ flags unchanged | CROSS_TEAM.md | VERIFIED COMPLETE | Module scope only | Reciprocal review separate | Real peer run |
| Retained EL14 | CPI/bottlenecks | Six profiles remeasured after bus fix | Current source-hashed metrics | VERIFIED COMPLETE | Earlier echo numbers explicitly historical | Fresh measurements supplied | [Current ledger](evidence/spec/current.json) |
| Retained EL15 | Improvements | ShadowPWM/pipeline/IRQ as proposals | Reports | VERIFIED COMPLETE | No speedup invented | None | Limits explained |
| Retained EL16 | Lessons | Evidence-grounded group lessons | Reports/bug log | PARTIAL | Individual testimony unavailable | Students write own reflections | Signed reflections |
| Retained EL17 | References | OriginalPDF,tools,pinned peer | Reports/site | VERIFIED COMPLETE | Personal use not inferred | Students confirm | Links |
| Retained EL18 | 5–10-minute video | 7:30 script and recording checklist | VIDEO.md | BLOCKED | No media found locally | Record/review/upload/test access | Real recording URL |
| Spoken feedback | Authenticated timestamped original-language transcript | No audio/media found | Filename searches and prior audio record | BLOCKED | Recording not supplied | Provide AAC/MP3 and reviewed STT | No invented transcript |
| Original e-learning | Verify exact18-item wording/later physical requirement | Retained user checklist only | Prior audit provenance | BLOCKED | Original announcement absent | Supply LMS export/screenshot | Reconcile original when supplied |

## Physical scope

Neither original PDF mandates PCB manufacture, FPGA pin mapping or placement/routing. Section9.3 requires visible integration output, which the real RTL top provides in simulation. Any later board requirement remains BLOCKED pending the original announcement/audio and a specific board/clock/pin/toolchain. Generic synthesis and zero-delay netlist simulation do not establish FPGA timing or analog PWM performance.

## Dated milestone evidence and timeliness

| Milestone / original deadline | Actual dated evidence | Current completion | Late or missing information |
| --- | --- | --- | --- |
| M1 / end W11 |20Oct2026 starter repository (`86b8c02`);1Dec engineering diagrams;4Dec complete formal control table | Technical artifacts prepared; written ownership remains PARTIAL | No signed original ownership, calendar mapping or milestone tag; on-time delivery cannot be established |
| M2 / end W12 |27Oct2026 processor upload (`a684414`);3Nov testing/runner correction (`66f8789`);4Dec fresh module and random-ALU logs | Current module tests VERIFIED COMPLETE | Original deadline/tag and member sign-off unavailable |
| M3 / end W13 |27Oct2026 core upload;3Nov trace-runner record;4Dec fresh C01/C05/C23 and unchanged legacy trace matches | Current fetch/writeback/JMP/trace evidence VERIFIED COMPLETE | Original milestone timestamp/tag unavailable; current pass is not an on-time claim |
| M4 / end W14 |27Oct2026 local suite;1Dec accepted-read/coverage audit (`6328113`);4Dec stronger public T1–T4 contracts | Public contract coverage and real bug log prepared | Earlier local names did not cover all stated contracts; original tagged assessment remains unknown |
| M5 / end W15 |3Dec2026 pinned external HAQ module result;4Dec forty public runs and5-page verification report | PARTIAL: technical public package prepared | Official private stimulus and signed reciprocal review/written partner approval absent |
| M6 / W16 |3Dec PR #2 merge;4Dec PR #3 merge (`1338f029`), formal reports and real T6 output captures | PARTIAL: engineering artifacts ready for assessment | Individual oral defences and actual human recording/approvals remain outstanding |

Dates are repository author/publication dates or actual current evidence dates, not reconstructed labour durations. The [team record](TEAM.md) retains their provenance. No original grading tags exist in the inspected repository, and none is backdated or invented here.
