# Final live dashboard, screenshot and report verification

Local review: **9 December 2026**, repository revision `405a50d` plus working-tree changes. Dated results below describe their original runs.

**Current edition:** The engineering report has **41 A4 pages**, **20 chapters**, **37 figures** and **23 captioned tables**. The README has **18 numbered figure captions**. The [team's public site](https://abdul-wasia.github.io/dsd8-TriSync-DSD/) is built with `scripts/build_public_site.py`. The dashboard has **18 retained browser PNGs**; the earlier 14-PNG figure describes the 9 December snapshot. [Capture-time dashboard sources](evidence/dashboard-2026-12-25-sources.zip) preserve the exact source hashes for the changed pages and browser test.

**10-Dec technical-closure addendum:** Windows Yosys 0.71 synthesis passed for seven targets with zero inferred latches; 40 netlist trace comparisons and six netlist benches passed. The report added an explicit course-baseline/project-extension boundary; the separate Design and Verification PDFs remain 8 and 5 pages.

**Demonstration update:** the group leader confirmed signed-out playback of [the YouTube demonstration](https://youtu.be/VkzEDX9iVrg). Independent technical-content review remains pending.

## Dashboard and browser

**Working: YES.** The requested `python dashboard/server.py` launcher was started;
startup printed `http://127.0.0.1:8080/`. Automated Chrome additionally started
fresh instances on OS-assigned loopback ports. The exact final tested URL,
viewport, source hashes, observed states and all responses are retained in
[the browser manifest](../dashboard/screenshots/manifest.json).

**9-December tested server (historical snapshot):** **http://127.0.0.1:8765/dashboard/**
(port **8765**). That review used a fresh server started directly from `dashboard/server.py`
by the browser harness with `--port 8765 --no-browser`. The server is not retained
or required for the static public site; start a fresh server and use the URL it prints.

Actual Chrome DevTools Protocol automation (Node 24, real installed Chrome)
checks application behavior rather than treating HTTP 200 as sufficient:

- Homepage readiness and applied CSS; all displayed images decode.
- Next-clock, slider, reset, next-retirement, program and recorded-end controls.
- ADD at edge 9 / 115 ns: IR `4650`, A=`05`, B=`03`, result/R3=`08`, ZNCV=`0000`.
- Branch loop: R1=`00`, R2=`03`, 16 retired, ZNCV=`1010`.
- Walkthrough: RAM[2A]=`05`, LEDs=`05`, 14 retired.
- PWM smoke: 75 retired, LEDs=`A5`, F0–FA readbacks match all eleven bytes.
- Real GTKWave button reruns PWM simulation and opens the real viewer.
- Real regression button returns `SUMMARY: PASS=62 FAIL=0 BLOCKED=0 TOTAL=62`.
- Desktop/mobile guide navigation, all three dashboard tabs, legacy multiply
  result R3=LED=`5B` / 51 retirements and functional 390-pixel mobile controls.
- **Zero browser console/runtime errors and zero failed network requests** in
  the final successful capture session. The initial run found a favicon 404;
  the project icon route now resolves and the fresh-server rerun passed.

## Screenshot and waveform audit

| Set | Verified files | Actual origin |
| --- | ---: | --- |
| `docs/assets/screenshots/` | **52 PNGs** | 26 GTKWave windows and their documented crops |
| `dashboard/screenshots/` | **18 PNGs** | Current real HTTP Chrome manifest; 9-Dec snapshot had 14 |
| Printable synthesis details | **5 PNGs** | Exact crops of retained Yosys SVG geometry |

The claim of approximately 42 RTL screenshots was inaccurate: this gallery has
52 PNGs representing 26 distinct views. Full/crop pairs are not independent
experiments. All 26 GUI views were freshly opened/captured from rerun Icarus
VCDs and visually inspected in contact sheets. Coverage includes ALU, LDI/ADD,
branch, RF/flags/control/PC/ROM, RAM, volatile read acceptance, I/O stalls, UART,
PWM duty/blanking, standard/event timers, programming and full-system completion.

[Machine-readable audit](evidence/final-session/visual-audit.json) checks image
decode/dimensions/contrast, every filename, every manifest hash, current RTL
hashes, VCD archive/raw hashes, exact SVG re-render, signal names/time windows
and exact crop pixels. PWM widths/sweep counts are independently recounted.
Zero/full duty are correctly constant-output boundary measurements; intermediate
duty windows show transitions. Sources and commands are in the
[GTKWave manifest](assets/screenshots/manifest.json).

## README and final report

README follows the requested **16-section order** and contains **18 numbered,
titled, explained and sourced figures**, using repository-relative GitHub paths.
ISA precedes HEX/clock-level waveforms. Dashboard replay, software teaching,
generic synthesis and actual RTL measurement are explicitly distinguished.

The previous 39-page PDF existed, but its declared editable source was missing.
The expanded final report is now restored as:

- [Editable 20-chapter source](../doc/ENGINEERING_REPORT.md).
- [Final engineering PDF](reports/TrySync_Engineering_Report.pdf): **41 actual A4 pages in the current edition**.
- [Browser edition](engineering.html), with **37 sourced figures**.
- [Figure inventory](FINAL_FIGURE_INVENTORY.md).
- [Page/source/PDF hash and bookmark record](reports/engineering-validation.json).

All PDF pages are rendered under `build/engineering-preview/`; the three contact
sheets cover every page. The renderer fixes table-of-contents page references
from actual bookmarks, wraps long Verilog excerpts and keeps figures with
captions. Five exact enlarged synthesis crops replace unreadable full-graph
thumbnails; the complete SVG/DOT/JSON/logs remain linked. Title/team, ISA order,
cycle tables, PWM/UART/timer explanations, synthesis procedure, bugs, sources
and limitations are included without invented measurements or ownership.

## Executed verification

| Command / check | Actual result |
| --- | --- |
| `python scripts/run_all.py` | **PASS: 62 unique cases**, duplicate sample pipelines identified |
| `python scripts/run_all.py --lint-only` | **PASS**, Icarus syntax/elaboration |
| `python scripts/run_conformance.py` | **PASS**, both public sample pipelines |
| `python scripts/run_spec_contracts.py --ci` | **PASS: C01–C40 executions**, C26 qualification retained |
| `python scripts/run_synthesis.py --check` | **PASS**, generated netlists, source hashes, counts and traces revalidated |
| `python scripts/run_synthesis.py --yosys build\yosys-venv\Scripts\yowasp-yosys.exe` | **PASS: Yosys 0.71**, seven tops, zero latches, 40 trace matches + six netlist benches |
| `python scripts/build_spec_evidence.py --check` | **PASS**, retained current evidence validation |
| `python scripts/run_partner.py tests/partner/haq_flags.v --top tb_flags_reg` | **PASS**, five directed + 3,000 random cycles |
| `python scripts/build_final_evidence.py --gate` | **PASS: 46 fresh mapped-netlist executions** |
| `python scripts/build_final_evidence.py --waves` | **PASS: fresh simulations and 26 actual GTKWave view captures** |
| `python -m unittest discover -s dashboard/tests -v` | **PASS: ten dashboard unit/failure/concurrency/launch checks** |
| `node dashboard/tests/browser.mjs <Chrome path>` | **PASS**, real interactions/API/mobile/network/console checks, 18 PNGs |
| `python scripts/verify_visual_evidence.py` | **PASS**, 52 waveform + 18 browser PNGs |
| `python scripts/build_public_site.py` | **PASS**, 531 allowlisted files, 481 local links validated |
| `node scripts/check_public_site.mjs <Chrome path>` | **PASS**, both base paths at 390/1440 px, 58 images, interactions and network/console checks |
| PDF build/render | **PASS** on the historical edition; see the [render manifest](reports/engineering-validation.json) for the current page count and bounds |
| `build/doc-venv/Scripts/python scripts/validate_documentation.py` | **PASS** on the historical edition; checked documentation links, source and waveform provenance, PDF references, captions and text bounds |
| `python scripts/validate_report.py` | **PASS after canonical evidence refresh**, historical and current evidence/site/Markdown checks |
| `node scripts/check_documentation_browser.mjs <Chrome path>` | **PASS**, engineering/review at 390/1440 px, all images/anchors and no page overflow |

Raw regression records: [verification.json](evidence/final-session/verification.json),
[gate-rerun.json](evidence/final-session/gate-rerun.json),
[actual browser-triggered output](evidence/final-session/dashboard-live-regression.log).
Final check exit codes/logs, source/session hashes and the complete modified-file
list are in [final-review.json](evidence/final-session/final-review.json).

## Reproduction

From the repository root:

```powershell
python dashboard/server.py
```

Use the URL actually printed. Compatibility launchers are `python run_dashboard.py`
and `python -m dashboard.server`. Restart after Python server edits.

```powershell
python scripts/build_final_evidence.py --verify --gate
python scripts/build_final_evidence.py --waves
python -m dashboard.build_data
python -m unittest discover -s dashboard/tests -v
node dashboard/tests/browser.mjs "C:\Program Files\Google\Chrome\Application\chrome.exe"
python scripts/verify_visual_evidence.py
python scripts/build_public_site.py
node scripts/check_public_site.mjs "C:\Program Files\Google\Chrome\Application\chrome.exe"
```

Document tools use an isolated optional environment:

```powershell
python -m venv build/doc-venv
build/doc-venv/Scripts/python -m pip install --index-url https://pypi.org/simple reportlab==4.4.9 pymupdf==1.26.7 markdown==3.10.2 "Pillow>=11.2.1,<13"
build/doc-venv/Scripts/python scripts/build_schematic_details.py
python scripts/compose_final_report.py
build/doc-venv/Scripts/python scripts/build_engineering_report.py
build/doc-venv/Scripts/python scripts/validate_documentation.py
python scripts/validate_report.py
node scripts/check_documentation_browser.mjs "C:\Program Files\Google\Chrome\Application\chrome.exe"
build/doc-venv/Scripts/python scripts/validate_final_review.py
```

GTKWave capture needs an interactive Windows desktop; browser tests need Node
22+ and Chrome/Edge. The core regression/server require no pip packages.

## Fresh synthesis update — 10 December 2026

After the 9-December review above, Yosys 0.71 was installed in the ignored
`build/yosys-venv` and a fresh generic synthesis run regenerated all seven
configured tops. All passed structural checks with zero inferred latches; 40
CPU trace comparisons and six post-synthesis benches passed. The generated
artifacts were then independently rechecked with `--check`. The earlier note
that no new campaign had run described the 9-December review only.

## Scope and remaining human items

No board timing/physical test, private grade, verified video content, signed team
contributions or completed oral defence is inferred. C26 and interface wording
qualifications remain in the compliance record. The 9–10 December notes above
are historical; the 27 December report, static-site, video-metadata and
documentation changes remain local and uncommitted. No push, merge, Pages
deployment or workflow run is claimed.

Existing local guide/layout edits were preserved and extended. CPU RTL,
instructor remote history and golden traces were not changed by this synthesis
or publication preparation. No physical FPGA implementation or measurement is implied.
