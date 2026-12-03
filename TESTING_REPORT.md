# Verification report · 2026-12-03

**58 unique PASS, 0 FAIL, 0 BLOCKED; 2 additional pipeline PASS; RTL syntax PASS.** [Case-by-case HTML](docs/results.html) · [JSON](docs/evidence/results.json) · [actual console output](docs/evidence/regression.log) · [specification traceability](docs/IMPLEMENTATION_AUDIT.md). The pre-audit run had 54 unique cases; the latest additions include a real instruction ROM, baseline wrapper, direct CPU/volatile responder and a full-period PWM duty sweep.

## Method and evidence

* **Unit**: PC increment/load/hold/wrap; independent RF reads and write collision; all 256 RAM locations cleared, then walking-one writes/reads; sparse ROM endpoints and no clock; field decoder, flags and ALU; control predicates across 8 conditions × 16 flag words. See the [module atlas](docs/modules.html) for each bench, expectation and observed sample.
* **Random and directed**: 200 deterministic corner triples (5×5×8) and 12,000 valid bounded-random operand/operation triples against a behavioural ALU reference. The ten operand corner bins and eight opcode bins are recorded in the [simulator report](docs/evidence/alu-coverage.txt). Zero unknown stimuli permitted. Hitting these bins does not mean every operand pair or transition has been tried.
* **Integration**: `tb_dsd8_top` uses the actual ROM and asserts the walkthrough's LED, RAM, flags, HLT PC, instruction count and post-HLT quiescence. `tb_cpu_handshake` drives a transfer-scoped read value, waits in both directions and checks the held request and exactly two accepts. [Handshake bug and negative result](docs/BUG_HISTORY.md).
* **Golden comparison**: each local T01–T40 image executes in `tb_dsd8`. Compare ten fields per retirement (uppercase normalization), including zero unused write fields and final HLT. The evidence build additionally reassembles every input with the course assembler and checks the stored gold against course simulator and [actual DUT traces](docs/evidence/baseline-traces.zip). Two extra sample pipelines run all steps separately but duplicate T36/T37; do not add them to the coverage total.
* **Timer**: A up match, B loaded countdown, continuation/stop, simultaneous 16-bit wrap, sticky sources, pending mask, 5A readback, W1C and fixed-priority order. In the CPU run only A is enabled, polled twice at 58, reported and cleared. The priority ID demonstration is in the **unit** bench. No automatic interrupt entry was tested or implemented.
* **PWM**: separate A/B phase engines, exact output sequences and startup, non-overlap/unknown checks, exact blank counts on both transitions, direct read/write of bytes and integrated readback to RAM F0–FA. Directed tests include zero/one/two/FFFF periods, D=0, D=P, D>P, max duty/dead-time, pulse suppression, one complete 65,535-clock wrap, synchronous reset while active, disable/re-enable and live period/duty changes. See [actual pulse counts](docs/evidence/pwm.json) and [CPU port transactions](docs/evidence/smoke-io.tsv). Multi-byte writes are not atomic.
* **Duty sweep**: the separate period-255 test checks all 255 phase clocks for each duty 0, 64, 128, 191 and 255 with zero dead-time. Measured A-high/A-low/both-off counts are 0/0/255, 64/191/0, 128/127/0, 191/64/0 and 255/0/0, respectively. The zero-duty both-off behavior reflects current RTL; there is no analog voltage measurement. [VCD-derived summary](docs/evidence/pwm-duty-sweep.json).
* **Supplementary clock evidence**: exact four-word LDI/ADD run takes 12 edges/4 retirements, produces R3=08 and flags=0000; existing three-iteration loop takes 48 edges/16 retirements on the real ROM/top with race-free reset release. Both traces match the course reference. [332-edge ledger across four programs](docs/evidence/clock-cycles.md), [raw captures and measurements](docs/evidence/clock-level.json).
* **Autonomous PWM**: a single integrated capture measures 17 CPU retirements over 52 edges during timer programming/polling/clearing, with no PWM writes. A/B phase advances continue every edge, measured periods are 160/240 ns, blank gaps are 1/2 clocks, and all recorded output changes after synchronous reset are checked for non-overlap. [Combined waveform](docs/assets/waveforms/concurrent-pwm.svg).
* **Actual external bench**: public HAQ `tb_flags_reg.v` at pinned commit `022e2752fda1f636df160e2a1add99304b05f8ac` passes five directed checks and 3000 random cycles against our RTL. Exact upstream/local hashes match. This separately reported module test is not added to the 58 local cases or described as an external CPU/system result. [Source/provenance/console](docs/CROSS_TEAM.md).

