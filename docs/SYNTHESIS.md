# Generic synthesis and post-synthesis verification

**Tool:** Yosys 0.71, git `b4c586fd3`, provided by `yowasp-yosys==0.71.0.0.post1285`. It is installed in the isolated, Git-ignored Windows environment `build/yosys-venv`; the environment and tool caches are not submission artifacts.

**Fresh local rerun (10-Dec-2026):** all seven configured tops synthesized successfully; every top passed structural checks with zero inferred latches. The 40 CPU golden-trace comparisons and six post-synthesis benches passed. `python scripts/run_synthesis.py --check` then revalidated the generated counts, netlists, traces and artifacts.

**Fresh local rerun (25-Dec-2026):** `python scripts/run_synthesis.py --yosys yowasp-yosys` repeated the seven-top synthesis on this Windows host. The resource counts below were reproduced, all seven targets again had zero inferred latches, and 40 netlist trace comparisons plus six netlist benches passed. The synthesis summary and affected gate evidence were refreshed and then passed `python scripts/run_synthesis.py --check`.

**Retained 4-Dec baseline:** seven real generic netlists, zero inferred latch cells, successful structural checks, and **46 separately reported post-synthesis checks**. These are unplaced generic bit cells from `synth -noabc`, not FPGA LUTs, BRAM blocks, maximum clock frequency, timing closure, ASIC area or measured power. The unchanged CPU and add-ons are retained; standard-I/O completion changes the extended-system counts and adds UART/bus/serial-system targets.

## Measured resources

| Synthesized top | Generic primitive cells | Flip-flop bits | Combinational cells | Latch cells | Logged Yosys warnings |
|---|---:|---:|---:|---:|---:|
| `dsd8_cpu` | 5713 | 2169 | 3544 | 0 | 0 |
| `pwm_controller` | 1426 | 140 | 1286 | 0 | 0 |
| `interrupt_controller` | 980 | 80 | 900 | 0 | 0 |
| `dsd8_interrupt_top` | 9101 | 2499 | 6602 | 0 | 0 |
| `io_bus` (UART pins enabled) | 687 | 110 | 577 | 0 | 0 |
| `uart` | 266 | 45 | 221 | 0 | 0 |
| `dsd8_uart_top` | 6493 | 2279 | 4214 | 0 | 0 |

The previous extended result was8561cells/2420FFbits; the current increase is540cells/79FFbits. No FPGA resource percentage is inferred. The serial system is bound to padded `sim/uart_echo.hex`; its synthesized public pins independently echo Hi! in `sim/tb_uart_gate.v`. [Serial-system hierarchy](assets/synthesis/dsd8_uart_top.svg) · [bus](assets/synthesis/io_bus.svg) · [UART](assets/synthesis/uart.svg).

The script recursively counts **instances**, including both PWM channel instances, from actual Yosys JSON and checks every primitive-type count against `stat -json`. It rejects residual unmapped cells and inferred latches. The generic memory-mapping pass turns the CPU's 256×8 RAM into 2048 flip-flop bits plus access logic; the RF adds 64 bits. This explains much of the CPU's total. It is not a vendor BRAM utilization report.

The extended top is synthesized with `IMAGE="sim/interrupt_smoke.hex"`, a padded 512-word program. Its fixed ROM is optimized into combinational logic; image changes can alter resource counts and require resynthesis. The core-only top accepts an external instruction input and can run the 40 programs without resynthesis. Hierarchy is preserved rather than flattened, so unused child output logic may remain. ABC optimization is deliberately not part of these measured runs.

## Real synthesized block hierarchies

![Synthesized CPU hierarchy, generated from actual netlist module instances](assets/synthesis/dsd8_cpu.svg)

![Synthesized extended-system hierarchy](assets/synthesis/dsd8_interrupt_top.svg)

[PWM hierarchy](assets/synthesis/pwm_controller.svg) · [Timer hierarchy](assets/synthesis/interrupt_controller.svg). Edges in these diagrams denote **module containment**, not pin-level signal routing. Full signal connections and mapped primitives are retained in the [netlist JSON/Verilog artifacts](evidence/synthesis/summary.json). The existing [source-level datapath](assets/datapath.svg) remains the signal-flow explanation.

## Real defect found and fixed

