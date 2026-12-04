# Graded bug log — discovery fields and honest historical limits

This fills the original bug-log template's required fields without overwriting that reference. Full before/after narratives and retained failures remain in [BUG_HISTORY](../docs/BUG_HISTORY.md). Times-to-fix were not tracked and remain **unknown**, including this compliance pass; no inferred duration or personal finder is invented. Automation performed the new inspection/tests. Agent-assisted commits are not proof of personal module authorship.

| ID / date evidence | Module | Symptom / observed failure | Found by | Root cause / before → after | Time to fix | Fixing revision / regression |
| --- | --- | --- | --- | --- | --- | --- |
| B01 / 3Nov2026 | tb_alu_example | Icarus rejected function-result bit select | unit test (compiler) | Inline result select → local byte then select | unknown | 66f8789; tb_alu_example |
| B02 / 3Nov2026 | Windows runner | Spaced path split in bundled tool child | integration test | Direct launch → temporary drive alias | unknown | c14e089/073d18b; full suite |
| B03 / 19Nov2026 | accounting | Sample pipelines inflated distinct test count | review | Duplicate images/traces → explicit duplicate field | unknown | c14e089; sample duplicate checks |
| B04 / 1Dec2026 | timer documents | Automatic vectoring described for polled block | inspection | Proposal treated as actual → clearly scoped polling | unknown | 073d18b; source/status tests |
| B05 / 1Dec2026 | CPU IN | Accepted A6 written as DE at95ns | unit test: tb_cpu_handshake | Live input atWB → accepting-edge io_sample | unknown | 6328113; volatile-input scoreboard |
| B06 / 1Dec2026 | io_bus | Idle acknowledgment violated R20 | unit test: tb_io_bus | Unqualified availability → request-qualified ready | unknown | 6328113; idle check |
| B07 / 1Dec2026 | random ALU bench | Only6718validopcodehits in12000iterations | review of coverage bins | Signed random index → bounded indices,unknown checks,exact sum | unknown | 6328113; 12000random+200directed |
| B08 / 1Dec2026 | browser model | Canned traces/success fallback after APIerror | inspection | Literal demo results → real logs/error state | unknown | Engineering report series; raw per-case evidence |
| B09 / 3Dec2026 | instr_memory | Yosys unresolved fopen | synthesis inspection | File probe in synth path → distinct simulation path | unknown | 5978aad; retained rom-before.log |
| B10 / 3Dec2026 | synthesized ROM | Zero instructions,300clocks,LED00 | integration test: netlist smoke | Zero-fill dominates lowerer → padded readmemh only | unknown | 5978aad; 225-clock system netlist |
| B11 / 4Dec2026 | io_bus | R21 UART/timer missing; SEG_VALUE raw bits instead of hex | specification inspection against originalp22 | Partial decode → synthesizable UART,standard counter,hex scanning | unknown | f17de7a; tb_standard_io/tb_uart/tb_uart_echo |
| B12 / 4Dec2026 | SLOW_ECHO | First request accepted before its own delay; unrelated ports delayed | specification inspection, then dedicated bus scoreboards | Post-ack global busy → pre-ack0–7port-local wait | unknown | f17de7a; all eight delay bins and C34 |

Historical B01–B10 are supported by the preserved diagnoses/commits, not newly discovered failures. B11/B12 were confirmed in pre-change source1338f029, then exercised by new passing tests. Source before/after can be reproduced with Git; the current regression contains no intentionally failing negative control. Missing UART/display behavior was a contract gap, not a failing private grader result.

Remaining risk: no analogue or board tests; private stimulus absent; speculative timing/frequency is not claimed. This log cannot support a quantitative time-to-fix trend because actual durations are unknown. Member finder identities require signed confirmation where not recorded.
