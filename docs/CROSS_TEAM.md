# Partner bench handoff

## Actual external result · 2026-12-03

**PASS:** the public HAQ `tb/tb_flags_reg.v`, pinned to commit `022e2752fda1f636df160e2a1add99304b05f8ac`, was reviewed and executed against TrySync `flags_reg`. It checks five directed cases (reset priority, hold, Z/V bit order) and 3000 random clock cycles against an independent model. It has no fixture files or external commands; stimuli/checks avoid the sampling edge. The Verilog is unchanged, stored under a different local filename.

- [Original pinned source](https://github.com/iraslav/DSD8-HAQ/blob/022e2752fda1f636df160e2a1add99304b05f8ac/tb/tb_flags_reg.v)
- [Local attributed test stimulus](../tests/partner/haq_flags.v)
- [Provenance, exact upstream/local hash and actual simulator result](evidence/partner-haq-flags.json) · [console](evidence/partner-haq-flags.log)
- Command: `python scripts/run_partner.py tests/partner/haq_flags.v --top tb_flags_reg`

This is an external **module** test result, separate from the 58 local cases. It is not an external CPU/system result or evidence of a signed reciprocal design review. HAQ's integrated CPU bench was also inspected but is incompatible without adaptation: it expects forwarding peripheral pins, segment signals, internal CPU control names and fixtures absent from this interface. It was not run or reported as passing. No peer RTL was copied.

The earlier adapter smoke check used **our own** `tb_cpu_handshake.v`; that remains a local adapter check, not an external result.

## Import/reproduction contract

1. Ask the partner for a trusted, self-contained Verilog/SystemVerilog bench, top name, module under test, spec revision and expected outcome. Review it before running. Pairwise module benches may instantiate the §5 ports by name. `data_memory` also needs `rst_n`. No IRQ pin exists. The simulation working directory is the repository root; agree on any relative fixture paths in advance.
2. Drive synchronous active-low reset through at least two rising edges. Drive stimulus away from the sampling edge. On failure use `$fatal(1,...)` or print a line beginning `FAIL`; on successful self-check print `PASS: <top>` and `$finish`. `STATUS: PASS` and `TESTBENCH: PASS` also work. No verdict, missing tools or compilation failure is BLOCKED. 60-second timeouts bound each step.
3. From the root run `python scripts/run_partner.py path/to/peer.v --top tb_peer`. It copies the input to `build/partner/`, compiles **only the selected top** with our `rtl/*.v`, and records the input hash, top, verdict and simulator output/diagnostic in `build/partner/result.json`. Non-PASS returns nonzero. Archive that file with the submitted source, interface/version and reviewer; a later import overwrites this scratch directory.
4. To check the import route before handoff: `python scripts/run_partner.py tb/tb_cpu_handshake.v --top tb_cpu_handshake`. Keep partner evidence separate from `sim/tests/` and the local case count.
