# Contributing (team workflow)

1. **Branch per module or feature.** `git checkout -b alu-shift-fix`.
2. **Open a pull request into `main`.** Paste what `make conformance` actually did.
3. **Check the regression.** `.github/workflows/regression.yml` defines Icarus tests and report validation for pushes and PRs; local results are not a hosted run.
4. **Request a module review.** Confirm ownership with the team. No CODEOWNERS mapping or branch-protection setting has been verified.
5. **Merge.**

## Before your first push

```
./scripts/install_hooks.sh
```

This installs a pre-push hook that runs `make lint && make test`
before every push -- the same checks CI runs, on your own machine,
before you wait for a round trip to GitHub.

## At each milestone deadline

```
git tag m3          # or m4, m5, m6, final -- whichever is due
git push --tags
```

The kickoff calls for grading tagged commits. Only tag real, team-approved milestones; no historical milestone tags are inferred by this report.

## Keeping the bug log honest

Add verified observations to [the bug ledger](docs/BUG_HISTORY.md) using `doc/bug_log_template.md` for new investigations, with an honest `found by` field. This is graded, and it is
also the data your verification report's "unit tests are cheap,
integration bugs are expensive" argument depends on -- an empty or
after-the-fact bug log is easy to spot.
