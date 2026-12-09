# TrySync engineering dashboard

Actual stack: **plain HTML/CSS/JavaScript + Python standard-library HTTP service**. No Streamlit, npm runtime or external service is required.

```powershell
python run_dashboard.py --no-browser --port 8080
```

Open the printed `http://127.0.0.1:8080/` address. The original `python run_dashboard.py` command still opens a browser; occupied default ports advance to the next available local port. `python -m dashboard.server --no-browser --port 8080` is the equivalent package entrypoint. Ctrl+C shuts the server down.

## Engines and evidence

- **Processor execution:** exact replay of fresh Icarus VCD clock edges, not JavaScript execution masquerading as RTL. Select program, next clock/retirement, final edge or slider. PC/IR, fields, operands, register/flag changes, RAM writes, accepted I/O and LED state come from the recorded edge ledger.
- **PWM/UART/I/O:** actual GTKWave images, raw UART console, port contracts and VCD-derived measurements. No emulated wire is called a physical serial result.
- **Open the real PWM waveform:** in the **PWM / UART / I/O** tab, click **Run PWM bench + open GTKWave**. The loopback server reruns `tb_pwm_demo` with Icarus, regenerates `sim/waves/tb_pwm_demo.vcd`, and launches the bundled GTKWave with the two-channel layout zoomed to the PWM switching window. The adjacent PNG is a genuine GTKWave capture from an RTL simulation; it is a preview, not a live browser-rendered trace.
- **Verification/synthesis:** actual command logs, 62 unique baseline / 40 overlapping public runs / seven generic targets / 46 fresh netlist executions; real Yosys signal-connected schematics.
- **Run local RTL regression:** executes the fixed command `python scripts/run_all.py`, returns actual stdout/stderr/exit status. A failed fetch or timeout never produces PASS. Requests are serialized so simultaneous clicks cannot corrupt shared build outputs.
- **Legacy JS teaching model:** `/web/index.html` remains available and loads its reorganized source from `dashboard/static/teaching.js`. Its simplified immediate-I/O model has no cycle-accurate UART/PWM or IO_WAIT and must not supply measured CPI. The standalone extended teaching model also remains at the root.

## Directory map

Latest peripheral captures: [desktop (1600px)](./screenshots/peripherals.png) and [mobile (390px)](./screenshots/mobile-peripherals.png).

| Path | Role |
| --- | --- |
| `server.py`, `__init__.py` | Loopback HTTP service and importable package |
| `index.html`, `static/app.js`, `static/dashboard.css` | Primary evidence replay UI |
| `static/teaching.js` | Existing legacy teaching implementation, reorganized from web/app.js |
| `assets/replay.json`, `build_data.py` | Fresh edge-ledger data and reproducible generator |
| `screenshots/` | Genuine browser captures, URL/state/source-hash manifest |
| `tests/` | HTTP startup/routing/concurrency and browser interaction checks |

`web/app.js` and root `run_dashboard.py` are compatibility forwarders. Repository-relative source and documentation links resolve from the dashboard service. Open the dashboard through HTTP; direct file loading cannot fetch the replay JSON or run the local GTKWave launch endpoint. The launcher is restricted to the repository's fixed PWM testbench/VCD/layout; it does not accept paths or commands from the browser.

## Regeneration

```powershell
python scripts/build_final_evidence.py --waves
python -m dashboard.build_data
python -m unittest discover -s dashboard/tests -v
node dashboard/tests/browser.mjs "C:\Program Files\Google\Chrome\Application\chrome.exe"
```

Browser capture starts its own loopback server, verifies actual controls and recorded end states, captures screenshots and shuts down its server/browser in a finally block. See `screenshots/manifest.json` for the real URL, viewport, revision plus dirty-source hashes, and observed values. No screenshot substitutes for automatic hardware checks.
