# Farooq Ahmed — individual ten-minute viva rehearsal

**Preparation only; attendance, ownership and examination status remain unconfirmed.** Study the [whole-system answers](SYSTEM_ANSWERS.md), source and [demonstrations](../DEMONSTRATIONS.md). Speaking order does not establish module ownership.

| Minutes | Closed-note exercise | Required concrete evidence |
| --- | --- | --- |
| 0–2 | Explain model, widths, ISA formats, Harvard and separate ports | Decode an examiner-selected HEX word |
| 2–4 | Trace ADD, SUB/CMP carry/overflow and signed N xor V branching | Real RF/ALU/flags/PC edges |
| 4–6 | Show RAM read/write, held I/O request, UART poll/clear and display | Actual bus VCD |
| 6–8 | Explain PWM settings/dead-time and optional sticky-flag priority | Real output counts and status |
| 8–10 | Explain reference comparison, ALU bins, CPI and netlist limits | One genuine bug and personal work |

Examiner drills: Find the first differing trace line. Which unused fields are zero? Why does CMP not write the RF? Why is live read-data at WB unsafe? Why does local T40 not establish the private T40 result? Which samples are duplicates? Identify a remaining risk that your test cannot cover.

- Confirmed personal files/tests/reviews: **to fill by Farooq Ahmed**.
- Own technical reflection and one reproducible observation: **to fill**.
- Rehearsal date, independent examiner and findings: **not recorded**.
- Ten-minute no-notes completion and signature: **pending**.

## Personal engineering reflection — answer after confirming your own work

1. Which test, implementation, review or integration task did you personally perform? Link the actual file, revision or test record.
2. What made the task challenging, and what did you expect its result to be?
3. What did the real stimulus, oracle or waveform show that a simple final-value check would not?
4. Which limitation or uncertainty remains in the evidence, and how would you investigate it?
5. How will this lesson change the way you approach a future verification or design task?

Do not infer ownership from this proposed viva order. Leave this section pending until answered and signed by Farooq.
