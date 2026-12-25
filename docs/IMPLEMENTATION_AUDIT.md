# DSD-8 implementation audit · 2026-12-01

> **Historical inspection record.** The confirmed UART/timer/hex/echo gaps below are addressed in `f17de7a`; see [current standard I/O](STANDARD_IO.md), [original-spec matrix](FINAL_SPEC_COMPLIANCE_MATRIX.md) and [fresh measurements/reports](compliance.html). The original screenshots and quantities remain dated evidence. Button debouncing is not an added requirement: the PDF defines already-debounced inputs.

**2026-12-03 follow-up:** [current final audit](FINAL_PROJECT_AUDIT.md) adds the exact minimal ADD run, per-clock tables, combined autonomous-PWM proof, a genuine scoped [HAQ module-bench PASS](CROSS_TEAM.md), nine-group comparison and instructor-publication status. Historical findings below retain their original scope.

**Generic synthesis follow-up:** [Yosys results](SYNTHESIS.md) now cover four tops, real netlists, resource counts, synthesized hierarchies and 45 netlist checks. A ROM initialization defect was found through actual synthesis and full-system netlist simulation and is corrected; original failure logs are retained.

**2026-12-25 video follow-up:** the team supplied the [demonstration URL](https://youtu.be/VkzEDX9iVrg). Signed-out playback and technical-content review remain pending. The historical media inventory below reflects the original audit date, not the current supplied URL.

**Finding:** the 8-bit core runs the repository’s 40 programs in order, but those programs do not establish complete conformance to the professor’s specification. The PWM and timer/event functions exist only in the extended system. Their strongest evidence is a CPU program that writes the registers, reads them back, drives both PWM pairs, polls a real timer flag, clears it and halts with LEDs = `A5`.

## Scope and starting point

The local checkout began at `073d18b`, with `origin` pointing at the classroom parent (`iraslav`), not the named team fork. Read-only fetch of the [team repository](https://github.com/Abdul-Wasia/dsd8-TriSync-DSD) confirmed a further **documentation-only** commit `49641cc` (README showcase, assessment plan, `docs/index.html`). Its history and existing report were incorporated before revising the report. No remote or team identity was reassigned. Local tool-distribution files are not project contributions.

| Material inspected | Engineering conclusion |
|---|---|
| [Binding specification](../DSD8-Processor-Project-Specification.pdf) §§2–8, Appendix B; [kickoff](../DSD-8%20Processor%20Project%20Kickoff.pdf) | Requirements below use the numbered R clauses. A/B/C in the PDF are **roles**, not identified people. |
| `rtl/`, `tb/`, `sim/peripherals.v` | Eleven baseline modules, two optional peripheral blocks and their wrapper; `pwm_controller.v` also defines the channel submodule. No CPU IRQ, vectors, handler stack, NN accelerator or board-specific shell. |
| `sim/tests/`, `scripts/generate_conformance.py`, `tests/conformance/` | Local T01–T40 generator uses root-level assembler/simulator. Public starter `86b8c02` contained two samples, not 40 independent grader images. Stored gold was preserved. The collector independently reassembles all 40 with `tools/dsd8asm.py` and checks **all lines** against starter `tools/dsd8sim.py` and actual RTL. |
| `sim/*.asm/.hex`, both Python assembler/simulator pairs | Root assembler normally pads to 512; course assembler emits only used words. Root simulator treats ports as a byte array; the course model has functional standard I/O, but no add-on timers/PWM and no stall timing. They are not interchangeable cycle models. Use the stricter course assembler for range checks (root masks operands). |
| `Makefile`, runners, hooks, build outputs | Unit discovery excludes only the conformance harness. Functional trace comparison ignores letter case, not field values/order. Samples are counted separately. Default “lint” is Icarus null-target elaboration, **not** Verilator `-Wall`. Verilator, vendor synthesis and place/route were not available on PATH. |
| `web/`, standalone interactive HTML, existing faculty site, docs/guides/reports and slide decks | The two teaching simulators are JavaScript models, not RTL. The old dashboard displayed canned traces and could announce PASS after an API error. The prior faculty page explicitly labelled its hand-drawn PWM diagram illustrative. Legacy slides/roadmaps are design/history aids, not timing, authorship or physical proof. |
| Git history and tracked board/media artifacts | No board part/package, constraint file, PCB, implementation run, recorded video or partner submission. A template mentioning Vivado is not an implementation. No milestone tags establishing on-time delivery. |

### Before and after

The initial `python scripts/run_all.py` returned **14 benches + 40 comparisons = 54 PASS**, plus two duplicate pipelines and syntax PASS. That result masked an idle-ready violation, late sampling of volatile I/O, and incomplete random stimulus accounting. New tests **failed before** the protocol fixes (`A6` accepted but `DE` written; idle acknowledge high). Commit `6328113` corrects those issues, adds direct ROM/core/top checks and expands coverage. No ISA, frozen golden trace, image in `sim/tests`, or conformance harness was changed by this audit. The historical audit run returned **17 + 40 = 57 PASS**. The latest run adds a dedicated PWM sweep and returns **18 + 40 = 58 unique PASS**, two additional pipeline PASS, zero fails/blocked. See the [latest regression log](evidence/regression.log) and [bug ledger](BUG_HISTORY.md).

## Requirement → module → test → evidence

“Tested” below means exercised to the stated extent in simulation, not formal proof. Every module has an [interface, RTL excerpt, expectation and measured timing figure](modules.html). Bench names refer to `tb/<name>.v`. T numbers refer to the [actual baseline traces](evidence/baseline-traces.zip).

| Spec | Requirement and implementation | Test / observed evidence | Qualification |
|---|---|---|---|
| R1–R2 | Eight writable bytes, including R0 (`register_file`) | `tb_register_file`, T01; R0 used as address in [walkthrough](evidence/walkthrough.trace) | No hardwired zero. |
| R3 | Only ADD/SUB/AND/OR/XOR/SHL/SHR/CMP update `flags_reg` | `tb_alu`, `tb_flags_reg`, T04/T14–T21/T27/T35 | CMP commits flags but no RF write. |
| R4 | 512 × 16 read-only word ROM | `tb_instr_memory`: sparse image at 000 and 1FF plus zero fill; `tb_dsd8_top` | Harness `tb_dsd8` substitutes its own IMEM array. Missing IMAGE leaves a zero ROM. |
| R5, R16 | 256 × 8 data RAM; reset clears all bytes | `tb_data_memory`: all addresses reset, written and read; T09–T14 | Async read/sync write, no separate read enable. |
| R6–R7 | Active-low synchronous reset, PC/RF/flags/RAM/halted reset state | PC, RF, flags, RAM benches; direct CPU/top benches hold reset across ≥2 positive edges | Legacy `tb_dsd8` releases reset at `#15`, coincident with a posedge despite a “3 cycles” comment. Kept for trace compatibility; **not** used for CPI. |
| R8–R9 | HLT holds PC, suppresses retire/writes until reset | `tb_dsd8_top` checks four settled post-halt cycles and write enables; `tb_cpu_handshake` checks exact retire count | Quiescence of the CPU, not a freeze of free-running external peripherals. |
| R10 | Assembler emits zero reserved bits | All local .asm images independently reassembled, five field formats checked in `tb_instr_decoder`; [listing](evidence/walkthrough.lst) | Nonzero reserved patterns are undefined; no instruction trap. |
| R11, R19 | Hold I/O through stalls; capture read data on `rd && ready` | `tb_cpu_handshake` (four waits each direction, volatile data), T34, [delayed transfer](assets/waveforms/transfer.svg) | Fixed late sampling. External data need not be valid in WB. |
| R12 | Published hierarchy and core/top interfaces | Benches elaborate both tops by named ports. Source-derived pin lists in [atlas](modules.html) | §5.9 omits `rst_n` while R16 requires reset; RTL includes it. Starter bus had simulation-forwarding pins; current `io_bus` uses direct board outputs. Legacy harness predates this audit but is changed from the starter. Do not claim drop-in compatibility with an unseen harness. |
| R13, R22–R23 | In-order retirement, exactly one line incl. HLT; unused write fields zero | All ten fields compared on every T01–T40 retirement, not only terminal registers | Δ cycles with no retirement intentionally produce no trace record. |
| R14 | Two combinational reads; old value before write edge | `tb_register_file`: R4=14 before edge, 55 after it | No bypass. |
| R15 | Single shared combinational add/sub arithmetic expression | `alu.v`, directed, example and random ALU benches; [bins](evidence/alu-coverage.txt) | No inferred FPGA adder count claimed. |
| R17 | Branch predicate selected from ZNCV; PC loads only on taken Bcc (or JMP) | `tb_control_unit`: 8 predicates × 16 flag words; T23–T30, taken/not-taken in T36 | Local T24/T25 alone do not cover all eight. |
| R18 | ST reads address from rs1 and store byte from rd; OUT sources rd | T10–T12, T31, [ST/LD sequence](assets/waveforms/memory.svg) | Store does not write the RF. |
| R20 | No idle acknowledge on system bus; no required low gap between transfers | `tb_io_bus` idle check, request-qualified ready RTL; T34 and handshake bench | Leaf add-ons continuously advertise availability, **system** acknowledge is qualified. CPU normally spaces requests; uninterrupted arbitrary peripheral streams are not exhaustively tested. |
| R21 | Switches/buttons/LEDs, raw segment bits, digit enables, delayed echo and unmapped default | `tb_io_bus`, T31–T35, direct LED check | **Partial:** no scanned hex display; switches/buttons assumed conditioned. UART 20–22 and standard timer 30/31 not connected. `sim/peripherals.v` is a simulation model, not an instantiated peripheral. Echo busy count is deterministic and can stall other ports. |
| R24 | Module checks + ≥10,000 random ALU trials across 8 operations + report | 18 benches, including direct ROM/top/CPU and PWM duty sweep; 12,000 valid random + 200 directed vectors; [results](results.html) | Portfolio and verification report supplied; not a claim of exhaustive coverage or instructor acceptance of formatting. |
| R25 | Show corner 00,01,7F,80,FF on each ALU input | [Observed A/B bin counts](evidence/alu-coverage.txt); all positive | Marginal operand coverage is not exhaustive pair coverage. |

### How much do the forty local programs cover?

T01–08 exercise movement but T03 chains registers rather than every pair. T09–14 test RAM; T13 walks only **four** addresses (the strengthened unit bench covers 256). T15–22 cover arithmetic conventions, shifts and CMP. T23 jumps forward, T24 covers BEQ/BNE, T25 a not-taken BEQ, T26 a decrement loop, not a self-branch; T28 tests BCS, and T29 tests BMI rather than a full signed comparison using N xor V. T30 exercises 256 iterations. T31–35 include separate I/O space and **one** echo write/read in T34; T35 does not independently establish IN flag preservation. T36–38 are substantive multiply, popcount and sort programs. T39 initializes three bytes but compares only the first two; T40 writes LEDs and issues a TX-port OUT with no received byte, polling or UART stimulus. The ten-field trace does not encode an OUT side effect; check peripheral outputs as well. Independent private traces and a true scripted UART exercise remain open.

## Design decisions and limits

* Separate IMEM, DMEM and port space are **requirements**. A second wrapper, rather than modifying the ISA or baseline pin list, keeps the add-ons optional.
* Shared-adder carry-out implements no-borrow directly; using separate flags for signed/unsigned comparisons would alter the contract.
* The FSM serializes fetch and WB. Overlap/prefetch could improve throughput, but would require branch cancellation and precise retire tags; measure against the current traces first.
* Capture the acknowledged IN byte instead of requiring all devices to hold it an additional cycle. This costs eight state bits and preserves ISA timing on ready transfers.
* Independent, live low/high byte writes keep the peripheral bus simple versus double-buffering. Disable first for coherent multi-byte changes. No guarantee of glitch-free reconfiguration of pulse widths.
* A registered dead-time block can suppress a side when the requested interval is too short. It was chosen over a literal inverted low output, which cannot produce both-off windows. Non-overlap checks are digital and synchronous.
* Counting total simulation time would include reset and drain. The dedicated monitor and independent VCD re-count isolate first active FETCH through HLT retirement. [Program data](evidence/performance.json) includes the three reset edges separately.

## Delivery matrix

| Requirement | Implemented | Tested | Evidence | Missing work |
|---|---|---|---|---|
| Baseline CPU / frozen ISA | Yes | 40 local trace matches; direct core and top | [Execution](execution.html), [RTL atlas](modules.html) | Independent grader suite |
| Spec standard I/O | Partial | Implemented ports exercised to extent above | [Bus card](modules.html#io_bus) | UART RX/TX, 30/31 timer, hex scan/debounce, uniform stall model |
| PWM A/B, readback, dead-time, reset, limits, live writes | Yes | Unit, wrap, demo and CPU IN/OUT | [CPU transactions](evidence/smoke-io.tsv), [pulse counts](evidence/pwm.json), [live](assets/waveforms/live.svg) | No physical characterization |
| Dual timers, masking, W1C, source priority, polling | Yes | Unit + CPU (A polling); simultaneous flags in unit | [Priority](assets/waveforms/priority.svg), [polling](assets/waveforms/poll.svg) | No automatic IRQ/ISR; not required or claimed |
| Responsive report, diagrams, module timing, real captures | Yes | Local link/image checks, VCD re-render and GUI capture | [Report](index.html), [capture manifest](assets/waveforms/manifest.json) | Publication is a separate repository setting |
| Regression, syntax lint, measurements | Yes | 58 unique, 2 duplicate pipelines, 6 original measured runs; supplementary clock evidence | [Results](results.html), [counts](evidence/results.json) | Verilator style lint and unbounded formal analysis |
| Generic synthesis and post-synthesis verification | Yes | Four tops, zero latch cells; 40 CPU trace matches + five netlist benches | [Actual generic counts, logs and hierarchies](SYNTHESIS.md) | FPGA mapping, timing closure and physical measurement |
| Editable viva deck and notes | Yes | 28 main + 3 backup slides; notes on each slide | [PowerPoint](assets/presentation/TriSync_DSD8_Final_Viva.pptx), [speaking notes](FINAL_PRESENTATION_NOTES.md) | Team review/sign-off and video recording |
| Cross-team test | Import interface and public HAQ flags bench | Five directed + 3000 random cycles PASS; source hash verified | [Actual external result](CROSS_TEAM.md) | Partner CPU/system test and signed reciprocal review |
| Physical implementation / PCB | Proposal only | No | [Concept drawing](assets/physical.svg) | Exact board/part, pins/clock constraints, tools, build and bench capture |
| Team evidence / Gantt | Commit timeline, course milestones and separate proposal | Checked local and fork history | [Editable record](TEAM.md) | Individual sign-off, personal reflections, original dated plan |
| Demonstration video | Storyboard, narration and checklist | Sources exercised; recording absent | [Recording packet](VIDEO.md) | Record, review and publish URL |
