# TrySync engineering dashboard

Actual stack: **plain HTML/CSS/JavaScript + Python standard-library HTTP service**. No Streamlit, npm runtime or external service is required.

For browser instructions, open the [Dashboard guide](guide.html) from the running local site. The linked [15-section measured-results and FSM guide](analysis.html) provides four source-checked graphs and eight RTL-grounded control diagrams.

## Requirements and installation

Use Python **3.10+** and a current Chrome or Edge. The server and dashboard need no
pip or npm packages. Clone/download the project, open a terminal at its root and run:

```powershell
python dashboard/server.py
```

Icarus Verilog (`iverilog`, `vvp`) is required for fresh processor execution,
live regression, and PWM simulation.
GTKWave is additionally required for the waveform launch button. The runners
recognize the existing Windows distribution under `tools/iverilog/app/` or PATH.
Node **22+** is needed only for automated browser verification (native Chrome
DevTools Protocol; no Playwright installation is required).

For a server without automatic browser launch:

```powershell
python run_dashboard.py --no-browser --port 8080
```

Open the printed `http://127.0.0.1:8080/` address. The original `python run_dashboard.py` command still opens a browser; occupied default ports advance to the next available local port. `python -m dashboard.server --no-browser --port 8080` is the equivalent package entrypoint. Ctrl+C shuts the server down.

## API endpoints

| Method / path | Actual response or action |
| --- | --- |
| `GET /` | Redirect to `/dashboard/` |
| `GET /api/health` | JSON service, engine description and Git revision |
| `GET /api/live?program=<id>&pace=<fast|normal|slow>` | Server-Sent Events from a freshly compiled and executed RTL program; each run also creates a program-specific VCD and GTKWave layout |
| `GET /api/waveform?program=<id>` | Actual VCD signal transitions for the selected program, plotted in the dashboard |
| `POST /api/run_tests` | Runs `python scripts/run_all.py`; actual stdout, stderr, exit code and success flag |
| `GET /api/run_tests` | Compatibility form of the same regression endpoint |
| `POST /api/open-gtkwave` | Runs `tb_pwm_demo`, verifies VCD/layout and opens GTKWave |
| `GET /favicon.ico` | Project SVG icon |

Build endpoints return `409` while another dashboard build holds the lock.
Regression timeout returns `504`; missing GTKWave returns `503`; a failed PWM
bench returns `500` and does not launch the viewer. The loopback service's fixed
commands do not accept arbitrary paths or shell text.

## Engines and evidence

- **Live processor execution and waveforms:** choose one of the four supplied programs and press **Run selected RTL**. The server compiles `tb/dashboard_live.v` against the real RTL with Icarus, loads the selected checked-in image, streams each clock-edge sample to the browser, and records a fresh program-specific VCD. When the run halts, actual VCD transitions for the selected program are plotted directly in the dashboard; VCD and GTKWave-layout downloads are also provided. The PC/IR/FSM, register/flag state, RAM/I/O effects, LEDs and integrated PWM pins come from that RTL run, not the saved replay or JavaScript teaching model. Pause buffers incoming edges; resume catches up; step displays one buffered edge; stop cancels the local stream. Fast/normal/slow control presentation pacing, not the simulated design clock.
- **Recorded processor trace:** remains available immediately as a reproducible snapshot with next-clock, retirement, end-of-trace, and slider controls. It is explicitly identified as recorded rather than a live run. For the main CPU-to-PWM thread, use live **CPU → PWM: integrated interrupt_smoke** and inspect the PWM output readout while it runs.
- **PWM/UART/I/O:** actual GTKWave images, raw UART console, port contracts and VCD-derived measurements. No emulated wire is called a physical serial result.
- **Open the dedicated PWM waveform in GTKWave:** in the **PWM / UART / I/O** tab, click **Run PWM bench + open GTKWave**. The loopback server reruns `tb_pwm_demo` with Icarus, regenerates `sim/waves/tb_pwm_demo.vcd`, and launches the bundled GTKWave with the two-channel layout zoomed to the PWM switching window. The selected processor program’s live waveform is instead plotted in the dashboard.
- **Verification/synthesis:** actual command logs, 62 unique baseline / 40 overlapping public runs / seven generic targets / 46 fresh netlist executions; real Yosys signal-connected schematics.
- **Run local RTL regression:** executes the fixed command `python scripts/run_all.py`, returns actual stdout/stderr/exit status. A failed fetch or timeout never produces PASS. Requests are serialized so simultaneous clicks cannot corrupt shared build outputs.
- **Legacy JS teaching model:** `/web/index.html` remains available and loads its reorganized source from `dashboard/static/teaching.js`. Its simplified immediate-I/O model has no cycle-accurate UART/PWM or IO_WAIT and must not supply measured CPI. The standalone extended teaching model also remains at the root.

