# Two required T6 demonstrations and clock-level teaching sequence

These are actual CPU/ROM/peripheral simulations with visible output. Original specification §9.3 item5 permits LEDs, display or terminal; neither original PDF demands a PCB. An examiner can rerun both tests and inspect actual pins. Human presentation/recording is a separate task.

| Demonstration | Input / actual program | Expected and observed output | Fresh measured execution | Proof |
| --- | --- | --- | --- | --- |
| T36 / AppendixB.1 multiply |13and7; [ASM](../sim/multiply.asm), [HEX](../sim/multiply.hex) | R3=5B; LED5B=91 |51retirements,153clocks,CPI3 | [Console](evidence/spec/tb_dsd8_top_multiply.log), [VCD](evidence/spec/tb_dsd8_top_multiply.vcd.gz), C36 expected/actual traces |
| T37 / AppendixB.2 population count | B7 (six set bits); [ASM](../sim/popcount.asm), [HEX](../sim/popcount.hex) | R2=06; LED06 |44retirements,132clocks,CPI3 | [Console](evidence/spec/tb_dsd8_top_popcount.log), [VCD](evidence/spec/tb_dsd8_top_popcount.vcd.gz), C37 expected/actual traces |

```powershell
python scripts/run_wave.py tb_dsd8_top --asm multiply --no-view
python scripts/run_wave.py tb_dsd8_top --asm popcount --no-view
python scripts/run_spec_contracts.py
```

The first two commands expose actual LEDs and a measured monitor. The public-contract runner additionally compares every ten-field retirement and allRAM/output side effects; it archives assembly,HEX,expected/actual traces and console in [contracts.zip](evidence/spec/contracts.zip). No claimed output depends only on a GUI screenshot or a JavaScript teaching model.

## Instruction-to-result sequence for the viva

1. **LDI:** open [minimal ASM](../sim/ldi_add.asm) and [HEX](../sim/ldi_add.hex); identify PC000 → ROM1205 → opcode1, rd1, immediate05 → FETCH IR → WB write R1 at55ns; flags unchanged. Every-edge records are in [current.json](evidence/spec/current.json).
2. **ADD:** 1205,1403,4650,F000; select R1=05/R2=03; result08, flags0000, R3 write115ns; HLT145ns. [Authentic standalone waveform](assets/waveforms/viva-add.svg) remains valid; the unchanged core is recaptured under the current manifest.
3. **CMP/BNE:** three iterations, R1 countdown3→2→1→0, R2 accumulates1→2→3; CMP flags; branch next PCs003/003/007; 48active edges/16retirements. Use the [clock notebook](cycles.html) and current recapture.
4. **Memory:** walkthrough ST at205ns writes RAM2A=05; LD reads05. Show mem_we,address,data,RF readback and final LED05. [Current transfer](evidence/spec/current-transfer.svg) uses corrected echo timing.
5. **I/O:** port40 pre-ack wait; stable PC/IR/request; IO_WAIT; accepting IN sample and later RF write. The original47-clock capture is dated history; the current45-clock run is separate.
6. **UART:** [B.4 ASM](../sim/uart_echo.asm); actual serial RX48/69/21; status bit1 poll; read21 clears valid; OUT20 starts TX; status bit0 reports busy. An independent frame decoder prints Hi!. [Wire/CPU view](evidence/spec/uart-echo.svg), [console](evidence/spec/tb_uart_echo.log).
7. **PWM/event — central end-to-end example:** open [the source](../sim/interrupt_smoke.asm) and [the matching HEX](../sim/interrupt_smoke.hex), then follow PC 001 / E161 (`OUT 0x61,R0`) through the accepting edge at 75 ns and retirement at 85 ns. PC 013 / ED60 enables both channels at 615 ns and retires at 625 ns. Check all eleven configuration bytes in RAM F0–FA, then inspect the two measured channel waveforms and the timer-polling interval. The program finishes with LED A5 and HLT. [Clock-level ledger](evidence/final-session/clock-level.json), [integrated VCD](evidence/final-session/waves/tb_dsd8_interrupt_top.vcd.gz), [PWM measurements](evidence/final-session/measurements.json).

### Reproducible GTKWave walkthrough

From the repository root, this command recompiles and runs the integrated testbench, requires its PASS result, writes a fresh local VCD/layout under `sim/waves/`, and opens GTKWave:

```powershell
python scripts/run_wave.py tb_dsd8_interrupt_top
```

In the integrated viewer, first zoom to **65–85 ns** and add the instruction word, `dut.io_port`, `dut.io_wdata`, `dut.io_wr`, `dut.io_ready`, and `dut.u_cpu.retire`. The request is high before the75ns sampling edge; the bus write is accepted there, while retirement follows at85ns. Then zoom to **1665–2175 ns** and add `dut.u_pwm_controller.period_a`, `duty_a`, `u_pwm_a.phase_count`, `period_b`, `duty_b`, `u_pwm_b.phase_count`, and the four top-level `pwm_a_high/low` and `pwm_b_high/low` signals. The integrated VCD's 10ns testbench clock gives A a16-clock period (5 high, 9 low, 2 both-off) and B a24-clock period (7 high, 13 low, 4 both-off). Add `dut.u_cpu.retire` and the timer I/O signals to show the outputs continue during software polling.

For the focused unit-level viewer and its checked-in signal layout, run `python scripts/run_wave.py tb_pwm_demo`; it shows the separate P8/D3/T0 and P12/D5/T2 demonstration. Do not mix those settings with the integrated P16/D6/T1 and P24/D9/T2 run. Fresh `sim/waves/` outputs are local generated files, not report links or committed evidence.

Distinguish elapsed time from edge count and instruction retirement. A visible simulation result is not a physical-board measurement, inverter drive test or analog voltage.
