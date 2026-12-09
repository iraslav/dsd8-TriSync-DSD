# Final local engineering-documentation audit

Audit edition: 9 December 2026. Authoritative checkout: branch `main`, HEAD `e8270c1`, origin `https://github.com/iraslav/dsd8-TriSync-DSD.git`. The working tree already contains the previous documentation expansion and modified specification evidence. No commit, branch switch, remote edit or publication is authorized in this session.

## What already exists

- Fixed 16-opcode CPU, standard I/O/UART and optional events/PWM; no CPU/ISA change is needed for this documentation work.
- Current retained baseline: 22 benches + 40 traces = 62 unique cases, two duplicate sample pipelines. Public bounded campaign and generic netlist campaign are separately reported.
- Original 8-page design / 5-page verification PDFs and editable sources; comprehensive report already renders to 39 pages, but its 32-chapter order differs from the new 20-chapter teaching sequence.
- Eight authentic GTKWave screenshots from retained VCDs. These are genuine but were not fresh simulation executions in the preceding documentation pass.
- Seven real synthesized hierarchy diagrams. They show containment and counts, not actual signal-connected Yosys schematics.
- `web/` contains an interactive JavaScript teaching model, HTML/CSS and a Python HTTP launch script. The model has simplified I/O and four states, unlike the five-state RTL; it must not be presented as cycle-accurate live RTL.
- A second standalone browser model includes extended peripherals. Neither browser model is evidence of physical FPGA execution.
- CI runs Icarus regression, public bounded contracts, external flags bench and offline evidence validation. Its syntax check is Icarus elaboration, not a claim of Verilator style lint.

## Gaps driving implementation

| Gap | Required local action |
| --- | --- |
| Exact teaching sequence | Reorder the final report into 20 chapters and README into 20 sections; put ISA/encoding before timing/PWM |
| Detailed clock-level teaching | Derive per-edge tables from fresh VCDs; explain input acceptance separately from writeback |
| Per-module hardware explanation | Add actual interface/reset/code-line references, bench and waveform for each block |
| Tool comparison | Distinguish tools used from ModelSim/Questa, Verilator and EDA Playground alternatives |
| Fresh simulation evidence | Rerun supported commands and capture ALU, primitive modules, duty sweep, CPU→PWM and complete system |
| Signal-connected synthesis figures | Run real Yosys process/optimization and preserve DOT/JSON/logs; render exact graphs with Graphviz |
| Dedicated dashboard | Organize the existing plain-JS/Python stack under dashboard/; preserve old entrypoints; show actual recorded RTL replay beside clearly labeled teaching-model controls |
| Real dashboard screenshots | Start the local server and capture actual browser views with URL/source hashes and observed state |
| Presentation consistency | Add a current evidence addendum to the real deck and identify older dated numbers as history |
| Reproduction and final review | Run all requested supported validators, inspect PDF page renders and record exact local Git status |

## Human / technical qualifications retained

Member ownership, IDs and reflections require confirmation. Private grading, video, individual defence and reciprocal sign-off remain human deliverables. RAM reset interface, original top's missing serial pins and the taken-self-loop wording remain instructor interpretations. No FPGA board, vendor timing, physical PWM, PCB or professor approval is inferred.

## Execution record

Fresh commands, logs, RTL/source hashes, waveforms and schematic provenance are recorded separately under `evidence/final-session/`. Earlier source-hashed snapshots remain dated reference evidence rather than being silently relabeled as fresh tests.