1. **Original source failed elaboration:** Yosys reported `Can't resolve function name $fopen` at `rtl/instr_memory.v:23`. The ROM used a simulator file-handle probe inside initialization. [Original diagnostic](evidence/synthesis/rom-before.log) and [original source revision/hash](evidence/synthesis/rom-before.json) are retained.
2. **A first correction was insufficient:** guarding `$fopen` but leaving procedural zero-fill before `$readmemh` produced an all-zero synthesized ROM in this lowering flow. The system executed NOPs, reached PC=100 rather than halting, and failed with `cycles=300 LED=00`. [Actual failed netlist smoke output](evidence/synthesis/rom-zero-init.log) is retained. A clean structural report alone would have missed the functional failure.
3. **Final correction:** under `SYNTHESIS`, ROM initialization uses only `$readmemh` with the padded image. Under ordinary simulation, the existing zero-fill and optional-file probe remain together. The script requires 512 words for the bound image. A missing synthesis image fails rather than silently producing a zero ROM. There is no ISA or CPU instruction-timing change.
4. **Verification:** all four corrected tops synthesize, and the image-bound full-system generic netlist now completes in **225 active clocks**, drives LED=`A5`, exercises both complementary PWM pairs without observed overlap, disables PWM before HLT and holds the final outputs.

## Post-synthesis simulation

| Netlist check | Observed result | Scope |
|---|---|---|
| CPU T01–T40 | **40/40 trace matches** | Every retirement field compared against the repository golden traces; original trace harness used for functional comparison, not CPI |
| CPU volatile-input handshake | PASS | Accepted A6 survives later idle-bus DE; read/write stalls and retirement counts |
| Two-channel PWM demo | PASS | Actual phase/output sequence, dead-time and non-overlap |
| Period-255 PWM sweep | PASS | All five duty settings, zero dead-time |
| Timer/event bench | PASS | Threshold, countdown, event flags, masking, priority and clearing |
| Image-bound extended system | PASS | 225 active clocks, LED=A5, both PWM sides observed, no output overlap and final disabled outputs |
| Image-bound serial system | PASS | Real serial input48/69/21, independent output frame decoder observes Hi!; public pins only |

The40trace checks plus six benches are **46executions on a synthesized implementation**, separate from the **62-case current RTL baseline**,40overlapping public contract executions and the public HAQ flags-register result. They do not add46new independent coverage cases or establish a private-grader score. No SDF delays,routed parasitics,setup/hold timing or physical behavior were modeled. The original ROM failure logs remain preserved.

![VCD-derived generic-netlist system outputs](assets/synthesis/system-gate.svg)

This waveform comes from the actual generic-netlist simulation. The [retained VCD](evidence/synthesis/system-gate.vcd.gz) is rechecked for the 225 active clocks, LED/halt result, and non-overlap at every output-change timestamp after reset. [Actual CPU netlist traces](evidence/synthesis/gate-traces.zip) are also retained and independently compared during offline validation.

## Artifacts and reproduction

- [Complete source/artifact hashes, primitive counts, exact synthesis scripts and simulator logs](evidence/synthesis/summary.json)
- Statistics: [CPU](evidence/synthesis/dsd8_cpu-stat.json), [PWM](evidence/synthesis/pwm_controller-stat.json), [timer](evidence/synthesis/interrupt_controller-stat.json), [extended system](evidence/synthesis/dsd8_interrupt_top-stat.json)
- Complete compressed logs: [CPU](evidence/synthesis/dsd8_cpu.log.gz), [PWM](evidence/synthesis/pwm_controller.log.gz), [timer](evidence/synthesis/interrupt_controller.log.gz), [extended system](evidence/synthesis/dsd8_interrupt_top.log.gz)
- Mapped Verilog: [CPU](evidence/synthesis/dsd8_cpu.v.gz), [PWM](evidence/synthesis/pwm_controller.v.gz), [timer](evidence/synthesis/interrupt_controller.v.gz), [extended system](evidence/synthesis/dsd8_interrupt_top.v.gz)

Optional installation in a dedicated environment:

```powershell
python -m pip install --index-url https://pypi.org/simple yowasp-yosys==0.71.0.0.post1285
python scripts/run_synthesis.py --yosys yowasp-yosys
```

Alternatively provide a full path to native `yosys`/`yowasp-yosys`, or set `YOSYS`. Generation requires Yosys, Icarus and Python. The official PyPI index was used after the default package source stalled during download. Executables and caches stayed outside Git.

The core flow for each top is `read_verilog -sv -defer` → optional image binding → `hierarchy -check` → `proc` → `opt` → `check -assert` → `synth -noabc` → `check -assert` → statistics/JSON/Verilog. The exact executed script for every top is in the manifest and local `build/synthesis/<top>/run.ys`.

Offline validation needs only the standard-library Python tools:

```powershell
python scripts/run_synthesis.py --check
python scripts/validate_report.py
```

Target-board selection, pin/clock constraints, FPGA technology mapping, place/route, timing analysis and a real board demonstration remain separate work. The missing audio/e-learning announcement still prevents confirming whether the instructor additionally requires physical implementation.
