# Instructor publication and safe synchronization · 2026-12-03

## Verified repository state

Read-only `git fetch origin`, `git ls-remote`, tree and history inspection established:

| Location | Inspected revision | What is actually available |
|---|---|---|
| Local starting checkout | `4b5d63ee01be392f6a0b668838e81f36d06bba2b` | Full CPU/PWM/report/presentation work plus organized reference materials |
| `origin` | `https://github.com/iraslav/dsd8-TriSync-DSD.git` | Both fetch and push URLs point to the instructor repository |
| Instructor default `main` | `20a91e0d3ea9ef82cda9619394ea683f91b6610e` | Earlier source snapshot plus a newer faculty README pointing to the team fork |
| [Instructor-hosted full-project branch](https://github.com/iraslav/dsd8-TriSync-DSD/tree/docs/organize-reference-files-2026-12-03) | `4b5d63ee01be392f6a0b668838e81f36d06bba2b` | The full prior engineering source, tests, website and presentation are available on this branch |
| Team fork `main` | `7f183bc03e4f63f1d5b8e533e38caa760ec7d763` | Remote tip verified with `git ls-remote`; not silently used as the instructor's default checkout |
| New local improvement branch | `improvement/final-engineering-2026-12-03` | Clock evidence, external module test, comparison, corrected synthesis-ready ROM, actual generic netlists/resource reports and final audit; publication is pending |

**The complete latest submission is not yet on the instructor's default main.** At the audit starting point, `git rev-list --left-right --count origin/main...HEAD` returned `2 13`: two instructor-main commits and thirteen local-side commits are not shared. The two instructor-main commits are the faculty README update `76df730` and its PR merge `20a91e0`; their diff is README-only. They are real repository work and must be reconciled, not force-overwritten.

`git ls-tree -r --name-only origin/main rtl scripts docs` confirms that instructor-main has **no `rtl/pwm_controller.v`, no `scripts/build_evidence.py`, no `scripts/validate_report.py`, and no current `docs/` report**. A README hyperlink to the fork does not resolve that source-delivery gap. The full existing instructor branch is stronger evidence than the default README alone, but the new local changes still need publication.

## Prepared publication route

Local engineering/report commits are created on the new improvement branch. No push, remote-main update, force-push or PR creation is claimed by this audit. GitHub CLI `gh` was not available on PATH, so authenticated PR creation was not performed. The commands below are a **human-run publication plan**, not a record of completed publication.

1. Inspect current status and all included commits, not only the newest one:

```powershell
git status --short --branch
git remote -v
git fetch origin
git log --oneline origin/main..HEAD
git diff --stat origin/main...HEAD
git diff origin/main...HEAD -- rtl tb scripts .github README.md
```

2. Reconcile the newer faculty README using a normal merge:

```powershell
git merge origin/main
```

If README conflicts, preserve the faculty report's useful explanations while updating its links to the actual full contents in this branch, adding the new real evidence, removing obsolete “no peer bench” claims, and distinguishing local versus published state. Review the conflict resolution before committing. Do not resolve by globally selecting “ours/theirs” or replacing history. `git merge --abort` returns to the pre-merge state if needed.

3. Run the checks on the final merge result:

```powershell
python scripts/run_all.py
python scripts/run_all.py --lint-only
python scripts/run_partner.py tests/partner/haq_flags.v --top tb_flags_reg
python scripts/validate_report.py
git diff --check
git status --short --branch
```

4. When the team is ready to publish, use a normal branch push and PR, with authenticated access. Install/use `gh` if available, then:

```powershell
git push -u origin improvement/final-engineering-2026-12-03
gh pr create --repo iraslav/dsd8-TriSync-DSD --base main --head improvement/final-engineering-2026-12-03 --title "Submit full TrySync engineering evidence and final audit" --body-file docs/PULL_REQUEST_BODY.md
```

This pushes the **full branch history and project**, including prior RTL fixes, PWM implementation and verification artifacts. If direct instructor-repository push is not permitted, publish the branch to the authorized team fork and use `--head Abdul-Wasia:improvement/final-engineering-2026-12-03` in the PR instead. Select the actual authorized repository deliberately; do not repoint `origin` behind the team's back.

5. After the instructor merges, fetch and verify the source tree on `origin/main`, CI checks and the report links. Confirm `rtl/pwm_controller.v`, the 18 benches, archived data, new teaching evidence, report and PPTX are all present. A PR URL is evidence of review availability, not evidence of merge. Enabling GitHub Pages and checking the actual hosted URL is a separate repository setting.

## Ready-to-use review links

The [existing full branch versus instructor-main comparison](https://github.com/iraslav/dsd8-TriSync-DSD/compare/main...docs/organize-reference-files-2026-12-03) lets the instructor inspect the earlier complete work immediately. The new improvement branch will only have a remote comparison after it is pushed. [PR body](PULL_REQUEST_BODY.md) and [final audit](FINAL_PROJECT_AUDIT.md) are prepared locally.
