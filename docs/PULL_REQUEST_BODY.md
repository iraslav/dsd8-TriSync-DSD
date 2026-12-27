## Summary

Submit the full TrySync CPU/PWM engineering implementation and evidence to instructor `main`, including actual source, compressed original VCDs, GTKWave screenshots, generic netlists/reports, offline website and editable PowerPoint.

The dedicated branch `submission/final-trysync-dsd8-2026-12-03` includes all four requested commits (`e5e75f5`, `c6e6aac`, `5978aad`, `358757e`) and normally merges instructor `main` at `20a91e0`. The two instructor-only faculty README commits are preserved in ancestry. Their full README is also retained as `docs/reference/FACULTY_README_2026-12-03.md`; the current README reconciles its explanations with current evidence and same-checkout links. The earlier instructor documentation branch `docs/organize-reference-files-2026-12-03` is preserved.

The branch includes earlier CPU handshake fixes, PWM RTL and tests, measured report/presentation work, followed by the final engineering audit:

- Exact `LDI R1,5; LDI R2,3; ADD R3,R1,R2; HLT` ASM/HEX and real RTL waveform: 12 edges, R3=08, flags=0000.
- Race-free real-ROM/top three-iteration loop: 48 edges, 16 retirements, taken/taken/not-taken branches.
- Every-edge tables and offline-validated VCD measurements for four programs.
- Single integrated CPU/timer/PWM waveform: 52 edges and 17 retirements with no PWM reprogramming; measured 16/24-clock periods and 1/2-clock gaps.
- Separately counted public HAQ flags bench: five directed checks and 3000 random cycles PASS, pinned source/hash/provenance. No peer RTL imported.
- Nine-group comparison, audio blocker, e-learning status matrix, publication audit and updated presentation/video script.
- Generic synthesis for CPU, PWM, timer and extended system; real mapped netlists/counts/hierarchy diagrams. ROM synthesis initialization corrected after reproduced frontend/zero-ROM failures; 40 CPU trace matches and five netlist benches pass.

## Verification performed locally

```powershell
python scripts/run_all.py
python scripts/build_clock_evidence.py --check
python scripts/run_partner.py tests/partner/haq_flags.v --top tb_flags_reg
python scripts/validate_report.py
python scripts/run_synthesis.py --check
```

62 local unique PASS (22 benches + 40 repository traces), two duplicate sample pipelines reported separately, zero local failures/blocked, Icarus syntax PASS. The six original profiles and PWM sweep are remeasured. (Historical 3-Dec ledger: 18 benches + 40 traces = 58 unique PASS.) The external module result and supplementary teaching captures do not inflate the current count. CI also executes the pinned peer bench.

The regression, validator, clock-evidence check and pinned HAQ bench were rerun successfully on the reconciled submission tree. Synthesis offline validation recounts all four netlists, checks zero latches, and verifies the retained 40 trace comparisons plus five netlist benches. Original RTL, diagrams and presentation are retained. No executable tool distributions were added.

## Instructor inspection

Start at `README.md` for the complete evidence map. Inspect `rtl/pwm_controller.v`, `rtl/dsd8_cpu.v`, `tb/`, `docs/assets/waveforms/`, `docs/evidence/`, `docs/SYNTHESIS.md` and `docs/assets/presentation/TriSync_DSD8_Final_Viva.pptx`. Download/clone the branch to render `docs/index.html` offline; GitHub's HTML source view is not the rendered website. Live Pages hosting is not configured/confirmed.

`docs/FINAL_HANDOFF.md` contains a separate checklist for Muhammad Zuhaib, Farooq Ahmed and Abdul Wasia plus a recording-ready 7:30 plan based on the existing storyboard. Their signatures and the actual video remain pending.

## Remaining team/instructor actions

Audio and original e-learning announcement were absent; no transcript is claimed. A real video, individual contribution sign-off, reciprocal design review and private-grader confirmation remain open. Generic synthesized resources and zero-delay netlist checks are documented separately from the RTL ledger. No physical FPGA utilization, timing closure or analog PWM measurements are claimed. Confirm whether a physical-board demonstration is required.

Review the Files changed and Checks tabs, run the private grader if available, and merge this PR with a normal merge commit to preserve the recorded history. After merge, verify all RTL/tests/evidence/report/presentation files on instructor `main`, CI results and publication settings. See `docs/FINAL_PROJECT_AUDIT.md` and `docs/PUBLICATION.md`.
