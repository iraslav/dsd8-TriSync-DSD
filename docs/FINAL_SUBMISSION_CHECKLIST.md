# Final submission checklist · 2026-12-03

## Current compliance additions · 4 December 2026

- [x] [Original-specification matrix](FINAL_SPEC_COMPLIANCE_MATRIX.md), all R clauses, sections, milestones, deliverables and retained e-learning items.
- [x] Synthesizable standard UART/timer/hex display and corrected pre-ack echo; real serial Hi! and all0–7delay bins verified.
- [x]62current local baselinePASS (22benches+40unchanged traces); two sample duplicates separate;40overlapping public contract executions.
- [x] Seven generic synthesis targets, zero inferred latches,46netlist executions including public-pin serial Hi!.
- [x] [Design PDF8pages](reports/TrySync_Design_Report.pdf), [Verification PDF5pages](reports/TrySync_Verification_Report.pdf), editable Markdown sources and rendered-page validation.
- [x] [Two T6 demonstrations](DEMONSTRATIONS.md), [individual viva guides](viva/SYSTEM_ANSWERS.md), [partner review packet](PARTNER_REVIEW_PACKET.md), explicit interface/private/human blockers.
- [x] Instructor PRs #2 and #3 merged before this work; current base1338f029. New compliance PR status is recorded in [PUBLICATION.md](PUBLICATION.md).

The3-Dec quantities below are preserved historical checks, not the current test/synthesis count.

## Prepared and locally verified

- [x] Editable 16:9 viva deck with 28 main slides, 3 backup slides and notes on every slide.
- [x] Plain-English slide-by-slide notes and source references.
- [x] LDI, ADD and CMP/BNE loop examples include actual HEX and VCD-derived timing views.
- [x] The supplementary CMP/BNE loop retires 16 instructions; its RTL trace matches the course reference trace and finishes with R1=00, R2=03.
- [x] PWM duty sweep at period 255 and dead-time 0 measures the output pins for duties 0, 64, 128, 191 and 255.
- [x] Regression: 18 self-checking benches + 40 repository traces = 58 unique PASS; 2 duplicate sample pipelines are reported separately.
- [x] Report validator checks retained VCD hashes, 29 original plus 2 supplementary waveform views, 5 GTKWave screenshots, 6 original performance profiles plus 2 teaching runs, and local HTML/Markdown targets.
- [x] External links cited by the report returned HTTP 200 in the link check.
- [x] Video narration and recording checklist are prepared.
- [x] Exact four-instruction LDI/ADD ROM run: 12 edges, R3=08; race-free real-top loop: 48 edges and two taken branches.
- [x] Every-edge ledger and combined CPU/timer/PWM capture prove autonomous 16/24-clock PWM periods and 1/2-clock dead-time during timer software execution.
- [x] Public HAQ flags bench reviewed and run unchanged: five directed checks + 3000 random cycles PASS, separately archived with exact source provenance.
- [x] Nine requested groups inspected; pinned engineering comparison and current instructor-branch publication gap documented.
- [x] Four generic Yosys synthesis targets, real primitive/flip-flop counts, zero latch cells, retained diagnostics and netlist-derived hierarchy diagrams.
- [x] ROM synthesis initialization fixed and verified through 40 synthesized-CPU traces plus five netlist benches, including the 225-clock extended-system smoke run.

## Must be completed or confirmed by the team

- [ ] Each student confirms their own responsibilities and signs a first-person contribution/reflection statement. Git history does not prove complete individual ownership.
- [x] Signed-out playback of the [demonstration video](https://youtu.be/VkzEDX9iVrg) confirmed by the group leader.
- [ ] Independently review the video's technical content against the linked evidence and obtain team approval. Confirm whether the 13:41 upload meets the instructor's time limit; if 5–10 minutes is required, submit a shorter cut or obtain approval.
- [ ] Conduct a reciprocal partner-team design review and answer findings in writing. The completed public HAQ module-bench run is not that review.
- [ ] Confirm the instructor's private grading suite independently; the 40 local programs are not that suite.
- [x] Prepare the [Basys 3 Artix-7 implementation and JTAG guide](ARTIX7_FPGA.md); wrapper startup and restart passed simulation.
- [ ] If hardware validation is required, run Vivado implementation, review timing and DRC, program the Basys 3 and capture the actual LED result.
- [ ] Do not claim automatic CPU interrupt entry, physical FPGA/PCB or analog PWM measurements. UART/standardtimer/hexdisplay now have genuine digital RTL tests; original-top serial-pin interpretation remains qualified.
- [x] Publish the report through [the team's GitHub Pages site](https://abdul-wasia.github.io/dsd8-TriSync-DSD/).
- [ ] Confirm the section/session and instructor details, and complete each student's ten-minute no-notes defence.
- [ ] Supply missing professor audio/e-learning announcement and authenticate additional requirements.
- [x] Publish the full final engineering branch and open [instructor PR #2](https://github.com/iraslav/dsd8-TriSync-DSD/pull/2), preserving the four requested commits and instructor-main history; see [publication status](PUBLICATION.md).
- [x] PR #2 and PR #3 merged into instructor `main`; compliance work starts from the merged source/evidence.

The [final human handoff](FINAL_HANDOFF.md) provides a named checklist for each student and the proposed 7:30 walkthrough. The walkthrough is a script, separate from the uploaded demonstration.

## Reproduce the local checks

```powershell
python scripts/run_all.py
python scripts/run_all.py --lint-only
python scripts/build_clock_evidence.py --check
python scripts/run_partner.py tests/partner/haq_flags.v --top tb_flags_reg
python scripts/validate_report.py
```

The deck is at [TriSync_DSD8_Final_Viva.pptx](assets/presentation/TriSync_DSD8_Final_Viva.pptx), and the accompanying notes are in [FINAL_PRESENTATION_NOTES.md](FINAL_PRESENTATION_NOTES.md).
