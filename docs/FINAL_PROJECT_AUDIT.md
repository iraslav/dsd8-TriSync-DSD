# Final project audit · 2026-12-03

> **Historical 3-Dec audit.** PRs #2 and #3 have since merged. Standard-I/O implementation, current62-case baseline, seven synthesis targets,46netlist checks and required8/5-page reports are covered by the [4-Dec original-spec compliance matrix](FINAL_SPEC_COMPLIANCE_MATRIX.md) and [current evidence](compliance.html). Pending merge/absent-I/O claims below retain their historical scope.

**TrySync DSD-8 · Sukkur IBA University, Pakistan · Digital System Design**

**Sukkur IBA University:** Abdul Wasia (Department of Computer Systems Engineering, Group Leader), Farooq Ahmed (Department of Computer Systems Engineering), and Muhammad Zuhaib (Department of Electrical Engineering).

## Main finding

The existing CPU, PWM, timers, test infrastructure and report already implement most of the written request. The current regression reproduces **22 benches + 40 local golden-trace comparisons = 62 unique PASS**, zero failures/blocked, and **two separately reported duplicate sample pipelines**. (Historical 3-Dec ledger: 18 benches + 40 traces = 58 unique PASS.) Icarus null-target syntax/elaboration passes. Fresh evidence generation reproduces the archived six performance profiles and five period-255 PWM duty cases.

The recording is missing and speech recognition is unavailable: [audio status and written requirements](PROFESSOR_AUDIO_REQUIREMENTS.md). Therefore **what the professor actually said in the audio is unknown**. The original e-learning announcement is also unavailable; the checklist below is the one supplied in the user's written request.

**Synthesis follow-up:** an isolated Yosys installation made generic synthesis possible. A real ROM synthesis defect was found and corrected. Four tops now have actual netlists/resource reports and **45 separately reported post-synthesis checks pass**. [Complete synthesis report and retained failures](SYNTHESIS.md).

## Requirement / implementation / verification / evidence / remaining work

COMPLETE means the stated local engineering deliverable is present and verified to the described scope. PARTIAL indicates a genuine remaining delivery requirement. BLOCKED is used where missing input/tooling prevents verification. OPTIONAL means no mandatory requirement was established by the retained specification; it can become required after instructor confirmation.

