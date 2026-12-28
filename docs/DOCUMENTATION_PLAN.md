# Documentation evidence and figure plan

Documentation review: 9 December 2026. Engineering measurements retain their original capture provenance; this date does not imply a new RTL campaign.

## Evidence authority

1. Original course specification and kickoff PDFs establish requirements.
2. `rtl/`, `tb/`, assembly sources and archived expected/actual traces establish implementation and checks.
3. `evidence/spec/current.json`, individual logs and compressed VCDs establish current recorded measurements.
4. `evidence/synthesis/summary.json`, netlists and logs establish generic synthesis results.
5. Earlier `assets/waveforms/` captures remain dated evidence. In particular, their old echo latency must not be quoted as current.

The initial working tree already contained changes to `CONFORMANCE_REPORT.md` and multiple specification evidence archives/manifests. These are retained. No personal contribution, private grade, oral-defence attendance, video review or physical FPGA result is inferred from an artifact's existence; the team-provided video URL still needs access and content review.

## Figure gap assessment before generation

| Required topic | Existing usable evidence | Additional documentation asset needed |
| --- | --- | --- |
| System architecture | datapath.svg, peripherals.svg, real RTL wrappers | One complete source-derived system figure identifying wrapper boundaries |
| CPU datapath and execution flow | datapath.svg, fsm.svg | Numbered captions and chapter cross-references |
| Standard I/O, PWM and UART maps | STANDARD_IO.md, interrupt_addon.md, RTL | Readable source-derived register-map figure plus full tables |
| LDI and ADD | exact program VCD, viva-add.svg, clock ledger | Dedicated current-VCD GTKWave captures |
| CMP/branch | current compare-loop VCD and older branch_loop.svg | Current-VCD GTKWave capture |
| RAM store/load | current walkthrough VCD | Dedicated current-VCD GTKWave capture |
| SLOW_ECHO accepting edge | current-transfer.svg and VCD; old transfer PNG | Current-VCD GTKWave capture (old PNG is historical) |
| UART RX valid/read-clear/TX busy | uart-echo.svg, UART logs and VCDs | Current-VCD GTKWave capture |
| Standard timer count/clear | standard-I/O VCD and self-checking bench | Focused count/clear view and GTKWave capture |
| PWM duty/dead-time | pwm.svg and pwm-gtkw.png; current PWM VCD | Current-VCD GTKWave capture alongside original |
| Generic synthesis | seven real hierarchy SVGs and netlists | Caption explaining containment, not routing |
| Integration demonstration | actual serial echo and smoke logs | Verbatim log figure with source hash; not a terminal screenshot |
| Timeline | dated commits in TEAM.md and Git history | Actual milestone timeline, explicitly not reconstructed work durations |

## Planned deliverables

- `ASSET_INVENTORY.md` and machine-readable `evidence/documentation/asset-inventory.json`: complete usable artifact listing, including local/generated status.
- `assets/engineering/`: source-derived explanatory diagrams, authentic VCD-derived SVG views and real GTKWave window captures with provenance manifest.
- Root README: reviewer-oriented summary with fourteen required sections and numbered figures.
- `../doc/ENGINEERING_REPORT.md`: current 20-chapter editable report, rendered as a 41-page PDF. The 32-chapter draft is historical.
- `engineering.html`: offline browser edition of the complete report, navigable chapters, screenshots, reports and honest video status.
- `TESTBENCH_STRATEGY.md`: test layers, oracles, scope, results and gaps.

Human confirmation remains necessary for student IDs, instructor/section details, signed delegation/reflections, reciprocal review, independent technical-content review of the demonstration and actual oral-defence completion. The group leader confirmed signed-out YouTube playback. Physical results require actual board evidence.
