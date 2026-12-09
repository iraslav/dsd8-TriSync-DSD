# Abdul Wasia — individual ten-minute viva rehearsal

**Preparation only; recorded Git authorship does not establish sole module ownership or an attended defence.** Use the [whole-system answers](SYSTEM_ANSWERS.md), [team record](../TEAM.md) and actual RTL/evidence. A confirmed GitHub commit identity is not a substitute for personally understanding AI-assisted changes.

| Minutes | Closed-note exercise | Required concrete evidence |
| --- | --- | --- |
| 0–2 | Explain the CPU model, memory widths and instruction path | Trace one HEX word without prompts |
| 2–4 | Explain RF/ALU flags, ST/OUT operand routing and branching | Actual committing/accepting edges |
| 4–6 | Demonstrate standard UART/timer/display and wait contract | Hi! capture, read-to-clear, 0–7 bins |
| 6–8 | Explain PWM period/duty/dead-time/readback and event polling | Pin widths, byte writes, masks/W1C |
| 8–10 | Defend duplicate accounting, closure, synthesis counts and limits | Personal versus assisted work |

Examiner drills: Why does P12/D5/T2 give three high clocks rather than five? What happens with D=0 or T longer than a pulse? Why configure 16-bit PWM while disabled? Why is there no automatic ISR? Why does generic RAM use 2048 FF bits? What did ROM netlist simulation find? Why are 40 public contract executions not 40 new independent baseline cases?

- Confirm personally performed parts of `c14e089`, `073d18b`, `49641cc` and compliance integration: **to fill by Abdul Wasia**.
- Own technical reflection and one reproducible observation: **to fill**.
- Rehearsal date, independent examiner and findings: **not recorded**.
- Ten-minute no-notes completion and signature: **pending**.

## Personal engineering reflection — answer after confirming your own work

1. Which recorded change did you personally write, integrate, test or review? Separate those roles and link the evidence.
2. Which parts were AI-assisted or produced by another contributor, and how did you check that work?
3. What was challenging about following the CPU-to-PWM path from an `OUT` instruction to the measured pins?
4. What did the VCD or a failing test teach you that you had not understood beforehand?
5. Which technical uncertainty remains, and how does this project prepare you to address it as an engineer?

Do not treat Git attribution or this proposed viva order as proof of individual ownership. Leave this section pending until answered and signed by Abdul.