| Requirement | Implemented | Verified | Evidence | Remaining Work |
|---|---|---|---|---|
| Audio transcript and authenticated spoken instructions | BLOCKED | No audio was listened to/transcribed | [Audio record](PROFESSOR_AUDIO_REQUIREMENTS.md) | Supply recording, recognition engine and reviewed multilingual transcript |
| 8-bit CPU, RF/ALU, 9-bit PC, 512×16 ROM, 256-byte RAM | COMPLETE | RTL audit, module benches and local traces | [Width/source explanation](CLOCK_LEVEL_ENGINEERING.md), [atlas](modules.html) | Private grading suite remains independent |
| Exact LDI/ADD teaching program | COMPLETE | 1205/1403/4650/F000, 12 edges/4 retirements, R3=08, ZNCV=0000 | [ASM](../sim/ldi_add.asm), [real waveform](assets/waveforms/viva-add.svg), [record](evidence/clock-level.json) | Team must rehearse signal tracing |
| CMP/branch three-iteration demo | COMPLETE | 48 edges/16 retirements; taken/taken/not-taken; final R1=00,R2=03 | [Cycle ledger](evidence/clock-cycles.md), [real ROM/top VCD](assets/waveforms/viva-loop.vcd.gz) | None for stated example |
| ST/LD and delayed IN/OUT | COMPLETE | Walkthrough 47 edges; RAM[2A]=05; accepted IN at 385 ns, WB at 395 ns | [Engineering explanation](CLOCK_LEVEL_ENGINEERING.md), [edge ledger](evidence/clock-cycles.md) | Baseline UART/30–31 timer/scanned display are separately incomplete |
| PWM dual channels, period/duty/dead-time/readback/reset | COMPLETE | Unit/integration benches, limits, full 65535 wrap, live writes | [PWM RTL](../rtl/pwm_controller.v), [pulse counts](evidence/pwm.json), [atlas](modules.html) | No analog/board claims |
| Five P=255,T=0 PWM duty cases | COMPLETE | 0/64/128/191/255 actual high samples per period | [Sweep dataset](evidence/pwm-duty-sweep.json), [five waveform views](execution.html#pwm-duty) | None for stated simulated sweep |
| PWM independence during CPU timer work | COMPLETE | 52-edge interval, 17 retirements, no PWM writes; phase advance, 160/240 ns periods, 1/2-clock gaps | [Combined waveform](assets/waveforms/concurrent-pwm.svg), [machine record](evidence/clock-level.json) | None for stated digital proof |
| Timer/event polling and clearing | COMPLETE | Threshold, one-shot countdown, masks, W1C, priority, CPU polls 00/11 | [Timer explanation](CLOCK_LEVEL_ENGINEERING.md), [source](../rtl/interrupt_controller.v), [waveform](assets/waveforms/poll.svg) | No automatic CPU IRQ/ISR exists |
| Local verification and six measured performance profiles | COMPLETE | 58 local cases + 2 duplicate pipelines; all retained VCDs and values rechecked | [Regression](evidence/regression.log), [results](evidence/results.json), [CPI](evidence/performance.json) | Independent private grader results |
| Another group's compatible bench | COMPLETE for module scope | HAQ flags bench PASS: 5 directed + 3000 random cycles | [Pinned source](../tests/partner/haq_flags.v), [provenance/result](evidence/partner-haq-flags.json) | Does not establish cross-team CPU/system verification or a signed design review |
| Nine-group engineering comparison | COMPLETE | Public inventories and README contents inspected, revision-pinned | [Matrix](GROUP_COMPARISON.md), [inventory](evidence/external-repositories.json) | Peer results other than the named bench not reproduced |
| Architecture/FSM/datapath/module documentation | COMPLETE | Source-aligned diagrams, interfaces, VCD views and actual synthesized module hierarchies | [Atlas](modules.html), [schematic supplement](CLOCK_LEVEL_ENGINEERING.md), [synthesized hierarchies](SYNTHESIS.md) | Board-specific implementation schematic remains open |
| Generic synthesis/resource counts | COMPLETE for generic flow | Four Yosys tops; zero latch cells/warnings; 40 trace matches plus five netlist benches | [Real netlists, counts, logs and failure/fix](SYNTHESIS.md) | FPGA mapping, place/route, timing and physical validation |
| Physical FPGA/PCB implementation | OPTIONAL / not implemented | No board/constraints/build/measurements | [Proposed implementation](index.html#physical) | Confirm course requirement, board/part/clock/pins/toolchain, implementation and bench capture |
| Presentation and speaker notes | COMPLETE | Existing 31 slides reviewed; all have notes; concurrent-PWM slide updated | [Editable deck](assets/presentation/TriSync_DSD8_Final_Viva.pptx), [notes](FINAL_PRESENTATION_NOTES.md) | Team approval and practice |
| Recorded 5–10-minute video | PARTIAL | Script exists; recording absent | [7:30 script](VIDEO.md) | Record, review and publish with viewer permissions |
| Team contributions and original dated Gantt | PARTIAL | Names and dated Git milestones exist | [Team record](TEAM.md), [timeline](index.html#team) | Individual sign-off, personal reflections and original schedule confirmation |
| Full project visible to instructor | COMPLETE for review; main merge pending | Full final source/evidence pushed to instructor-hosted `submission/final-trysync-dsd8-2026-12-03`; all four requested commits and instructor-main history preserved | [PR #2](https://github.com/iraslav/dsd8-TriSync-DSD/pull/2), [publication record](PUBLICATION.md) | Instructor reviews checks/source and merges PR into main |

## E-learning checklist supplied in the request

| # | Item | Status | Evidence / action |
|---|---|---|---|
| 1 | Introduction | COMPLETE | [Report brief](index.html#overview) |
| 2 | Team and task delegation | PARTIAL | [Team record](TEAM.md); named personal ownership needs member confirmation |
| 3 | Implementation Gantt chart | PARTIAL | [Dated milestones and clearly labeled proposed windows](index.html#team); original duration plan unavailable |
| 4 | Tools and selection reasons | COMPLETE | [Tools cards](index.html#tools), presentation slide 7 |
| 5 | System requirements | COMPLETE | [R1–R25 audit](IMPLEMENTATION_AUDIT.md), [source-width explanation](CLOCK_LEVEL_ENGINEERING.md) |
| 6 | Additional part introduction | COMPLETE | [PWM architecture/register map](index.html#addons) |
| 7 | Development process | COMPLETE | [Design decisions, before/after](IMPLEMENTATION_AUDIT.md), [bug history](BUG_HISTORY.md), Git milestones |
| 8 | Module-by-module implementation | COMPLETE | [All fourteen RTL files plus the PWM channel submodule](modules.html) |
| 9 | Gradual integration | COMPLETE | [Unit→core→real-top→extended-system evidence](IMPLEMENTATION_AUDIT.md), [verification results](results.html) |
| 10 | Bugs and solutions | COMPLETE | [Actual failures and fixes](BUG_HISTORY.md) |
| 11 | Testbench strategy | COMPLETE | [Verification strategy](results.html), [ALU coverage](evidence/alu-coverage.txt) |
| 12 | Own-testbench performance | COMPLETE | [58-case ledger](evidence/results.json), [CPI](evidence/performance.json) |
| 13 | Another group's testbench performance | COMPLETE for a module | [HAQ flags result](evidence/partner-haq-flags.json), [limits](CROSS_TEAM.md) |
| 14 | CPI and bottlenecks | COMPLETE | [Measured supplement](CLOCK_LEVEL_ENGINEERING.md), [performance report](results.html#performance) |
| 15 | Possible improvements | COMPLETE | [Evidence-based design limits](IMPLEMENTATION_AUDIT.md), [physical proposal](index.html#physical) |
| 16 | Engineering lessons learned | COMPLETE at group level | [Three evidence-supported lessons](index.html#reflection); individual reflections pending |
| 17 | References | COMPLETE | [Original specification and tool references](index.html#references), [pinned peer sources](GROUP_COMPARISON.md) |
| 18 | Five-to-ten-minute video | PARTIAL | [Script and checklist](VIDEO.md); real recording is missing |

## New work performed in this audit

* Re-ran regression, explicit syntax checking, original evidence generation and report validation against the existing implementation.
* Added the exact minimal assembly/HEX demonstration and fresh real-ROM/top captures for it and the existing three-iteration loop.
* Implemented `scripts/build_clock_evidence.py`: reads actual VCD values before/after every active edge, compares baseline retirement sequences and RF reconstruction to the course model, verifies CPI accounting, and measures autonomous PWM period/dead-time/non-overlap during timer software execution.
* Added 332 active-edge records across four programs (12+48+47+225), an offline-checkable machine record, cycle tables and two new waveform views. The six original performance profiles and 58-case count retain their meanings.
* Ran the reviewed public HAQ bench unchanged against TrySync `flags_reg`; archived exact matching upstream/local SHA-256, pinned commit, scope and console PASS. No external RTL was imported.
* Surveyed all nine requested instructor-hosted repositories; added source-pinned comparison and publication-gap records.
* Linked the evidence into the engineering site and updated the presentation's autonomy claim to use a combined integrated trace.

The first final-audit pass demonstrated no new RTL defect in simulation. The subsequent synthesis/netlist checks **did** expose a ROM implementation problem: simulation-only `$fopen` blocked elaboration, and the first attempted correction produced zero instructions after memory lowering. The synthesis path now loads only the padded image, and the full netlist program passes. Both actual failures are retained in [the synthesis report](SYNTHESIS.md). The older idle-ready and late-IN fixes belong to commit `6328113`. No CPU/ISA replacement was made, and checker-development corrections are not extra passing cases.

## Physical scope

The original specification §9.3 requires a demonstration of at least two integration programs with visible results and an individual oral defence. It does not explicitly demand board programming, PCB manufacture or FPGA timing closure. The retained simulation profiles show multiply LED=5B and popcount LED=06, with true RTL captures. The requested audio/e-learning clarification is unavailable, so a later physical requirement needs human confirmation. Generic Yosys synthesis now has [actual netlists, primitive counts and post-synthesis functional checks](SYNTHESIS.md); Icarus `-t null` alone is not a latch/resource/timing report. These generic results do not establish FPGA mapping or timing closure. [The board proposal](index.html#physical) supplies the remaining prerequisites without fabricating a part, pins or physical utilization.

## Human completion and publication

Supply the audio/e-learning announcement; confirm contributions and schedule; conduct/answer the partner design review; record the video; confirm board expectations and private grading. The [full submission is published in instructor PR #2](PUBLICATION.md) with both histories preserved. The instructor-main merge remains pending. [Individual sign-off checklists and recording-ready plan](FINAL_HANDOFF.md) identify the remaining human work.
