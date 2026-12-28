# Instructor publication and safe synchronization · 2026-12-03

## Live public site · team repository

The [public engineering site](https://abdul-wasia.github.io/dsd8-TriSync-DSD/) is hosted by `Abdul-Wasia/dsd8-TriSync-DSD`. The [team repository's Actions history](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD/actions) reports the live build and regression status.

- `python scripts/build_public_site.py` generates the deployable static engineering site into `build/public-site/` from editable `site/` sources plus an explicit allowlist of report, dashboard, evidence, document, report and source assets. It creates `report.html`, copies the report’s assets with relative paths, and validates local links.
- The generated site is base-path aware for `/dsd8-TriSync-DSD/` and `/`, uses no backend or external request before user interaction, and keeps the dashboard’s offline launch buttons separate from the static replay, explorer and PWM teaching models.
- `node scripts/check_public_site.mjs` passes local Chrome checks at 390 and 1440 pixels for both base paths, including navigation, replay, explorer, PWM, video click-to-load, gallery decoding, report, anchors, overflow, console and network assertions. Screenshots and results are retained only in ignored build output (`build/public-site-review/`).
- `.github/workflows/pages.yml` publishes only `build/public-site` through the `github-pages` environment. The build is restricted to `Abdul-Wasia/dsd8-TriSync-DSD`, and deploys are restricted to that repository's `main` branch. This publication is independent of instructor PR #5.

## Instructor review publication · 25 December 2026

The final-review branch [`submission/january-01-final-review`](https://github.com/iraslav/dsd8-TriSync-DSD/tree/submission/january-01-final-review) is published. [PR #5](https://github.com/iraslav/dsd8-TriSync-DSD/pull/5) targets instructor `main`, is open and unmerged. Branch-push and PR Actions runs passed for the reviewed implementation; the live [Checks tab](https://github.com/iraslav/dsd8-TriSync-DSD/pull/5/checks) is authoritative for the latest documentation-only follow-up commit. No merge is authorized here. The GitHub Pages API returns HTTP 404; an administrator must enable Pages separately if a public hosted site is required. The [January 1 review record](JANUARY_01_FINAL_REVIEW.md) documents full local and clean-checkout results and remaining human tasks.

### Read-only review of PR #5

- Reviewed head `78a7e1f366909ad910b93077724bd762cbdf0a90` against instructor base `23a3553df2101a99bc1314cbe84973ff86aa2769`. GitHub reported **open, mergeable**, with passing [PR regression](https://github.com/iraslav/dsd8-TriSync-DSD/actions/runs/51800042239) and [branch regression](https://github.com/iraslav/dsd8-TriSync-DSD/actions/runs/51800036396) at that head. No review, comment, push, or merge was submitted to GitHub.
- The diff adds live dashboard simulation, a viewer-only bench and evidence/docs. It does not change `rtl/`, `sim/` or `tools/`; no original processor or reference-model change was found there.
- Follow-up for the live dashboard: [`live_execution` acquires the shared run lock before writing response headers](https://github.com/iraslav/dsd8-TriSync-DSD/blob/78a7e1f366909ad910b93077724bd762cbdf0a90/dashboard/server.py#L88-L107), outside the cleanup `try/finally`. If sending headers raises on a disconnect, the lock can remain held. Put header emission inside the protected scope and add a disconnect test in a separate authorized change. This is a code-review finding, not an observed test failure.

## Current verified baseline · 4 December 2026

[PR #2](https://github.com/iraslav/dsd8-TriSync-DSD/pull/2) and [PR #3](https://github.com/iraslav/dsd8-TriSync-DSD/pull/3) are merged. Instructor `main` was fetched at `1338f029` before the current compliance branch. The branch `fix/final-spec-compliance-2026-12-04` is pushed and [PR #4 — Complete original-spec I/O compliance and required DSD-8 reports](https://github.com/iraslav/dsd8-TriSync-DSD/pull/4) is **OPEN, mergeable, awaiting review**, targeting `main`. Engineering commit `f17de7a` and evidence/report commit `3d35db6` are attributed by GitHub to the authenticated `Abdul-Wasia` account using the user-confirmed noreply identity. The work is explicitly AI-assisted, not an inferred personal ownership statement.

The initial compliance checks for `3d35db6` both completed successfully: [branch-push regression](https://github.com/iraslav/dsd8-TriSync-DSD/actions/runs/47316247233), [pull-request regression](https://github.com/iraslav/dsd8-TriSync-DSD/actions/runs/47316524263). They run fresh unit/local conformance, fresh public C01–C40 contracts, the pinned HAQ module bench and report/source/asset validation on Ubuntu, then upload actual test artifacts. Use [PR #4 Checks](https://github.com/iraslav/dsd8-TriSync-DSD/pull/4/checks) for subsequent status. All171changed paths were reviewed from the paginated GitHub file list; frozen core/ISA, old goldens, course references and original harness are preserved. No direct main push, force-push or history rewrite occurred.

The [current original-spec matrix](FINAL_SPEC_COMPLIANCE_MATRIX.md), [reports and measurements](compliance.html) supersede the old open-merge and partial-I/O status below. Private grading, interface interpretations and authentic human approvals remain as stated in the matrix; a passing CI run does not complete those tasks.

## Historical publication record · 3 December 2026

The remainder of this section is a preserved record of the initial PR #2 publication. Its open-PR/merge instructions and58-case/four-target quantities were true at that time, not current merge or compliance status.

**The full engineering submission has been pushed to the instructor repository and [pull request #2 is open](https://github.com/iraslav/dsd8-TriSync-DSD/pull/2).** Instructor `main` has not been merged by this publication task. The actual video and individual contribution sign-offs remain pending.

| Item | Verified state |
|---|---|
| Instructor repository / `origin` | `https://github.com/iraslav/dsd8-TriSync-DSD.git` for both fetch and push |
| Dedicated final branch | [`submission/final-trysync-dsd8-2026-12-03`](https://github.com/iraslav/dsd8-TriSync-DSD/tree/submission/final-trysync-dsd8-2026-12-03) |
| Review PR | [#2: Submit complete TrySync DSD-8 implementation and final engineering evidence](https://github.com/iraslav/dsd8-TriSync-DSD/pull/2), base `main` |
| Existing instructor documentation branch | [`docs/organize-reference-files-2026-12-03`](https://github.com/iraslav/dsd8-TriSync-DSD/tree/docs/organize-reference-files-2026-12-03), retained at `4b5d63e` |
| Original improvement branch | `improvement/final-engineering-2026-12-03`, retained locally at `358757e` |
| Team fork | `https://github.com/Abdul-Wasia/dsd8-TriSync-DSD`; its `main` tip was `7f183bc` at inspection and was not overwritten |
| Instructor `main` at reconciliation | `20a91e0`, preserved as a merge parent |
| Reconciliation commit | `a521137`: normal merge of instructor `main`, reconciled README, preserved faculty reference and student/recording handoff |
| Authentication | GitHub CLI installed through WinGet; existing Git credential authenticated as `Abdul-Wasia`, with WRITE access to instructor repository |
| Live website | GitHub Pages API returned HTTP 404 for both repositories; no live deployment is claimed. The complete offline site is in Git. |

## History preservation

Before reconciliation, instructor `main` and the final improvement branch had **2 / 17** unshared commits (`git rev-list --left-right --count origin/main...HEAD`). The two instructor-only commits were faculty README change `76df730` and PR merge `20a91e0`.

A dedicated submission branch was created from `358757e` and normally merged `origin/main`. Only README conflicted. The final README combines current measurements, reproduction steps, CPU/PWM explanations, CPI and a same-checkout evidence map. The instructor's full prior README is also retained in [the historical faculty reference](reference/FACULTY_README_2026-12-03.md), with a notice identifying superseded pending-status claims. Both histories remain reachable.

The initial reconciliation had **0 / 18** unshared commits relative to instructor `main`; the subsequent publication-record commit also belongs to the submission. All four requested commits are ancestors:

- `e5e75f5` — clock-level execution, autonomous PWM and external flags bench.
- `c6e6aac` — final audit, viva evidence and handoff.
- `5978aad` — ROM synthesis initialization fix and actual generic-netlist verification.
- `358757e` — refreshed regression evidence for synthesis-ready RTL.

Publication used a normal push of the dedicated branch and `gh pr create`. No force-push, direct instructor-main push or executable-tool-distribution commit was used. The technical source, diagrams, captures, synthesis artifacts and PowerPoint match `358757e`; this finalization adds/reconciles delivery documentation.

## Verification and evidence available in the PR

The following checks passed locally during finalization; regression and report validation were repeated on the reconciled submission tree:

```powershell
python scripts/run_all.py
python scripts/build_clock_evidence.py --check
python scripts/run_partner.py tests/partner/haq_flags.v --top tb_flags_reg
python scripts/validate_report.py
python scripts/run_synthesis.py --check
```

- **58/58 unique RTL PASS:** 18 benches + 40 local reference traces; 0 FAIL, 0 BLOCKED; two duplicate sample pipelines pass separately; RTL lint PASS.
- Report integrity: VCD hashes and exact SVG re-renders, five GTKWave screenshots, six performance profiles, instruction/clock/concurrent-PWM measurements, local HTML/Markdown targets and the 31-slide deck with notes.
- Four actual generic synthesis tops, zero inferred latches, archived 40 netlist trace matches and five netlist benches verified offline. Fresh synthesis/netlist regeneration was not needed for this publication.
- Pinned public HAQ flags bench rerun PASS separately from the 58-case ledger.
- New handoff changes pass `git diff --check`. The whole historical PR diff also reports pre-existing Markdown hard-break whitespace and license-file EOF spacing; these do not affect the passing technical checks.

The [current README](../README.md) maps all requested deliverables to committed files: PWM RTL, CPU architecture/schematics, real instruction waveforms and original VCD archives, GTKWave captures, generic synthesis diagrams/reports/netlists, post-synthesis checks, bench results, CPI tables, offline engineering website and final PowerPoint. The initial published reconciliation's GitHub tree hash matched the local tree exactly (`68a0f6e728115eaf22317f24e9c07e7f5595b2fc`); its untruncated remote tree contained all inspected source/evidence/deck paths with nonzero blob sizes.

**GitHub CI:** both initial reconciliation runs completed successfully: [branch push](https://github.com/iraslav/dsd8-TriSync-DSD/actions/runs/47158948227) and [pull request](https://github.com/iraslav/dsd8-TriSync-DSD/actions/runs/47158971908). Use the PR's [Checks tab](https://github.com/iraslav/dsd8-TriSync-DSD/pull/2/checks) for the latest result after documentation updates. The `DSD-8 RTL` workflow runs the regression, pinned HAQ bench and report validator on Ubuntu.

## What sir needs to do

1. Open [PR #2](https://github.com/iraslav/dsd8-TriSync-DSD/pull/2). Read the submission README and **Files changed**, and check the **Checks** tab.
2. Browse actual `rtl/`, `tb/`, `docs/evidence/`, `docs/assets/waveforms/`, `docs/SYNTHESIS.md` and the editable deck. All are in the instructor-hosted submission branch.
3. To view the rendered website, download/clone the branch and open `docs/index.html` locally. GitHub's HTML file view displays source; it is not the rendered report.
4. Run the independent/private grader if available and confirm any board-specific requirement from the original announcement/audio.
5. Review and merge the PR into `main`, preferably **Create a merge commit** to retain the recorded commit ancestry. Review availability does not mean it has already been merged.
6. After merge, verify the source/evidence on `main`. If live hosting is required, enable Pages from `main:/docs` and verify the real published URL.

Reviewer checkout and reproduction:

```powershell
git clone --branch submission/final-trysync-dsd8-2026-12-03 https://github.com/iraslav/dsd8-TriSync-DSD.git
```

From the cloned repository root, install Python 3.10+ and Icarus Verilog on PATH, then run the verification commands above. GTKWave is optional for live waveform inspection. The [synthesis guide](SYNTHESIS.md) documents optional Yosys regeneration separately.

After merge, verify reachability and assets in an existing checkout:

```powershell
git fetch origin
git merge-base --is-ancestor origin/submission/final-trysync-dsd8-2026-12-03 origin/main
git ls-tree -r --name-only origin/main rtl tb docs
```

## Remaining student work

The [final handoff](FINAL_HANDOFF.md) has individual checklists for Muhammad Zuhaib, Farooq Ahmed and Abdul Wasia, plus the existing storyboard's 7:30 recording plan. They must sign their own contributions, record/review/publish the actual video, complete reciprocal review and supply the missing audio/e-learning requirements. See [the final checklist](FINAL_SUBMISSION_CHECKLIST.md). `20261203_144601.aac` was absent both at the project root and under the expected `sir_audio_package` path; no transcription is claimed.
