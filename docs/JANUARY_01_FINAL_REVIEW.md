# January 1, 2027 DSD-8 review

**Review preparation date:** 25 December 2026
**Project:** TriSync DSD-8 Microprocessor with Programmable Dual-Channel PWM and Timer/Event Controller
**Team:** Abdul Wasia, Farooq Ahmed, Muhammad Zuhaib
**Target review:** 1 January 2027

This is an evidence-based preparation record, not an instructor grade or a claim that the human review has occurred. It distinguishes the instructor-provided DSD-8 baseline from the repository's project extensions. The baseline ISA, processor contract, and reference traces remain intact; optional PWM, timer/event, serial/I/O wrappers, tests, evidence, dashboard, and documentation are extensions. No individual ownership is inferred from repository-wide changes.

## Closure matrix

| Area | Implementation and evidence | Actual result | Status / remaining action |
| --- | --- | --- | --- |
| Baseline processor | Original ISA/core contract; [README architecture and ISA](../README.md), [source modules](../rtl/) | 8-bit datapath, 16-bit instructions, 9-bit PC, 512×16 ROM, 256×8 RAM, eight registers; CPU and golden-trace source paths unchanged | **PASS** for the public contract. RAM reset-port and serial-pin specification ambiguities remain documented. |
| Project extensions | [PWM RTL](../rtl/pwm_controller.v), [timer/event RTL](../rtl/interrupt_controller.v), [port map](../doc/interrupt_addon.md) | Two independent complementary channels; polling event/timer controller; no new opcodes or automatic CPU interrupt entry | **PASS** for the documented digital RTL scope. |
| Full local regression | `python scripts/run_all.py` | 22 self-checking benches + 40 baseline cases = **62 PASS, 0 FAIL, 0 BLOCKED**; two sample programs overlap T36/T37 and are not double-counted | **PASS**. |
| RTL lint | `python scripts/run_all.py --lint-only` | Icarus Verilog syntax/elaboration check **PASS** | **PASS**; this is not a separate Verilator lint campaign. |
| Public conformance | `python scripts/run_spec_contracts.py --ci`; `python scripts/run_conformance.py` | **40/40** public bounded contracts and **40/40** local baseline traces pass. Private instructor tests were not available or claimed. | **PASS** for public tests; private grading remains instructor-controlled. |
| ALU coverage | `tb/tb_alu_random.v`, [coverage evidence](evidence/alu-coverage.txt) | **200 directed + 12,000 random vectors**; operation/operand-bin accounting is retained | **PASS** for the documented simulation coverage, not a formal proof. |
| PWM behavior | [PWM benches](../tb/), [measured VCD data](evidence/final-session/measurements.json), [waveform sources](evidence/final-session/waves/) | Period-255 duty highs **0, 64, 128, 191, 255**; integrated A P16/D6/T1: 5 high/9 low/2 both-off clocks; B P24/D9/T2: 7/13/4. Complementary pins are checked for overlap. | **PASS** for the measured synchronous RTL cases; no analog/gate-driver safety or physical frequency is claimed. |
| Timer/event behavior | [Clock-level ledger](evidence/final-session/clock-level.json), [event-controller schematic](assets/schematics/interrupt_controller.svg), [report](engineering.html) | Counter, threshold/reload, sticky status, mask, priority, W1C, and CPU polling documented and tested; standard byte timer remains distinct at ports 30–31. | **PASS** for tested digital behavior; it is polling, not automatic CPU IRQ entry. |
| Fresh generic synthesis | `python scripts/run_synthesis.py --yosys yowasp-yosys`; `python scripts/run_synthesis.py --check`; [logs and netlists](evidence/synthesis/) | Yosys 0.71; all seven targets below pass structural checks; **zero inferred latches** | **PASS** for generic `synth -noabc` and validated mapped-netlist behavior. Not FPGA mapping, placement, timing closure, ASIC area, or power. |
| Yosys results | [Synthesis summary](evidence/synthesis/summary.json) | `dsd8_cpu` 5713 cells / 2169 FF bits; `pwm_controller` 1426 / 140; `interrupt_controller` 980 / 80; `dsd8_interrupt_top` 9101 / 2499; `io_bus` 687 / 110; `uart` 266 / 45; `dsd8_uart_top` 6493 / 2279 | **PASS**, fresh run and source/count checks completed. |
| Post-synthesis checks | [Gate trace archive](evidence/synthesis/gate-traces.zip), [system VCD](evidence/synthesis/system-gate.vcd.gz) | **40** netlist trace comparisons + **6** netlist benches = **46 PASS**, including serial `Hi!` | **PASS**; zero-delay functional evidence only. |
| Report and figures | [Editable report](../doc/ENGINEERING_REPORT.md), [PDF](reports/TrySync_Engineering_Report.pdf), [validation record](reports/engineering-validation.json) | Comprehensive report **40 pages**, **20 chapters**, **37 figures**, **23 captioned tables**; every page rendered and bounds checked. Separate Design Report **8 pages** and Verification Report **5 pages**. | **PASS**. |
| Documentation and provenance | `python scripts/validate_documentation.py`; `python scripts/validate_report.py` | **1845** local documentation links/anchors, 37 report figures, 23 tables, eight real VCD sources, graph/FSM provenance, PDF page references and text bounds validated | **PASS**. |
| Browser and dashboard | `node scripts/check_documentation_browser.mjs`; `node dashboard/tests/browser.mjs`; `python -m unittest discover -s dashboard/tests -v` | Engineering/review pages checked at 390/1440 px. Dashboard browser test includes real Icarus streaming, VCD plots/downloads, video link/status, mobile layout, and its 62-case regression action. Dashboard API suite **10/10 PASS**. | **PASS** locally. The dashboard is a local app, not a published hosted service. |
| GTKWave / FSM / charts | [Visual audit](evidence/final-session/visual-audit.json), [visual evidence manifest](evidence/visual-evidence.json) | **26** genuine GTKWave views / **52** PNGs, **18** browser captures, **5** schematic crops; four measured charts and eight source-derived FSM/sequential-control diagrams | **PASS**; explanatory diagrams are distinct from measured waveforms. |
| Presentation | [31-slide viva deck](assets/presentation/TriSync_DSD8_Final_Viva.pptx), [speaker notes](FINAL_PRESENTATION_NOTES.md) | Existing deck/notes retained; its cover now has a clickable team-video URL and pending-review status. The separate matching 34-slide deck referenced in prior records was not found. | **PARTIAL**; team should reconcile slide/script parity and confirm speaking roles. |
| Team evidence | [Team record](TEAM.md), individual viva packets | Team names are recorded; personal contribution confirmations, learning reflections, dates, and signatures remain pending. | **BLOCKED** on genuine member input. |
| Video | [Official team-provided video](https://youtu.be/VkzEDX9iVrg), [storyboard and checklist](VIDEO.md) | URL supplied; thumbnail endpoint returned HTTP 200. Signed-out playback and technical-content review were not performed. | **BLOCKED** pending playback/access and claim review. No duration, content, or personal contribution is asserted. |
| Engineering website | [Engineering site source](engineering.html), [publication status](PUBLICATION.md) | GitHub Pages is not configured for the instructor repository; repository homepage is blank and `https://iraslav.github.io/dsd8-TriSync-DSD/docs/engineering.html` returned HTTP 404. | **BLOCKED** on repository administrator enabling Pages: Settings → Pages → Build and deployment → Deploy from a branch → `main` / `/(root)` → Save. |
| FPGA / physical hardware | Tool discovery and hardware evidence | Vivado was not found; no Artix-7 board, part, clock, or constraints were evidenced in this checkout. | **NOT PERFORMED**. No physical utilization, timing, programming, waveform, or measurement claim. |
| Instructor feedback provenance | [Feedback compliance matrix](PROFESSOR_FEEDBACK_COMPLIANCE.md) and this task's supplied requirements | The requested report, evidence, baseline/extension, video, website, and limitation items were checked against repository artifacts. Original authenticated messages dated 18/24 December were not present in the repository for independent provenance verification. | **PARTIAL**; retain the originals or a permitted authenticated record for a direct date-by-date audit. |
| Original-spec ambiguities / private assessment | [Original specification matrix](FINAL_SPEC_COMPLIANCE_MATRIX.md) | RAM reset interface, frozen serial pins, C26 taken-self-loop stimulus, and instructor-only test/grade remain explicitly qualified | **BLOCKED** on instructor clarification or private assessment; no completion or grade is fabricated. |
| Clean checkout and publication | This record; [PR #5](https://github.com/iraslav/dsd8-TriSync-DSD/pull/5) and its [Checks tab](https://github.com/iraslav/dsd8-TriSync-DSD/pull/5/checks) | Independent temporary clone began with no `build/` or ignored Icarus/GTKWave bundle; full 62-case regression, 40 public contracts, 40 baseline traces, synthesis check, final-review audit, and live-dashboard browser test passed using external tools. PR #5 is published, open and unmerged; CI has passed. | **PASS**; human review/merge remains pending and unauthorized here. |

## Reproduction commands

Run from the repository root with Python 3.10+, Node.js 22+, Chrome/Edge for browser checks, and Icarus Verilog available either on `PATH` or in the documented local tool directory:

```powershell
python scripts/run_all.py
python scripts/run_all.py --lint-only
python scripts/run_conformance.py
python scripts/run_spec_contracts.py --ci
python scripts/run_partner.py tests/partner/haq_flags.v --top tb_flags_reg
python scripts/build_clock_evidence.py --check
python scripts/validate_report.py
python scripts/validate_documentation.py
python scripts/validate_final_review.py --browser "C:\Program Files\Google\Chrome\Application\chrome.exe"
python scripts/run_synthesis.py --yosys yowasp-yosys
python scripts/run_synthesis.py --check
python -m unittest discover -s dashboard/tests -v
node dashboard/tests/browser.mjs "C:\Program Files\Google\Chrome\Application\chrome.exe"
git diff --check
```

## Publication record

- Student account: `Abdul-Wasia`; instructor repository: `iraslav/dsd8-TriSync-DSD`.
- Review branch: `submission/january-01-final-review`; initial commit: `077e8abe7a168f780a3ba7aaa450cdbb1d5093d1`. Independent clean-clone checks passed before publication.
- [PR #5](https://github.com/iraslav/dsd8-TriSync-DSD/pull/5) is open against `main` and is not merged. The branch-push and PR Actions runs passed for the reviewed implementation; the live [Checks tab](https://github.com/iraslav/dsd8-TriSync-DSD/pull/5/checks) is authoritative for the latest documentation-only follow-up commit.
- No direct update to instructor `main` and no merge is authorized by this record.

## Human-dependent work still required

1. Each member confirms their own work, review, AI assistance, and first-person learning reflection.
2. Team verifies signed-out video playback and reviews actual technical content against cited evidence.
3. Complete reciprocal peer review and individual oral defence; await private instructor grading.
4. Ask the instructor to resolve the documented interface/contract ambiguities and, if desired, assess the private suite.
5. Repository administrator enables GitHub Pages. A physical FPGA campaign remains optional and unperformed.
