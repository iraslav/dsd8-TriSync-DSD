# Professor feedback: final compliance record

This table maps the requested report, demonstration and presentation improvements to the current artifacts. “Complete” describes the documented technical work; it does not convert an unrecorded human task into evidence.

| Requirement | Location addressed | Status and remaining limitation |
| --- | --- | --- |
| Formal report structure, abstract, chapters and page-accurate contents | `doc/ENGINEERING_REPORT.md`; `docs/reports/engineering-validation.json` | Complete after the final PDF build; page references are checked against the rendered PDF. |
| List every report figure and table | Front matter in `doc/ENGINEERING_REPORT.md`; `docs/FINAL_FIGURE_INVENTORY.md` | Complete after the final validators confirm counts and actual PDF page references. |
| Follow one coherent example from instruction to hardware output | Report Chapter 8; `sim/interrupt_smoke.asm`; `sim/interrupt_smoke.hex` | Complete: the unchanged ISA configures both channels, reads them back and continues into timer polling. |
| Show the CPU transaction and distinguish peripheral acceptance from retirement | Report Chapter 8; `docs/evidence/final-session/clock-level.json`; integrated VCD | Complete: PC 001 / E161 is accepted at 75 ns and retires at 85 ns; PC 013 / ED60 is accepted at 615 ns and retires at 625 ns. |
| Explain a conventional PWM model and contrast it with the implementation | Report Figure 8.1; `docs/assets/engineering/pwm-model.svg`; `rtl/pwm_controller.v` | Complete as an explanatory digital model. It is explicitly not simulation, synthesis or power-stage evidence. |
| Give assumptions, register settings and measured counter/output behavior | Report Chapter 8 tables and source links; integrated VCD | Complete for the verified synchronous digital case. No analog waveform, inverter, gate driver or board result is claimed. |
| Use authentic, reproducible figures with titles, captions, references and provenance | Report figure inventory, manifests and VCD sources | Complete after the documentation validators pass; conceptual diagrams remain labeled as explanations, not measurements. |
| Explain the baseline CPU and ISA before PWM | Report Chapters 4–7; README execution section | Complete; the course instruction set and working RTL are unchanged. |
| Provide each student with separate learning/reflection prompts | `docs/TEAM.md`; each `docs/viva/<student>.md` | Prompts are present. First-person answers, contribution ownership, dates and signatures remain pending from the students. |
| Provide guided viva questions and follow-ups | `docs/viva/SYSTEM_ANSWERS.md` and individual viva packets | Preparation materials are present; no attendance or successful defence is claimed. |
| Prepare a seven-to-nine-minute walkthrough with real screen sequence | `docs/VIDEO.md` | An eight-minute script and GTKWave signal checklist are ready. **No recording or playback URL exists.** |
| Align README, report website and dashboard around the same demonstration | `README.md`; generated `docs/engineering.html`; `dashboard/index.html` | Complete after the final report/dashboard tests; the dashboard replays captured RTL edges and does not simulate hardware on slider movement. |
| Preserve original Design and Verification deliverables | `doc/DESIGN_REPORT.md`; `doc/VERIFICATION_REPORT.md`; their PDFs | No changes requested. Their eight- and five-page counts are verified separately from the comprehensive report. |
| State technical and human limitations honestly | Report Chapters 17–20; this record; team/viva materials | Fresh local Yosys 0.71 synthesis: seven generic tops, zero latches, 46 post-synthesis checks passed. No physical FPGA result, private grade, signed reciprocal review, personal testimony or completed presentation is inferred. |

The report/documentation revision was published in commit `0387596`. The 10-Dec-2026 synthesis refresh and its regenerated evidence are local and uncommitted; no additional publication or release was made.
