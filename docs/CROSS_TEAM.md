# Partner bench handoff

No partner bench or review is on file. The adapter smoke check uses **our own** `tb_cpu_handshake.v`; it is not an external result.

1. Ask the partner for a trusted, self-contained Verilog/SystemVerilog bench, top name, module under test, spec revision and expected outcome. Review it before running. Pairwise module benches may instantiate the §5 ports by name. `data_memory` also needs `rst_n`. No IRQ pin exists. The simulation working directory is the repository root; agree on any relative fixture paths in advance.
2. Drive synchronous active-low reset through at least two rising edges. Drive stimulus away from the sampling edge. On failure use `$fatal(1,...)` or print a line beginning `FAIL`; on successful self-check print `PASS: <top>` and `$finish`. `STATUS: PASS` and `TESTBENCH: PASS` also work. No verdict, missing tools or compilation failure is BLOCKED. 60-second timeouts bound each step.
3. From the root run `python scripts/run_partner.py path/to/peer.v --top tb_peer`. It copies the input to `build/partner/`, compiles **only the selected top** with our `rtl/*.v`, and records the input hash, top, verdict and simulator output/diagnostic in `build/partner/result.json`. Non-PASS returns nonzero. Archive that file with the submitted source, interface/version and reviewer; a later import overwrites this scratch directory.
4. To check the import route before handoff: `python scripts/run_partner.py tb/tb_cpu_handshake.v --top tb_cpu_handshake`. Keep partner evidence separate from `sim/tests/` and the local case count.
