# Final student sign-off and video handoff · 2026-12-03

The implementation and technical evidence are ready for review. This sheet records the remaining human actions. Check a box only after the named person completes it. Contribution statements and recording approval are still pending.

**4-Dec update:** use the [current recording script](VIDEO.md#timed-script), [fresh results and PDFs](compliance.html), [individual10-minuteviva packets](viva/SYSTEM_ANSWERS.md) and [partner-review form](PARTNER_REVIEW_PACKET.md). The old allocation/timestamps below retain their3-Decscope. PRs #2/#3 are merged; the new compliance PR has its own publication status. Each named checklist below remains the actual unsigned contribution-confirmation form.

**25-Dec video update:** the team supplied [the YouTube URL](https://youtu.be/VkzEDX9iVrg). Signed-out playback and technical-content review remain pending; do not treat the URL alone as verified video evidence.

**25-Dec publication update:** the final-review branch is [published](https://github.com/iraslav/dsd8-TriSync-DSD/tree/submission/january-01-final-review) with [PR #5](https://github.com/iraslav/dsd8-TriSync-DSD/pull/5) open against `main`. Both GitHub Actions runs passed; no merge has occurred. See the [January review record](JANUARY_01_FINAL_REVIEW.md) for exact commit and run details.

## Individual contribution confirmation

Complete the corresponding row and reflection in [TEAM.md](TEAM.md). A review, testing, integration or documentation contribution can be recorded with its actual evidence; do not infer ownership from a presentation assignment.

### Muhammad Zuhaib

- [ ] List personally completed implementation, integration, testing, documentation or review tasks, naming actual files/modules.
- [ ] Attach a commit, dated review, test log or other verifiable evidence for each claimed contribution; identify collaborators and assistance.
- [ ] Explain one instruction's PC/IR/operand/writeback/flags sequence using a specific captured edge or trace line.
- [ ] Write a first-person reflection: a problem encountered, the decision made, what was learned and one limitation or next test.
- [ ] Review the team's contribution table, approve the video speaking allocation, and sign/date the record.

Sign-off: **pending** · Date: **pending**

### Farooq Ahmed

- [ ] List personally completed implementation, integration, testing, documentation or review tasks, naming actual files/modules.
- [ ] Attach a commit, dated review, test log or other verifiable evidence for each claimed contribution; identify collaborators and assistance.
- [ ] Explain one personally run/reviewed bench: stimulus, expected behavior, PASS evidence and what that test could miss.
- [ ] Write a first-person reflection with one actual waveform/trace observation and one remaining uncertainty.
- [ ] Review the team's contribution table, approve the video speaking allocation, and sign/date the record.

Sign-off: **pending** · Date: **pending**

### Abdul Wasia

- [ ] Confirm the personal work represented by `c14e089` (accounting), `073d18b` (PWM/deliverables) and `49641cc` (faculty documentation), distinguishing implementation, integration and co-authored/assisted work.
- [ ] Link actual files, tests, commits and dated reviews supporting the final contribution statement.
- [ ] Explain one PWM timing or case-accounting trade-off using measured evidence, including how dead-time affects the programmed duty.
- [ ] Write a first-person reflection and identify one limitation or follow-up test.
- [ ] Review the team's contribution table, confirm the final branch/PR link and recording permissions, and sign/date the record.

Sign-off: **pending** · Date: **pending**

## Recording-ready 7:30 demonstration

Use the existing [shot-by-shot storyboard and narration](VIDEO.md), [slide notes](FINAL_PRESENTATION_NOTES.md), and [editable PowerPoint](assets/presentation/TriSync_DSD8_Final_Viva.pptx). No replacement diagrams, RTL or slides are needed.

**Suggested speaking allocation, subject to all three members' approval:** Muhammad Zuhaib introduces architecture; Farooq Ahmed explains instruction/handshake timing; Abdul Wasia demonstrates PWM/timer; Farooq presents verification/CPI and Muhammad closes with synthesis/review. This is a proposed recording role, not a claim of historical module ownership.

| Time | Proposed speaker | Screen and required point |
|---|---|---|
| 0:00–0:35 | Muhammad Zuhaib | Report home and names; state the CPU/PWM objective and identify `ED60`. |
| 0:35–1:30 | Muhammad Zuhaib | Datapath/FSM: 9-bit PC, 512×16 ROM, eight byte registers, 256-byte RAM, fetch/execute/writeback and IO_WAIT. |
| 1:30–2:35 | Farooq Ahmed | `execution.html`: `1205`, `1403`, `4650`; walkthrough ADD writes R3=08 at 145 ns; CMP/BNE taken/taken/not-taken; ST/LD at RAM `2A`. |
| 2:35–3:20 | Farooq Ahmed | Real GTKWave transfer capture: accept IN data at 385 ns, writeback at 395 ns; explain the accepted-read fix. |
| 3:20–4:40 | Abdul Wasia | Smoke ASM/HEX and configuration capture; A/B periods/duties/dead-time; P12/D5/T2 yields high/low/off 3/5/4; show period-255 five-duty sweep. |
| 4:40–5:30 | Abdul Wasia | `cycles.html#concurrent`: 52 edges, 17 retirements, zero PWM writes; A/B 160/240 ns periods, 1/2-clock gaps; timer status `00`→`11`, LED `A5`. |
| 5:30–6:35 | Farooq Ahmed | Run regression and show 62 unique PASS; explain the two sample pipelines overlap T36/T37; CPI multiply 153/51=3.00, corrected T34 15/4=3.75. |
| 6:35–7:30 | Muhammad Zuhaib | HAQ result, synthesis hierarchies and ROM failure/fix; 46 netlist checks, zero latches; show actual PR and pending human items. |

**Timing discipline:** the exact standalone four-instruction ADD capture writes R3 at 115 ns; the longer walkthrough writes it at 145 ns. State which capture is on screen. PWM unit-demo and integrated-smoke settings also differ. The scripted timer concurrent window is 1665–2175 ns.

### Preflight and recording

- [ ] Agree on names/speaking handovers and recording date; fill the signed contribution records first.
- [ ] Use readable 720p-or-better screen capture, microphone check, visible cursor and large terminal/GTKWave labels.
- [ ] Open the offline report, execution notebook, clock notebook, actual RTL, waveform capture, results, synthesis report and PR in advance.
- [ ] Run the commands below on the recording machine. Keep the terminal PASS summary available; label archived screenshots accurately.

```powershell
python scripts/run_all.py
python scripts/run_all.py --lint-only
python scripts/run_partner.py tests/partner/haq_flags.v --top tb_flags_reg
python scripts/validate_report.py
python scripts/run_synthesis.py --check
python scripts/run_wave.py tb_pwm_demo
```

- [ ] Record the existing storyboard in 5–10 minutes, with each student speaking and demonstrating a concrete technical point.
- [ ] Review audio, legibility, timing and numerical claims together; keep the original video file.
- [ ] Confirm the supplied video is team-approved and available to the instructor; retain the original recording and test playback from a separate viewer session.
- [ ] Verify the [team-provided video URL](https://youtu.be/VkzEDX9iVrg) from a signed-out/separate session and review its technical content against the cited RTL, simulation and waveform evidence. Record duration/date only after checking them; do not mark the video requirement verified beforehand.

**Video status: Team-provided URL received; signed-out playback and technical-content review pending.** Recording date, duration and team approval have not been confirmed.

## Shared delivery follow-up

- [ ] Complete the reciprocal partner-team review and written response to findings; the passing public HAQ bench is already archived separately.
- [ ] Ask the instructor to run/confirm private grading and clarify whether a physical board demonstration is required.
- [ ] Supply the original e-learning announcement and missing audio, then verify any additional requirements against those sources.
- [ ] GitHub Pages is not currently enabled (Pages API and public site return 404). If a live site is required, a repository administrator must open **Settings → Pages → Build and deployment**, select **Deploy from a branch**, choose branch **main** and folder **/(root)**, then save. Root publishing preserves the engineering page's relative links to the reports, RTL, dashboard and evidence. Wait for the Pages deployment to succeed, then verify `https://iraslav.github.io/dsd8-TriSync-DSD/docs/engineering.html`; do not call the offline file a live site before that check.
- [ ] Follow the [publication record](PUBLICATION.md) to review the final PR, passing checks and merge result.

## Requested audio search

Recursive filename searches found no `20261203_144601.aac` or `sir_audio_package` directory in the project checkout. Missing expected paths:

```text
E:\University\BE-CSE Vll\DSD\Project DSD\20261203_144601.aac
E:\University\BE-CSE Vll\DSD\Project DSD\sir_audio_package\20261203_144601.aac
```

No audio was listened to or transcribed. Supply the original file to authenticate spoken requirements. See [audio requirements status](PROFESSOR_AUDIO_REQUIREMENTS.md).