## Clock accounting

Count the rising edges from first active FETCH through the edge committing HLT inclusive; count `retire` at setup on those edges. Count stalls when `(rd || wr) && !ready`. Exclude reset and observation/drain cycles. Count unique LD/ST addresses, not nonzero bytes or reset writes. Use assembler instruction count before padding for ROM storage. Compare the bench counters with a second pass over the VCD; this is RTL time, not host runtime or functional simulator steps.

| Program | Reset + execution to HLT | Execution | Retired | Stalled edges | CPI | ROM / 512 words | RAM touched / 256 B |
|---|---:|---:|---:|---:|---:|---:|---:|
| multiply | 156 | 153 | 51 | 0 | 3.000 | 12 | 0 |
| popcount | 135 | 132 | 44 | 0 | 3.000 | 11 | 0 |
| bubblesort (includes preload) | 1437 | 1434 | 478 | 0 | 3.000 | 46 | 8 |
| T34 echo | 17 | 14 | 4 | 2 | 3.500 | 4 | 0 |
| walkthrough | 50 | 47 | 14 | 5 | 3.357 | 16 | 1 |
| interrupt_smoke (extended top) | 228 | 225 | 75 | 0 | 3.000 | 71 | 11 |

The original harness's final `Cycles` is not this measurement. It releases reset at a clock edge and waits additional edges to flush the trace. Dedicated profile benches release reset at a falling edge. [Underlying monitors, executed addresses count, final LEDs and last stores](docs/evidence/performance.json). Baseline profiles compare to the course model; add-on expectations come from the unit/integration scoreboards because that model does not implement PWM or timer events.

## Reproduction and closure

The [README commands](README.md#reproduce-from-the-repository-root) ran with Windows, Python 3.14.7, Icarus 12.0 development build `s20150603-1539-g2693dd32b`, vvp and GTKWave 3.3.100. Unit/wave/syntax use `-g2012`; frozen trace comparison uses `-g2005`. The five named GTKWave captures were opened and inspected; [source hashes and windows](docs/assets/waveforms/manifest.json) accompany the full compressed dumps, PNGs and scalable timing views. The VCD warning that Icarus cannot dump the SystemVerilog `$unit` package does not refer to any measured signal. Short course-assembler images can produce `$readmemh` short-file warnings; IMEM is zero-filled first.

The regression establishes an RTL simulation baseline for the included programs. It does not establish complete spec peripheral coverage, unbounded formal properties, X-propagation under arbitrary inputs, timing closure, physical non-overlap or a private grader score. The explicit remaining risks, peer-bench handoff and board prerequisites are listed in the [delivery matrix](docs/IMPLEMENTATION_AUDIT.md#delivery-matrix).

The final [requirement audit](docs/FINAL_PROJECT_AUDIT.md) records missing audio/e-learning inputs, recording/member sign-off and instructor-main publication work. The validator also checks the 31-slide editable deck and speaker notes, local source/report links and the new clock evidence. Headless Edge checks all six report pages at 390- and 1440-pixel viewports, decodes their images, and exercises the existing teaching model/offline dashboard behavior; those browser checks are distinct from RTL results.
