# Professor audio requirements · 2026-12-03

## Recording and recognition status: BLOCKED

The current project checkout contains neither `20261203_144601.aac`, an MP3/WAV/M4A alternative, nor a `sir_audio_package` directory. Recursive filename searches were performed before the RTL audit. No recording was listened to or transcribed.

Python probes found no `whisper`, `faster_whisper`, `vosk`, `speech_recognition` or `torch` installation. `ffmpeg`, `whisper` and `whisper-cli` were also absent from PATH. Icarus **is** available through the existing local distribution even though it is absent from PATH; that does not provide speech recognition.

Consequently there is no Sindhi/Urdu/Hindi/English transcript, translation, timestamp list, or authenticated list of spoken criticisms. Supplying those without the recording would invent evidence. Provide the original recording or an accurately reviewed transcript to finish this phase; retain unclear speech as `[unclear, timestamp]`, with the original language alongside the English technical translation.

## Written requirements available for this audit

These are requirements from the user's written project-improvement request and the retained course documents, **not quotations from the recording**.

| Source | Simple-English requirement | Evidence / disposition |
|---|---|---|
| Written request, phases 3–5 | Explain widths, architecture, control, and actual instruction edges, beginning with LDI and ADD | [Architecture and execution supplement](CLOCK_LEVEL_ENGINEERING.md), [existing notebook](execution.html) |
| Written request, phases 6–7 | Measure two PWM channels, five duty values, dead-time, and CPU-independent operation; explain timer polling separately | [Concurrent evidence](evidence/clock-level.json), [PWM counts](evidence/pwm-duty-sweep.json), [timer/PWM source](../rtl/) |
| Written request, phases 8–12 | Explain modules and verify with genuine logs, an external bench, and a comparison of nine groups | [Atlas](modules.html), [cross-team record](CROSS_TEAM.md), [comparison](GROUP_COMPARISON.md) |
| Course specification §9.3 | Supply RTL, unit/conformance verification, reports, two integration demonstrations, individual defence | [Original PDF](../DSD8-Processor-Project-Specification.pdf), [submission audit](FINAL_PROJECT_AUDIT.md) |
| Course specification §9.1, M5 | Complete a partner-team design review and answer findings in writing | An imported public bench supplies external stimulus, not a signed partner review; team follow-up remains |
| Written request, phases 10 and 14 | Prepare an evidence-based report, editable presentation, notes, and a 5–10-minute demonstration video | [Deck/notes checklist](FINAL_SUBMISSION_CHECKLIST.md), [video status](VIDEO.md); the group leader confirmed signed-out playback. Content review and length compliance remain open. |
| Written request, phase 13 | Determine physical-implementation requirements | Specification §9.3 lists a demonstration, without explicitly requiring a programmed FPGA; no audio/e-learning upload is available to resolve additional requirements |

## Human confirmation required

1. Supply the missing audio and confirm technical names in an accurate multilingual transcript.
2. Supply the original e-learning announcement to authenticate its exact checklist and any physical-board requirement.
3. Confirm individual contributions and speakers, verify the supplied video's access/content, and complete the partner review.

The [final audit](FINAL_PROJECT_AUDIT.md) separates verified implementation from these unresolved delivery items.
