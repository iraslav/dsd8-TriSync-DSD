# 7:30 demonstration · storyboard and narration

**Status: prepared, not recorded.** Speakers and recording date to be agreed by Muhammad Zuhaib, Farooq Ahmed and Abdul Wasia. Screen-share the local checkout. The suggested narration leaves time in each shot to point at the named signal or run the command.

| Time | Picture / action | Narration |
|---|---|---|
| 0:00–0:35 | Report home, team line, highlight ED60 readout | “We are Muhammad Zuhaib, Farooq Ahmed and Abdul Wasia. Our objective is to build the same defined processor as the rest of the class and show what actually executes. This word enables two independent PWM channels. We will follow its path and inspect the resulting outputs.” |
| 0:35–1:30 | Datapath then FSM. Trace PC → ROM → IR → RF → WB with cursor. | “Nine PC bits select one of 512 words. The decoder slices a 16-bit word; eight byte registers supply operands. Instruction, data and port space are separate. FETCH captures; EXECUTE issues I/O if needed; WRITEBACK commits once. WAIT is entered only when a request cannot finish. HLT holds its address.” |
| 1:30–2:35 | Open `execution.html`, select ADD, ST, LD and CMP rows; expand `memory.svg`. | “At address 003 the assembler emits 4650. Its fields select R3, R1 and R2. The ALU adds 05 and 03; at 145 ns WB writes 08. The later store takes its data from rd, not rs2. At 205 ns RAM[2A] gets 05. LD reads it back. CMP has no register write and its Z flag takes BEQ to 00A.” |
| 2:35–3:20 | GTKWave transfer capture; point to state 2, ready and retire. | “Watch EC40 stay in the instruction register while the port is busy. The CPU accepts 05 at 385 ns, then writes it at 395 ns. A real fix here was sampling IN on acknowledge: using the next cycle’s bus value failed with a volatile responder.” |
| 3:20–4:40 | Show smoke listing/TSV and `configure-gtkw.png`; switch to PWM unit capture. | “ED60 puts 03 on port 60. A and B have separate 16-bit periods and duties and byte dead-times. The CPU reads the registers back into F0 through FA. In this separate short demo A repeats in eight clocks, B in twelve. B requests five high clocks but only three reach the high pin: two clocks are blank at each transition. Look for both-low, never both-high.” |
| 4:40–5:30 | Show timer unit then `poll.svg`; highlight 1845 and 1965 ns in TSV. | “These counters can match going up or stop at zero going down. Status contains sticky bits and an enabled-pending bit. In the CPU program only A is armed; the first read is 00, the second 11. Software writes A5 to LEDs and clears the flag at 59. Source priority is tested separately. There is no automatic interrupt entry.” |
| 5:30–6:35 | Run `python scripts/run_all.py`, show complete summary, open performance table. | “Seventeen benches and forty local trace comparisons pass. The two sample pipelines duplicate T36 and T37. Multiply takes 153 active edges for 51 retirements. Echo T34 takes 14 for four, including two stalls. We exclude reset and drain, include the retiring HLT. Compare our sort’s eight touched RAM bytes with the full 256-byte capacity.” |
| 6:35–7:30 | Open bug ledger, audit matrix and physical proposal; show who confirmed which contribution if available. | “The original random opcode counts did not add up. We now reject unknown stimuli and require every random trial to be counted. Our evidence supports RTL operation, not pin timing on a particular FPGA. UART coverage, external bench review and physical implementation are open. The retained VCDs, screenshots, counters and repro commands are in this checkout.” |

## Recording checklist

- [ ] Agree on speakers, confirm personal reflections, verify microphone, 720p or better capture and readable terminal/GTKWave zoom. Hide unrelated windows and notifications.
- [ ] On the recording machine run the regression and explicit lint. Open a real `.vcd` and its `.gtkw`; rehearse without conflating T36, walkthrough and smoke time axes.
- [ ] Show the opcode, address, data, clock/reset, retire edge, A/B high and low, status read, PASS totals and one stalled CPI. Say when using an archived screenshot.
- [ ] Keep between 5 and 10 minutes. Review text legibility, audio and the numerical claims against the local evidence.
- [ ] Obtain team approval, publish with viewer permissions, verify playback, and only then add the actual recording URL to the README and site.
