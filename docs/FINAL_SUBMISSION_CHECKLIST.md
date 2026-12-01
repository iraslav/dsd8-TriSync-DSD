# Final submission checklist · 2026-12-01

## Prepared and locally verified

- [x] Editable 16:9 viva deck with 28 main slides, 3 backup slides and notes on every slide.
- [x] Plain-English slide-by-slide notes and source references.
- [x] LDI, ADD and CMP/BNE loop examples include actual HEX and VCD-derived timing views.
- [x] The supplementary CMP/BNE loop retires 16 instructions; its RTL trace matches the course reference trace and finishes with R1=00, R2=03.
- [x] PWM duty sweep at period 255 and dead-time 0 measures the output pins for duties 0, 64, 128, 191 and 255.
- [x] Regression: 18 self-checking benches + 40 repository traces = 58 unique PASS; 2 duplicate sample pipelines are reported separately.
- [x] Report validator checks retained VCD hashes, 29 waveform views, 5 GTKWave screenshots, 6 performance profiles and local HTML targets.
- [x] External links cited by the report returned HTTP 200 in the link check.
- [x] Video narration and recording checklist are prepared.

## Must be completed or confirmed by the team

- [ ] Each student confirms their own responsibilities and signs a first-person contribution/reflection statement. Git history does not prove complete individual ownership.
- [ ] Record and review the 5–10-minute demonstration video; add a real, tested viewing URL only after publication.
- [ ] Obtain and review another group's testbench. None was supplied during this audit.
- [ ] Confirm the instructor's private grading suite independently; the 40 local programs are not that suite.
- [ ] Select a specific FPGA board/part, add pin and clock constraints, synthesize, check timing/resources and capture real board outputs if hardware validation is required.
- [ ] Do not claim automatic CPU interrupt entry, UART support, the standard 0x30–0x31 timer, scanned display, PCB implementation or analog PWM voltage.
- [ ] Publish the report through GitHub Pages and confirm the URL. The tested URL `https://abdul-wasia.github.io/dsd8-TriSync-DSD/` returned HTTP 404 on 2026-12-01; public hosting is not confirmed.

## Reproduce the local checks

```powershell
python scripts/run_all.py
python scripts/run_all.py --lint-only
python scripts/validate_report.py
```

The deck is at [TriSync_DSD8_Final_Viva.pptx](assets/presentation/TriSync_DSD8_Final_Viva.pptx), and the accompanying notes are in [FINAL_PRESENTATION_NOTES.md](FINAL_PRESENTATION_NOTES.md).