## Directory map

Latest peripheral captures: [desktop (1600px)](./screenshots/peripherals.png) and [mobile (390px)](./screenshots/mobile-peripherals.png).

The final browser session captures **18 PNGs**, including the overview and
[a live Icarus edge during register writeback](screenshots/live-execution-edge.png),
[the selected program’s actual VCD waveforms plotted in the dashboard](screenshots/live-waveforms.png),
[ADD at its 115 ns writeback edge](screenshots/add-writeback-datapath.png),
[full memory/I/O view](screenshots/memory-io-desktop-full.png),
[full PWM/UART/timer view](screenshots/pwm-timer-uart-desktop-full.png),
[UART/timer detail](screenshots/uart-timer-evidence.png), synthesis, the full
15-section evidence guide and full-page 390-pixel mobile views. Every file has URL, observed state and SHA-256 in
[manifest.json](screenshots/manifest.json). Full-page browser images may exclude
the desktop scrollbar; viewport width and client width are recorded separately.

| Path | Role |
| --- | --- |
| `server.py`, `__init__.py` | Loopback HTTP service and importable package |
| `index.html`, `analysis.html`, `static/app.js`, `static/dashboard.css` | Live execution/recorded replay UI and measured-results/FSM guide |
| `../tb/dashboard_live.v`, `../scripts/run_live_dashboard.py` | Per-edge real RTL instrumentation and bounded live-run command |
| `static/teaching.js` | Existing legacy teaching implementation, reorganized from web/app.js |
| `assets/replay.json`, `build_data.py` | Fresh edge-ledger data and reproducible generator |
| `screenshots/` | Genuine browser captures, URL/state/source-hash manifest |
| `tests/` | HTTP startup/routing/concurrency and browser interaction checks |

`web/app.js` and root `run_dashboard.py` are compatibility forwarders. Repository-relative source and documentation links resolve from the dashboard service. Open the dashboard through HTTP; direct file loading cannot fetch the replay JSON or run the local GTKWave launch endpoint. The launcher is restricted to the repository's fixed PWM testbench/VCD/layout; it does not accept paths or commands from the browser.

## Regeneration

```powershell
python scripts/build_final_evidence.py --waves
python -m dashboard.build_data
python scripts/build_visual_evidence.py
python scripts/build_visual_evidence.py --check
python -m unittest discover -s dashboard/tests -v
node dashboard/tests/browser.mjs "C:\Program Files\Google\Chrome\Application\chrome.exe"
python scripts/verify_visual_evidence.py
```

Browser capture starts its own loopback server, verifies actual controls and recorded end states, captures screenshots and shuts down its server/browser in a finally block. See `screenshots/manifest.json` for the real URL, viewport, revision plus dirty-source hashes, and observed values. No screenshot substitutes for automatic hardware checks.

To test a server already running at a printed URL, append that URL:

```powershell
node dashboard/tests/browser.mjs "C:\Program Files\Google\Chrome\Application\chrome.exe" "http://127.0.0.1:8080/"
```

The test checks console/runtime errors and failed network requests, decodes all
images, exercises clock/retirement/reset/slider/program and fresh RTL controls, checks ADD
operands and flags, the CMP branch result, RAM/LED/PWM readback, a full new
Icarus edge stream against its recorded ledger, the actual live regression and
GTKWave buttons, 15 evidence-guide sections, four charts, eight
diagrams, navigation and mobile controls. It opens a real
GTKWave window; close that viewer after review if desired. Keep interactive
desktop capture separate from other desktop activity.

## Troubleshooting

- **Blank/unavailable evidence:** use the HTTP URL rather than opening
  `index.html` directly. Inspect `/api/health` and browser console; rebuild the
  replay with `python -m dashboard.build_data` after generating its input files.
- **Port occupied:** use the URL actually printed, or specify `--port 0` for an
  automatically assigned port. Restart the server after editing Python code.
- **Live build fails:** inspect the returned actual stderr; install Icarus or
  use the supported bundled tool directory. A missing tool is not a PASS.
- **GTKWave fails:** check that the application is on PATH/bundled and Windows
  has an interactive desktop. The waveform can still be generated with
  `python scripts/run_wave.py tb_pwm_demo --no-view`.
- **Browser test cannot launch:** pass the full Chrome/Edge executable path and
  use Node 22+. Test screenshots require a real browser; none is synthesized.
- **Outdated screenshot hashes:** regenerate browser captures after changing
  any hashed dashboard source or displayed waveform image.
