## Summary

Submit the full TrySync CPU/PWM engineering implementation and evidence branch, rather than only linking a README to a different fork. Retain the instructor's faculty-report update when resolving README conflicts.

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
python scripts/run_all.py --lint-only
python scripts/build_evidence.py
python scripts/build_clock_evidence.py
python scripts/run_partner.py tests/partner/haq_flags.v --top tb_flags_reg
python scripts/validate_report.py
python scripts/run_synthesis.py --check
```

58 local unique PASS (18 benches + 40 repository traces), two duplicate sample pipelines reported separately, zero local failures/blocked, Icarus syntax PASS. The six original profiles and PWM sweep are remeasured. The external module result and supplementary teaching captures do not inflate the 58 count. CI also executes the pinned peer bench.

## Remaining team/instructor actions

Audio and original e-learning announcement were absent; no transcript is claimed. A real video, individual contribution sign-off, reciprocal design review and private-grader confirmation remain open. Generic synthesized resources and zero-delay netlist checks are documented separately from the RTL ledger. No physical FPGA utilization, timing closure or analog PWM measurements are claimed. Confirm whether a physical-board demonstration is required.

After merge, verify all RTL/tests/evidence/report/presentation files on instructor `main`, CI results and publication settings. See `docs/FINAL_PROJECT_AUDIT.md` and `docs/PUBLICATION.md`.
