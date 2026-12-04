# M5 reciprocal design-review packet — human approval outstanding

**Status: PARTIAL / human review BLOCKED.** Specification §9.1 M5 requires a partner design review with findings answered in writing. The public HAQ flags bench has been executed unchanged against TrySync; it is independently useful stimulus, not a partner's signed review of our design. No partner identity, approval or reciprocal response is fabricated.

## Ready-to-send technical packet

| Required record | Prepared material | Human completion |
| --- | --- | --- |
| Our reviewed module | `rtl/io_bus.v` and `rtl/uart.v`; frozen CPU-side contract, [I/O specification](STANDARD_IO.md), new benches | Partner chooses scope and records reviewed commit/hash |
| Partner reviewed module | Pinned HAQ `flags_reg` bench source/provenance already documented; no claim that its author's RTL was reviewed in a meeting | Partner supplies authoritative RTL revision and review permission |
| Findings from our actual inspection | Idle-ready/accepted-byte historical bugs; new missingUART/timer/hex andechoacceptancegaps; explicitoverrun/framingchoices | Discuss findings, add real reviewer comments |
| Written engineering responses | Fixed request qualification,latchedIN,completebus/pre-ackecho; scoreboards and trace/netlist proofs | Partner verifies responses against published compliance revision |
| Verified fixes / justified no-change | NoCPUISAchange; noIRQentryinvented; frozen top unchanged;serialshellprovided;RAMresetambiguityretained | Instructor/partner acknowledges interface interpretation |
| Reviewer approval | Not supplied | Name,GitHubidentity,date,revision,and explicit approved/change-requested verdict |

## Response form (copy one per genuine finding)

- Reviewer and partner group: **to supply**.
- Reviewed repository/module/revision/hash: **to supply**.
- Finding and reproducible test: **to supply**.
- Team response and actual implementation/no-change rationale: **to supply**.
- Fixing commit and regression output: **to supply**.
- Reviewer retest and approval/date: **to supply**.

Ask a partner to run the real public tests, inspect one accepting read edge and one PWM blank interval, and raise actual findings. Keep their own words and response history in the PR or signed record. Do not backdate the M5 review or equate a downloaded bench with attendance. The [existing importer contract](CROSS_TEAM.md) specifies trusted-source review,hashing and nonzero failure handling.
