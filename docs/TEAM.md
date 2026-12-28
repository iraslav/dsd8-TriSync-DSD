# Team record · confirmed roles and learning reflections

**Sukkur IBA University · Digital System Design final project**

Confirmed team order (report, website, README and presentation):

1. Abdul Wasia — Department of Computer Systems Engineering — Group Leader
2. Farooq Ahmed — Department of Computer Systems Engineering
3. Muhammad Zuhaib — Department of Electrical Engineering

**4-Dec update:** `f17de7a` records AI-assisted standard-I/O implementation and public-contract verification using the account-verified commit identity explicitly authorized by Abdul Wasia. This identifies publication provenance, not proof that a student personally authored or understood every generated change. The group leader confirmed the roles and reflection summaries below on 28 December 2026; individual signatures remain unrecorded. Separate [Muhammad](viva/MUHAMMAD_ZUHAIB.md), [Farooq](viva/FAROOQ_AHMED.md) and [Abdul](viva/ABDUL_WASIA.md) viva packets prepare the required 10-minute no-notes defence; none claims attendance.

Git authorship verifies a recorded change, not sole design ownership or hours. `Copilot` is an attribution on project commits, not a fourth student. The starter author is not a student team assignment. Do not turn the PDF's Member A/B/C placeholders into names without a signed record. Speaking order in the presentation is separate from module ownership.

## Confirmed individual contributions and learning reflections

The group leader, Abdul Wasia, confirmed the following team responsibilities and reflection summaries on 28 December 2026. The instructor-provided baseline architecture is credited to the instructor. These summaries acknowledge AI-assisted project work and do not assert exclusive authorship, individual signatures, or completed oral defences.

### Abdul Wasia — Department of Computer Systems Engineering — Group Leader

**Contribution:** Project coordination, system integration, PWM implementation, verification, engineering documentation, dashboard development and GitHub publication.

**Learning reflection:** I learned how hardware integration, RTL verification and Yosys synthesis work together. I also developed an understanding of why accurate test accounting and reproducible evidence are essential in engineering.

**Evidence:** Named author `c14e089` (case accounting), `073d18b` (PWM and deliverables; Copilot co-author), `49641cc` (faculty showcase). See the [verification report](../TESTING_REPORT.md).

### Farooq Ahmed — Department of Computer Systems Engineering

**Contribution:** PWM and timer analysis, complementary waveform verification, duty-cycle calculations and peripheral operation.

**Learning reflection:** I learned how counters, comparators and dead-time logic generate complementary PWM signals and prevent output overlap in digital simulation.

**Evidence:** Project-level evidence: [PWM RTL](../rtl/pwm_controller.v), [CPU-to-PWM integration program](../sim/interrupt_smoke.asm) and engineering-report PWM measurements. No identifiable individual Git author entry in the inspected history.

### Muhammad Zuhaib — Department of Electrical Engineering

**Contribution:** Analysis of the instructor-provided processor architecture, instruction execution, datapath, ALU and control FSM.

**Learning reflection:** I learned how assembly instructions travel through the processor's fetch, execute and writeback stages, and how timing diagrams demonstrate correct hardware operation.

**Evidence:** Project-level evidence: the baseline and clock-level execution chapters of the [engineering report](../doc/ENGINEERING_REPORT.md). No identifiable individual Git author entry in the inspected history.

## Dated milestones and scheduling

| Actual delivery date (Git author date) | Commit | Evidence available then |
|---|---|---|
| 2026-10-20 | `86b8c02` | Starter interfaces, course tools and two sample programs |
| 2026-10-27 | `a684414` | Processor, local conformance artifacts, timer/event add-on |
| 2026-11-03 | `4c5c52e` → `66f8789` | Testing report, then runner and ALU-example correction |
| 2026-11-19 | `c14e089` | Case accounting changed |
| 2026-12-01 | `073d18b`, `49641cc` | PWM and integration program; first faculty-facing web report |
| 2026-12-01 | `6328113` and this evidence series | Accepted-read fix, new tests and measured report; automation work, not assigned to a student |

The [Gantt](index.html#team) separates actual dated deliveries from the proposal. The specification gives **relative** W11–W16 deadlines, not absolute team planning dates. No milestone tags, attendance/time logs or earlier role sign-off were found. These are adjustable handoff windows, **not historical commitments**.

The [final handoff](FINAL_HANDOFF.md) provides a separate confirmation checklist for each named student and the proposed 7:30 recording allocation. The group leader's confirmation is recorded above. Separate member signatures and oral defence remain pending.
