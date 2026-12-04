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
7. **PWM/event:** configure through LDI/OUT, read F0–FA, show independent A/B periods/dead-time, CPU timer poll/clear, LED A5 and HLT. [Concurrent record](evidence/spec/current.json), [coexistence view](evidence/spec/coexistence.svg).

Before presenting, decompress retained VCDs or use run_wave to produce a fresh uncompressed dump and open the matching GTKWave layout. Distinguish elapsedtime fromedgecount and instructionretirement. A visible simulation result is not a physical-board measurement.
