# Demonstration video record and proposed eight-minute script

**Status: The group leader confirmed signed-out YouTube playback. Independent technical-content review remains pending.** [YouTube project demonstration](https://youtu.be/VkzEDX9iVrg).

## Public video metadata — checked 27 December 2026

- **URL:** https://youtu.be/VkzEDX9iVrg
- **Title:** “From Code to Signal | 8-Bit CPU Design with Timer & PWM in Verilog | DSD-8 Final Project”
- **Author:** Wasia Khan
- **Supplied runtime:** **13:41** (title and author were checked via oEmbed; runtime was supplied separately)
- **Reference timestamps:** [02:00](https://youtu.be/VkzEDX9iVrg?t=120), [03:43](https://youtu.be/VkzEDX9iVrg?t=223), [04:17](https://youtu.be/VkzEDX9iVrg?t=257), [04:50](https://youtu.be/VkzEDX9iVrg?t=290), [06:20](https://youtu.be/VkzEDX9iVrg?t=380), [07:11](https://youtu.be/VkzEDX9iVrg?t=431), [08:10](https://youtu.be/VkzEDX9iVrg?t=490), [08:35](https://youtu.be/VkzEDX9iVrg?t=515), [09:41](https://youtu.be/VkzEDX9iVrg?t=581), [10:48](https://youtu.be/VkzEDX9iVrg?t=648), [11:26](https://youtu.be/VkzEDX9iVrg?t=686), [12:07](https://youtu.be/VkzEDX9iVrg?t=727)

Chapter titles were not available in the public metadata, so the timestamps above are reference points only and are not labelled with invented chapter names. This metadata check does not establish playback access, the video's technical accuracy, spoken content, member contributions or approval. The supplied **13:41** video is distinct from the proposed short walkthrough below; the script is planning material, not a transcript or a claim about the uploaded video's coverage. Team members must confirm speaker order, personal reflections and contributions independently.

## Central thread

Follow `sim/interrupt_smoke.asm` and its checked-in `sim/interrupt_smoke.hex` from an unchanged DSD-8 instruction to two independent PWM output pairs. Use the actual integrated RTL capture, not the JavaScript teaching model. The conceptual PWM diagram explains terminology; the VCD, RTL and testbench establish what this implementation does.

### Preflight

From the repository root, confirm the normal regressions and report before screen-sharing:

```powershell
python scripts/run_all.py
python scripts/run_spec_contracts.py --ci
python scripts/run_wave.py tb_dsd8_interrupt_top
python dashboard/server.py --no-browser --port 8080
```

The integrated command compiles and runs the testbench and opens its freshly generated VCD in GTKWave. Its local `.vcd` and `.gtkw` outputs under `sim/waves/` are disposable generated files; do not link or describe them as published artifacts. In the browser, use the URL printed by the server.

## Timed script

| Time | Screen and action | Narration |
| --- | --- | --- |
| 0:00–0:40 | Dashboard → **Processor execution**; introduce the selected `interrupt_smoke` program and repository. | “We will trace one CPU program from ordinary DSD-8 instructions to two complementary digital outputs. The processor ISA is unchanged. This is RTL simulation evidence, not an inverter board or an analog measurement.” |
| 0:40–1:20 | Open `sim/interrupt_smoke.asm` beside `sim/interrupt_smoke.hex`; point to the channel-A setup and enable. | “The program writes configuration through existing `LDI` and `OUT` instructions. The source and checked-in image agree. Period and duty are two-byte fields; dead-time and the enable mask are separate registers.” |
| 1:20–2:10 | GTKWave, zoom **65–85 ns**; add instruction/PC, `dut.io_port`, `dut.io_wdata`, `dut.io_wr`, `dut.io_ready` and `dut.u_cpu.retire`. | “At PC 001 the word is E161, `OUT 0x61,R0`. The request is asserted before the 75 ns active edge and is accepted with port 61, data 10 and ready high. The instruction retires at 85 ns. A peripheral write and an instruction retirement are related but distinct events.” |
| 2:10–2:55 | Show the PWM register map and the report table; in the Processor view select the integrated program through its readback sequence. | “The CPU programs A as P16/D6/T1 and B as P24/D9/T2, enables both with mask 03, then reads eleven bytes back into RAM F0 through FA. Readback proves the settings reached the register interface; it does not alone prove the output pulse widths.” |
| 2:55–4:15 | GTKWave, zoom **1665–2175 ns**; add A/B periods, duties, phase counters, dead-time counters and all four outputs. | “Now compare the actual outputs with the settings. A repeats every 16 clocks: five high, nine low and two both-off clocks per period. B repeats every 24 clocks: seven high, thirteen low and four both-off clocks. The blank intervals keep the complementary pins from overlapping in this synchronous simulation.” |
| 4:15–4:55 | Show the explanatory conventional counter/comparator diagram, then return to the raw VCD and `rtl/pwm_controller.v`. | “This diagram is a teaching model, not measurement evidence. The RTL uses a phase counter, duty decision and registered dead-time interlock. We use the captured VCD and assertions—not the illustration—to substantiate behavior.” |
| 4:55–5:45 | Show timer-status polling and retirement during the concurrent window; finish at the final LED and HLT. | “The CPU polls and clears the optional event status while the PWM engines continue. In the measured interval, 52 execution edges contain 17 retirements and no PWM configuration writes. The program reports A5 on the LEDs and halts. This is software polling, not automatic CPU interrupt entry.” |
| 5:45–6:35 | Show the actual bench and results summary, then the five-setting period-255 duty sweep. | “The integration test checks readback, both channels, output activity, non-overlap, event behavior and final state. A separate period-255 sweep checks zero through full duty with zero dead-time. Do not mix those sweep settings with the integrated P16/P24 case or the standalone P8/P12 demo.” |
| 6:35–7:20 | Open the engineering report’s List of Figures, List of Tables, Chapter 8 and compliance table. | “The report compares the conventional model to this implementation and gives source paths, raw VCD provenance, exact page references, register values and limitations. The compliance table separates completed documentation from the human work that is still pending.” |
| 7:20–8:00 | Close on the human-status and technical-limitations sections. | “We have verified digital simulation behavior. We do not claim physical switching, gate-driver safety, FPGA timing closure, private grading, signed contributions or a completed recording. Each team member will describe only personally confirmed work and their own remaining questions.” |

Speaker names may be assigned to these time blocks only after the actual speakers agree. The allocation is presentation planning, not evidence of design ownership. Before the final take, each student should add one truthful first-person sentence on a challenge, a lesson, why their confirmed contribution mattered, an unresolved technical uncertainty and how the work prepares them as an engineer. The individual prompts are in `docs/viva/`.

## GTKWave signal checklist

For the first view, use the integrated `tb_dsd8_interrupt_top` VCD and inspect the instruction, port, write data, request, ready and retirement signals over 65–85 ns. For the output view, inspect:

```text
tb_dsd8_interrupt_top.dut.u_pwm_controller.period_a
tb_dsd8_interrupt_top.dut.u_pwm_controller.duty_a
tb_dsd8_interrupt_top.dut.u_pwm_controller.u_pwm_a.phase_count
tb_dsd8_interrupt_top.dut.u_pwm_controller.deadtime_a
tb_dsd8_interrupt_top.dut.u_pwm_controller.period_b
tb_dsd8_interrupt_top.dut.u_pwm_controller.duty_b
tb_dsd8_interrupt_top.dut.u_pwm_controller.u_pwm_b.phase_count
tb_dsd8_interrupt_top.dut.u_pwm_controller.deadtime_b
tb_dsd8_interrupt_top.pwm_a_high
tb_dsd8_interrupt_top.pwm_a_low
tb_dsd8_interrupt_top.pwm_b_high
tb_dsd8_interrupt_top.pwm_b_low
```

The saved source, signal names and screenshot provenance are listed in `docs/assets/screenshots/manifest.json`; the integrated VCD is `docs/evidence/final-session/waves/tb_dsd8_interrupt_top.vcd.gz`. These repository artifacts are the reproducible evidence; do not present a local GTKWave window or generated `sim/waves/` path as a newly published screenshot.

## Recording and review checklist

- [ ] Confirm speaker order, every individual's first-person reflection and the actual evidence each person personally owns or reviewed.
- [ ] Run the preflight commands; verify that the source, HEX and current evidence refer to the same program and revision.
- [ ] Use a real terminal, browser and GTKWave window. Do not replace hardware behavior with the dashboard's simplified teaching model.
- [ ] If recording a replacement for this proposed short walkthrough, keep it between seven and nine minutes and check signal names, units, zoom, legibility, narration and every quoted count against the report/VCD. The currently supplied video is **13:41**; do not claim the script matches its contents without reviewing it.
- [x] Confirm signed-out playback of the supplied YouTube video (reported by the group leader).
- [ ] Review the uploaded video's technical claims against source-linked evidence; record findings and obtain team approval.
- [ ] Confirm the applicable submission time limit. If the retained 5–10-minute requirement applies, submit a shorter cut or obtain instructor approval for the 13:41 upload.

**Supplied video URL:** [https://youtu.be/VkzEDX9iVrg](https://youtu.be/VkzEDX9iVrg) (title, author and runtime recorded above).
**Signed-out playback:** confirmed by the group leader. **Technical-content review:** pending. **Recording date and team approval:** not confirmed.
