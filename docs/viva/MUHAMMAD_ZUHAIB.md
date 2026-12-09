# Muhammad Zuhaib — individual ten-minute viva rehearsal

**Preparation only; attendance, ownership and examination status remain unconfirmed.** Study the [whole-system answers](SYSTEM_ANSWERS.md) and [actual demonstrations](../DEMONSTRATIONS.md). This proposed rehearsal sequence does not assign historical modules.

| Minutes | Closed-note exercise | Required concrete evidence |
| --- | --- | --- |
| 0–2 | Draw CPU/ROM/RAM/port architecture; justify 8/9/16-bit widths | Actual datapath and top ports |
| 2–4 | Trace 1205 and 4650 through FETCH/EXECUTE/WB; explain the CMP/BNE loop | Current 12/48-edge examples |
| 4–6 | Explain ST routing, RAM reset, I/O acknowledgment and real UART status | Accepting edge/read-to-clear |
| 6–8 | Explain independent PWM, dead-time, standard timer and polled events | P12/D5/T2 and concurrent capture |
| 8–10 | Defend coverage, CPI, synthesis limits and one confirmed contribution | Raw log, revision, own reflection |

Examiner drills: What exact logic drives flags_we? Why is R0 not hardwired zero? What remains fixed for 200 wait clocks? How could an OUT side effect be wrong while traces match? What can an overflow bin not prove? What would break if ADDI were added? Answer using actual signals rather than memorized definitions.

- Confirmed personal files/tests/reviews: **to fill by Muhammad Zuhaib**.
- Own technical reflection and one reproducible observation: **to fill**.
- Rehearsal date, independent examiner and findings: **not recorded**.
- Ten-minute no-notes completion and signature: **pending**.

## Personal engineering reflection — answer after confirming your own work

1. Which source change, test, integration task or review did you personally perform? Give its file, revision or test-log link.
2. What was difficult about that task, and what did you first expect to happen?
3. Which measured signal or trace row changed or sharpened your understanding?
4. What technical question remains uncertain, and what experiment would resolve it?
5. How did this work prepare you for an engineering task beyond this course?

Do not infer ownership from this proposed viva order. Leave this section pending until answered and signed by Muhammad.
