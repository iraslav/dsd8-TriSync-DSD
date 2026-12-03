# Measured clock-edge ledger

Generated from retained RTL VCDs by `python scripts/build_clock_evidence.py`.

State/operands/enables are sampled **before** the rising edge; arrows and LED values show settled effects after that edge. During FETCH the instruction column is ROM[PC], while the IR still holds the preceding instruction. RF state is reconstructed from actual retirement writes and compared with the course model for baseline programs. Non-ALU opcodes have an electrically present but unused ALU output.

## ldi_add

12 active edges / 4 retirements = 3.000000 CPI; 0 stalled request edges. Reset and post-halt observation excluded.

| Cycle / ns | PC → next | Instruction | FSM → next | A / B / ALU | Register change | ZNCV | RAM write | Output / handshake |
|---|---|---|---|---|---|---|---|---|
| 1 / 35 | 000 → 000 | 1205 LDI R1,5 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 2 / 45 | 000 → 000 | 1205 LDI R1,5 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 3 / 55 | 000 → 001 | 1205 LDI R1,5 | WRITEBACK → FETCH | 00 / 00 / 00 | R1: 00->05 | 0000->0000 | - | -; LED=00 |
| 4 / 65 | 001 → 001 | 1403 LDI R2,3 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 5 / 75 | 001 → 001 | 1403 LDI R2,3 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 6 / 85 | 001 → 002 | 1403 LDI R2,3 | WRITEBACK → FETCH | 00 / 00 / 00 | R2: 00->03 | 0000->0000 | - | -; LED=00 |
| 7 / 95 | 002 → 002 | 4650 ADD R3,R1,R2 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 8 / 105 | 002 → 002 | 4650 ADD R3,R1,R2 | EXECUTE → WRITEBACK | 05 / 03 / 08 | - | 0000->0000 | - | -; LED=00 |
| 9 / 115 | 002 → 003 | 4650 ADD R3,R1,R2 | WRITEBACK → FETCH | 05 / 03 / 08 | R3: 00->08 | 0000->0000 | - | -; LED=00 |
| 10 / 125 | 003 → 003 | F000 HLT | FETCH → EXECUTE | 05 / 03 / 08 | - | 0000->0000 | - | -; LED=00 |
| 11 / 135 | 003 → 003 | F000 HLT | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 12 / 145 | 003 → 003 | F000 HLT | WRITEBACK → HALTED | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |

## compare_loop

48 active edges / 16 retirements = 3.000000 CPI; 0 stalled request edges. Reset and post-halt observation excluded.

| Cycle / ns | PC → next | Instruction | FSM → next | A / B / ALU | Register change | ZNCV | RAM write | Output / handshake |
|---|---|---|---|---|---|---|---|---|
| 1 / 35 | 000 → 000 | 1203 LDI R1,3 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 2 / 45 | 000 → 000 | 1203 LDI R1,3 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 3 / 55 | 000 → 001 | 1203 LDI R1,3 | WRITEBACK → FETCH | 00 / 00 / 00 | R1: 00->03 | 0000->0000 | - | -; LED=00 |
| 4 / 65 | 001 → 001 | 1400 LDI R2,0 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 5 / 75 | 001 → 001 | 1400 LDI R2,0 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 6 / 85 | 001 → 002 | 1400 LDI R2,0 | WRITEBACK → FETCH | 00 / 00 / 00 | R2: 00->00 | 0000->0000 | - | -; LED=00 |
| 7 / 95 | 002 → 002 | 1601 LDI R3,1 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 8 / 105 | 002 → 002 | 1601 LDI R3,1 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 9 / 115 | 002 → 003 | 1601 LDI R3,1 | WRITEBACK → FETCH | 00 / 00 / 00 | R3: 00->01 | 0000->0000 | - | -; LED=00 |
| 10 / 125 | 003 → 003 | 4498 ADD R2,R2,R3 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 11 / 135 | 003 → 003 | 4498 ADD R2,R2,R3 | EXECUTE → WRITEBACK | 00 / 01 / 01 | - | 0000->0000 | - | -; LED=00 |
| 12 / 145 | 003 → 004 | 4498 ADD R2,R2,R3 | WRITEBACK → FETCH | 00 / 01 / 01 | R2: 00->01 | 0000->0000 | - | -; LED=00 |
| 13 / 155 | 004 → 004 | 5258 SUB R1,R1,R3 | FETCH → EXECUTE | 01 / 01 / 02 | - | 0000->0000 | - | -; LED=00 |
| 14 / 165 | 004 → 004 | 5258 SUB R1,R1,R3 | EXECUTE → WRITEBACK | 03 / 01 / 02 | - | 0000->0000 | - | -; LED=00 |
| 15 / 175 | 004 → 005 | 5258 SUB R1,R1,R3 | WRITEBACK → FETCH | 03 / 01 / 02 | R1: 03->02 | 0000->0010 | - | -; LED=00 |
| 16 / 185 | 005 → 005 | B040 CMP R1,R0 | FETCH → EXECUTE | 02 / 01 / 01 | - | 0010->0010 | - | -; LED=00 |
| 17 / 195 | 005 → 005 | B040 CMP R1,R0 | EXECUTE → WRITEBACK | 02 / 00 / 02 | - | 0010->0010 | - | -; LED=00 |
| 18 / 205 | 005 → 006 | B040 CMP R1,R0 | WRITEBACK → FETCH | 02 / 00 / 02 | - | 0010->0010 | - | -; LED=00 |
| 19 / 215 | 006 → 006 | D203 BNE 0x003 | FETCH → EXECUTE | 02 / 00 / 02 | - | 0010->0010 | - | -; LED=00 |
| 20 / 225 | 006 → 006 | D203 BNE 0x003 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0010->0010 | - | -; LED=00 |
| 21 / 235 | 006 → 003 | D203 BNE 0x003 | WRITEBACK → FETCH | 00 / 00 / 00 | - | 0010->0010 | - | -; LED=00 |
| 22 / 245 | 003 → 003 | 4498 ADD R2,R2,R3 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0010->0010 | - | -; LED=00 |
| 23 / 255 | 003 → 003 | 4498 ADD R2,R2,R3 | EXECUTE → WRITEBACK | 01 / 01 / 02 | - | 0010->0010 | - | -; LED=00 |
| 24 / 265 | 003 → 004 | 4498 ADD R2,R2,R3 | WRITEBACK → FETCH | 01 / 01 / 02 | R2: 01->02 | 0010->0000 | - | -; LED=00 |
| 25 / 275 | 004 → 004 | 5258 SUB R1,R1,R3 | FETCH → EXECUTE | 02 / 01 / 03 | - | 0000->0000 | - | -; LED=00 |
| 26 / 285 | 004 → 004 | 5258 SUB R1,R1,R3 | EXECUTE → WRITEBACK | 02 / 01 / 01 | - | 0000->0000 | - | -; LED=00 |
| 27 / 295 | 004 → 005 | 5258 SUB R1,R1,R3 | WRITEBACK → FETCH | 02 / 01 / 01 | R1: 02->01 | 0000->0010 | - | -; LED=00 |
| 28 / 305 | 005 → 005 | B040 CMP R1,R0 | FETCH → EXECUTE | 01 / 01 / 00 | - | 0010->0010 | - | -; LED=00 |
| 29 / 315 | 005 → 005 | B040 CMP R1,R0 | EXECUTE → WRITEBACK | 01 / 00 / 01 | - | 0010->0010 | - | -; LED=00 |
| 30 / 325 | 005 → 006 | B040 CMP R1,R0 | WRITEBACK → FETCH | 01 / 00 / 01 | - | 0010->0010 | - | -; LED=00 |
| 31 / 335 | 006 → 006 | D203 BNE 0x003 | FETCH → EXECUTE | 01 / 00 / 01 | - | 0010->0010 | - | -; LED=00 |
| 32 / 345 | 006 → 006 | D203 BNE 0x003 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0010->0010 | - | -; LED=00 |
| 33 / 355 | 006 → 003 | D203 BNE 0x003 | WRITEBACK → FETCH | 00 / 00 / 00 | - | 0010->0010 | - | -; LED=00 |
| 34 / 365 | 003 → 003 | 4498 ADD R2,R2,R3 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0010->0010 | - | -; LED=00 |
| 35 / 375 | 003 → 003 | 4498 ADD R2,R2,R3 | EXECUTE → WRITEBACK | 02 / 01 / 03 | - | 0010->0010 | - | -; LED=00 |
| 36 / 385 | 003 → 004 | 4498 ADD R2,R2,R3 | WRITEBACK → FETCH | 02 / 01 / 03 | R2: 02->03 | 0010->0000 | - | -; LED=00 |
| 37 / 395 | 004 → 004 | 5258 SUB R1,R1,R3 | FETCH → EXECUTE | 03 / 01 / 04 | - | 0000->0000 | - | -; LED=00 |
| 38 / 405 | 004 → 004 | 5258 SUB R1,R1,R3 | EXECUTE → WRITEBACK | 01 / 01 / 00 | - | 0000->0000 | - | -; LED=00 |
| 39 / 415 | 004 → 005 | 5258 SUB R1,R1,R3 | WRITEBACK → FETCH | 01 / 01 / 00 | R1: 01->00 | 0000->1010 | - | -; LED=00 |
| 40 / 425 | 005 → 005 | B040 CMP R1,R0 | FETCH → EXECUTE | 00 / 01 / FF | - | 1010->1010 | - | -; LED=00 |
| 41 / 435 | 005 → 005 | B040 CMP R1,R0 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 1010->1010 | - | -; LED=00 |
| 42 / 445 | 005 → 006 | B040 CMP R1,R0 | WRITEBACK → FETCH | 00 / 00 / 00 | - | 1010->1010 | - | -; LED=00 |
| 43 / 455 | 006 → 006 | D203 BNE 0x003 | FETCH → EXECUTE | 00 / 00 / 00 | - | 1010->1010 | - | -; LED=00 |
| 44 / 465 | 006 → 006 | D203 BNE 0x003 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 1010->1010 | - | -; LED=00 |
| 45 / 475 | 006 → 007 | D203 BNE 0x003 | WRITEBACK → FETCH | 00 / 00 / 00 | - | 1010->1010 | - | -; LED=00 |
| 46 / 485 | 007 → 007 | F000 HLT | FETCH → EXECUTE | 00 / 00 / 00 | - | 1010->1010 | - | -; LED=00 |
| 47 / 495 | 007 → 007 | F000 HLT | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 1010->1010 | - | -; LED=00 |
| 48 / 505 | 007 → 007 | F000 HLT | WRITEBACK → HALTED | 00 / 00 / 00 | - | 1010->1010 | - | -; LED=00 |

## walkthrough

47 active edges / 14 retirements = 3.357143 CPI; 5 stalled request edges. Reset and post-halt observation excluded.

| Cycle / ns | PC → next | Instruction | FSM → next | A / B / ALU | Register change | ZNCV | RAM write | Output / handshake |
|---|---|---|---|---|---|---|---|---|
| 1 / 35 | 000 → 000 | 102A LDI R0,42 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 2 / 45 | 000 → 000 | 102A LDI R0,42 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 3 / 55 | 000 → 001 | 102A LDI R0,42 | WRITEBACK → FETCH | 00 / 00 / 00 | R0: 00->2A | 0000->0000 | - | -; LED=00 |
| 4 / 65 | 001 → 001 | 1205 LDI R1,5 | FETCH → EXECUTE | 2A / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 5 / 75 | 001 → 001 | 1205 LDI R1,5 | EXECUTE → WRITEBACK | 2A / 2A / 00 | - | 0000->0000 | - | -; LED=00 |
| 6 / 85 | 001 → 002 | 1205 LDI R1,5 | WRITEBACK → FETCH | 2A / 2A / 00 | R1: 00->05 | 0000->0000 | - | -; LED=00 |
| 7 / 95 | 002 → 002 | 1403 LDI R2,3 | FETCH → EXECUTE | 2A / 2A / 00 | - | 0000->0000 | - | -; LED=00 |
| 8 / 105 | 002 → 002 | 1403 LDI R2,3 | EXECUTE → WRITEBACK | 2A / 2A / 00 | - | 0000->0000 | - | -; LED=00 |
| 9 / 115 | 002 → 003 | 1403 LDI R2,3 | WRITEBACK → FETCH | 2A / 2A / 00 | R2: 00->03 | 0000->0000 | - | -; LED=00 |
| 10 / 125 | 003 → 003 | 4650 ADD R3,R1,R2 | FETCH → EXECUTE | 2A / 2A / 00 | - | 0000->0000 | - | -; LED=00 |
| 11 / 135 | 003 → 003 | 4650 ADD R3,R1,R2 | EXECUTE → WRITEBACK | 05 / 03 / 08 | - | 0000->0000 | - | -; LED=00 |
| 12 / 145 | 003 → 004 | 4650 ADD R3,R1,R2 | WRITEBACK → FETCH | 05 / 03 / 08 | R3: 00->08 | 0000->0000 | - | -; LED=00 |
| 13 / 155 | 004 → 004 | 58D0 SUB R4,R3,R2 | FETCH → EXECUTE | 05 / 03 / 08 | - | 0000->0000 | - | -; LED=00 |
| 14 / 165 | 004 → 004 | 58D0 SUB R4,R3,R2 | EXECUTE → WRITEBACK | 08 / 03 / 05 | - | 0000->0000 | - | -; LED=00 |
| 15 / 175 | 004 → 005 | 58D0 SUB R4,R3,R2 | WRITEBACK → FETCH | 08 / 03 / 05 | R4: 00->05 | 0000->0010 | - | -; LED=00 |
| 16 / 185 | 005 → 005 | 3800 ST [R0],R4 | FETCH → EXECUTE | 08 / 03 / 05 | - | 0010->0010 | - | -; LED=00 |
| 17 / 195 | 005 → 005 | 3800 ST [R0],R4 | EXECUTE → WRITEBACK | 2A / 05 / 00 | - | 0010->0010 | - | -; LED=00 |
| 18 / 205 | 005 → 006 | 3800 ST [R0],R4 | WRITEBACK → FETCH | 2A / 05 / 00 | - | 0010->0010 | [2A]=05 | -; LED=00 |
| 19 / 215 | 006 → 006 | 2A00 LD R5,[R0] | FETCH → EXECUTE | 2A / 05 / 00 | - | 0010->0010 | - | -; LED=00 |
| 20 / 225 | 006 → 006 | 2A00 LD R5,[R0] | EXECUTE → WRITEBACK | 2A / 2A / 00 | - | 0010->0010 | - | -; LED=00 |
| 21 / 235 | 006 → 007 | 2A00 LD R5,[R0] | WRITEBACK → FETCH | 2A / 2A / 00 | R5: 00->05 | 0010->0010 | - | -; LED=00 |
| 22 / 245 | 007 → 007 | B148 CMP R5,R1 | FETCH → EXECUTE | 2A / 2A / 00 | - | 0010->0010 | - | -; LED=00 |
| 23 / 255 | 007 → 007 | B148 CMP R5,R1 | EXECUTE → WRITEBACK | 05 / 05 / 00 | - | 0010->0010 | - | -; LED=00 |
| 24 / 265 | 007 → 008 | B148 CMP R5,R1 | WRITEBACK → FETCH | 05 / 05 / 00 | - | 0010->1010 | - | -; LED=00 |
| 25 / 275 | 008 → 008 | D00A BEQ 0x00A | FETCH → EXECUTE | 05 / 05 / 00 | - | 1010->1010 | - | -; LED=00 |
| 26 / 285 | 008 → 008 | D00A BEQ 0x00A | EXECUTE → WRITEBACK | 2A / 05 / 00 | - | 1010->1010 | - | -; LED=00 |
| 27 / 295 | 008 → 00A | D00A BEQ 0x00A | WRITEBACK → FETCH | 2A / 05 / 00 | - | 1010->1010 | - | -; LED=00 |
| 28 / 305 | 00A → 00A | EB40 OUT 0x40,R5 | FETCH → EXECUTE | 2A / 05 / 00 | - | 1010->1010 | - | -; LED=00 |
| 29 / 315 | 00A → 00A | EB40 OUT 0x40,R5 | EXECUTE → WRITEBACK | 05 / 05 / 00 | - | 1010->1010 | - | OUT 40=05 ready=1; LED=00 |
| 30 / 325 | 00A → 00B | EB40 OUT 0x40,R5 | WRITEBACK → FETCH | 05 / 05 / 00 | - | 1010->1010 | - | -; LED=00 |
| 31 / 335 | 00B → 00B | EC40 IN R6,0x40 | FETCH → EXECUTE | 05 / 05 / 00 | - | 1010->1010 | - | -; LED=00 |
| 32 / 345 | 00B → 00B | EC40 IN R6,0x40 | EXECUTE → IO_WAIT | 05 / 2A / 00 | - | 1010->1010 | - | IN 40=05 ready=0; LED=00 |
| 33 / 355 | 00B → 00B | EC40 IN R6,0x40 | IO_WAIT → IO_WAIT | 05 / 2A / 00 | - | 1010->1010 | - | IN 40=05 ready=0; LED=00 |
| 34 / 365 | 00B → 00B | EC40 IN R6,0x40 | IO_WAIT → IO_WAIT | 05 / 2A / 00 | - | 1010->1010 | - | IN 40=05 ready=0; LED=00 |
| 35 / 375 | 00B → 00B | EC40 IN R6,0x40 | IO_WAIT → IO_WAIT | 05 / 2A / 00 | - | 1010->1010 | - | IN 40=05 ready=0; LED=00 |
| 36 / 385 | 00B → 00B | EC40 IN R6,0x40 | IO_WAIT → WRITEBACK | 05 / 2A / 00 | - | 1010->1010 | - | IN 40=05 ready=1; LED=00 |
| 37 / 395 | 00B → 00C | EC40 IN R6,0x40 | WRITEBACK → FETCH | 05 / 2A / 00 | R6: 00->05 | 1010->1010 | - | -; LED=00 |
| 38 / 405 | 00C → 00C | C00E JMP 0x00E | FETCH → EXECUTE | 05 / 2A / 00 | - | 1010->1010 | - | -; LED=00 |
| 39 / 415 | 00C → 00C | C00E JMP 0x00E | EXECUTE → WRITEBACK | 2A / 05 / 00 | - | 1010->1010 | - | -; LED=00 |
| 40 / 425 | 00C → 00E | C00E JMP 0x00E | WRITEBACK → FETCH | 2A / 05 / 00 | - | 1010->1010 | - | -; LED=00 |
| 41 / 435 | 00E → 00E | ED02 OUT 0x02,R6 | FETCH → EXECUTE | 2A / 05 / 00 | - | 1010->1010 | - | -; LED=00 |
| 42 / 445 | 00E → 00E | ED02 OUT 0x02,R6 | EXECUTE → IO_WAIT | 05 / 05 / 00 | - | 1010->1010 | - | OUT 02=05 ready=0; LED=00 |
| 43 / 455 | 00E → 00E | ED02 OUT 0x02,R6 | IO_WAIT → WRITEBACK | 05 / 05 / 00 | - | 1010->1010 | - | OUT 02=05 ready=1; LED=05 |
| 44 / 465 | 00E → 00F | ED02 OUT 0x02,R6 | WRITEBACK → FETCH | 05 / 05 / 00 | - | 1010->1010 | - | -; LED=05 |
| 45 / 475 | 00F → 00F | F000 HLT | FETCH → EXECUTE | 05 / 05 / 00 | - | 1010->1010 | - | -; LED=05 |
| 46 / 485 | 00F → 00F | F000 HLT | EXECUTE → WRITEBACK | 2A / 2A / 00 | - | 1010->1010 | - | -; LED=05 |
| 47 / 495 | 00F → 00F | F000 HLT | WRITEBACK → HALTED | 2A / 2A / 00 | - | 1010->1010 | - | -; LED=05 |

## interrupt_smoke

225 active edges / 75 retirements = 3.000000 CPI; 0 stalled request edges. Reset and post-halt observation excluded.

| Cycle / ns | PC → next | Instruction | FSM → next | A / B / ALU | Register change | ZNCV | RAM write | Output / handshake |
|---|---|---|---|---|---|---|---|---|
| 1 / 35 | 000 → 000 | 1010 LDI R0,16 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 2 / 45 | 000 → 000 | 1010 LDI R0,16 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 3 / 55 | 000 → 001 | 1010 LDI R0,16 | WRITEBACK → FETCH | 00 / 00 / 00 | R0: 00->10 | 0000->0000 | - | -; LED=00 |
| 4 / 65 | 001 → 001 | E161 OUT 0x61,R0 | FETCH → EXECUTE | 10 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 5 / 75 | 001 → 001 | E161 OUT 0x61,R0 | EXECUTE → WRITEBACK | 00 / 10 / 00 | - | 0000->0000 | - | OUT 61=10 ready=1; LED=00 |
| 6 / 85 | 001 → 002 | E161 OUT 0x61,R0 | WRITEBACK → FETCH | 00 / 10 / 00 | - | 0000->0000 | - | -; LED=00 |
| 7 / 95 | 002 → 002 | 1006 LDI R0,6 | FETCH → EXECUTE | 00 / 10 / 00 | - | 0000->0000 | - | -; LED=00 |
| 8 / 105 | 002 → 002 | 1006 LDI R0,6 | EXECUTE → WRITEBACK | 10 / 10 / 00 | - | 0000->0000 | - | -; LED=00 |
| 9 / 115 | 002 → 003 | 1006 LDI R0,6 | WRITEBACK → FETCH | 10 / 10 / 00 | R0: 10->06 | 0000->0000 | - | -; LED=00 |
| 10 / 125 | 003 → 003 | E163 OUT 0x63,R0 | FETCH → EXECUTE | 06 / 06 / 00 | - | 0000->0000 | - | -; LED=00 |
| 11 / 135 | 003 → 003 | E163 OUT 0x63,R0 | EXECUTE → WRITEBACK | 00 / 06 / 00 | - | 0000->0000 | - | OUT 63=06 ready=1; LED=00 |
| 12 / 145 | 003 → 004 | E163 OUT 0x63,R0 | WRITEBACK → FETCH | 00 / 06 / 00 | - | 0000->0000 | - | -; LED=00 |
| 13 / 155 | 004 → 004 | 1000 LDI R0,0 | FETCH → EXECUTE | 00 / 06 / 00 | - | 0000->0000 | - | -; LED=00 |
| 14 / 165 | 004 → 004 | 1000 LDI R0,0 | EXECUTE → WRITEBACK | 06 / 06 / 00 | - | 0000->0000 | - | -; LED=00 |
| 15 / 175 | 004 → 005 | 1000 LDI R0,0 | WRITEBACK → FETCH | 06 / 06 / 00 | R0: 06->00 | 0000->0000 | - | -; LED=00 |
| 16 / 185 | 005 → 005 | E162 OUT 0x62,R0 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 17 / 195 | 005 → 005 | E162 OUT 0x62,R0 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0000->0000 | - | OUT 62=00 ready=1; LED=00 |
| 18 / 205 | 005 → 006 | E162 OUT 0x62,R0 | WRITEBACK → FETCH | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 19 / 215 | 006 → 006 | E164 OUT 0x64,R0 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 20 / 225 | 006 → 006 | E164 OUT 0x64,R0 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0000->0000 | - | OUT 64=00 ready=1; LED=00 |
| 21 / 235 | 006 → 007 | E164 OUT 0x64,R0 | WRITEBACK → FETCH | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 22 / 245 | 007 → 007 | 1001 LDI R0,1 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 23 / 255 | 007 → 007 | 1001 LDI R0,1 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 24 / 265 | 007 → 008 | 1001 LDI R0,1 | WRITEBACK → FETCH | 00 / 00 / 00 | R0: 00->01 | 0000->0000 | - | -; LED=00 |
| 25 / 275 | 008 → 008 | E165 OUT 0x65,R0 | FETCH → EXECUTE | 01 / 01 / 00 | - | 0000->0000 | - | -; LED=00 |
| 26 / 285 | 008 → 008 | E165 OUT 0x65,R0 | EXECUTE → WRITEBACK | 00 / 01 / 00 | - | 0000->0000 | - | OUT 65=01 ready=1; LED=00 |
| 27 / 295 | 008 → 009 | E165 OUT 0x65,R0 | WRITEBACK → FETCH | 00 / 01 / 00 | - | 0000->0000 | - | -; LED=00 |
| 28 / 305 | 009 → 009 | 1018 LDI R0,24 | FETCH → EXECUTE | 00 / 01 / 00 | - | 0000->0000 | - | -; LED=00 |
| 29 / 315 | 009 → 009 | 1018 LDI R0,24 | EXECUTE → WRITEBACK | 01 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 30 / 325 | 009 → 00A | 1018 LDI R0,24 | WRITEBACK → FETCH | 01 / 00 / 00 | R0: 01->18 | 0000->0000 | - | -; LED=00 |
| 31 / 335 | 00A → 00A | E166 OUT 0x66,R0 | FETCH → EXECUTE | 18 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 32 / 345 | 00A → 00A | E166 OUT 0x66,R0 | EXECUTE → WRITEBACK | 00 / 18 / 00 | - | 0000->0000 | - | OUT 66=18 ready=1; LED=00 |
| 33 / 355 | 00A → 00B | E166 OUT 0x66,R0 | WRITEBACK → FETCH | 00 / 18 / 00 | - | 0000->0000 | - | -; LED=00 |
| 34 / 365 | 00B → 00B | 1009 LDI R0,9 | FETCH → EXECUTE | 00 / 18 / 00 | - | 0000->0000 | - | -; LED=00 |
| 35 / 375 | 00B → 00B | 1009 LDI R0,9 | EXECUTE → WRITEBACK | 18 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 36 / 385 | 00B → 00C | 1009 LDI R0,9 | WRITEBACK → FETCH | 18 / 00 / 00 | R0: 18->09 | 0000->0000 | - | -; LED=00 |
| 37 / 395 | 00C → 00C | E168 OUT 0x68,R0 | FETCH → EXECUTE | 09 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 38 / 405 | 00C → 00C | E168 OUT 0x68,R0 | EXECUTE → WRITEBACK | 00 / 09 / 00 | - | 0000->0000 | - | OUT 68=09 ready=1; LED=00 |
| 39 / 415 | 00C → 00D | E168 OUT 0x68,R0 | WRITEBACK → FETCH | 00 / 09 / 00 | - | 0000->0000 | - | -; LED=00 |
| 40 / 425 | 00D → 00D | 1000 LDI R0,0 | FETCH → EXECUTE | 00 / 09 / 00 | - | 0000->0000 | - | -; LED=00 |
| 41 / 435 | 00D → 00D | 1000 LDI R0,0 | EXECUTE → WRITEBACK | 09 / 09 / 00 | - | 0000->0000 | - | -; LED=00 |
| 42 / 445 | 00D → 00E | 1000 LDI R0,0 | WRITEBACK → FETCH | 09 / 09 / 00 | R0: 09->00 | 0000->0000 | - | -; LED=00 |
| 43 / 455 | 00E → 00E | E167 OUT 0x67,R0 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 44 / 465 | 00E → 00E | E167 OUT 0x67,R0 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0000->0000 | - | OUT 67=00 ready=1; LED=00 |
| 45 / 475 | 00E → 00F | E167 OUT 0x67,R0 | WRITEBACK → FETCH | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 46 / 485 | 00F → 00F | E169 OUT 0x69,R0 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 47 / 495 | 00F → 00F | E169 OUT 0x69,R0 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0000->0000 | - | OUT 69=00 ready=1; LED=00 |
| 48 / 505 | 00F → 010 | E169 OUT 0x69,R0 | WRITEBACK → FETCH | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 49 / 515 | 010 → 010 | 1002 LDI R0,2 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 50 / 525 | 010 → 010 | 1002 LDI R0,2 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 51 / 535 | 010 → 011 | 1002 LDI R0,2 | WRITEBACK → FETCH | 00 / 00 / 00 | R0: 00->02 | 0000->0000 | - | -; LED=00 |
| 52 / 545 | 011 → 011 | E16A OUT 0x6A,R0 | FETCH → EXECUTE | 02 / 02 / 00 | - | 0000->0000 | - | -; LED=00 |
| 53 / 555 | 011 → 011 | E16A OUT 0x6A,R0 | EXECUTE → WRITEBACK | 00 / 02 / 00 | - | 0000->0000 | - | OUT 6A=02 ready=1; LED=00 |
| 54 / 565 | 011 → 012 | E16A OUT 0x6A,R0 | WRITEBACK → FETCH | 00 / 02 / 00 | - | 0000->0000 | - | -; LED=00 |
| 55 / 575 | 012 → 012 | 1C03 LDI R6,3 | FETCH → EXECUTE | 00 / 02 / 00 | - | 0000->0000 | - | -; LED=00 |
| 56 / 585 | 012 → 012 | 1C03 LDI R6,3 | EXECUTE → WRITEBACK | 02 / 02 / 00 | - | 0000->0000 | - | -; LED=00 |
| 57 / 595 | 012 → 013 | 1C03 LDI R6,3 | WRITEBACK → FETCH | 02 / 02 / 00 | R6: 00->03 | 0000->0000 | - | -; LED=00 |
| 58 / 605 | 013 → 013 | ED60 OUT 0x60,R6 | FETCH → EXECUTE | 02 / 02 / 00 | - | 0000->0000 | - | -; LED=00 |
| 59 / 615 | 013 → 013 | ED60 OUT 0x60,R6 | EXECUTE → WRITEBACK | 00 / 03 / 00 | - | 0000->0000 | - | OUT 60=03 ready=1; LED=00 |
| 60 / 625 | 013 → 014 | ED60 OUT 0x60,R6 | WRITEBACK → FETCH | 00 / 03 / 00 | - | 0000->0000 | - | -; LED=00 |
| 61 / 635 | 014 → 014 | 1CF0 LDI R6,240 | FETCH → EXECUTE | 00 / 03 / 00 | - | 0000->0000 | - | -; LED=00 |
| 62 / 645 | 014 → 014 | 1CF0 LDI R6,240 | EXECUTE → WRITEBACK | 00 / 03 / 00 | - | 0000->0000 | - | -; LED=00 |
| 63 / 655 | 014 → 015 | 1CF0 LDI R6,240 | WRITEBACK → FETCH | 00 / 03 / 00 | R6: 03->F0 | 0000->0000 | - | -; LED=00 |
| 64 / 665 | 015 → 015 | E861 IN R4,0x61 | FETCH → EXECUTE | 00 / F0 / 00 | - | 0000->0000 | - | -; LED=00 |
| 65 / 675 | 015 → 015 | E861 IN R4,0x61 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0000->0000 | - | IN 61=10 ready=1; LED=00 |
| 66 / 685 | 015 → 016 | E861 IN R4,0x61 | WRITEBACK → FETCH | 00 / 00 / 00 | R4: 00->10 | 0000->0000 | - | -; LED=00 |
| 67 / 695 | 016 → 016 | 3980 ST [R6],R4 | FETCH → EXECUTE | 00 / 10 / 00 | - | 0000->0000 | - | -; LED=00 |
| 68 / 705 | 016 → 016 | 3980 ST [R6],R4 | EXECUTE → WRITEBACK | F0 / 10 / 00 | - | 0000->0000 | - | -; LED=00 |
| 69 / 715 | 016 → 017 | 3980 ST [R6],R4 | WRITEBACK → FETCH | F0 / 10 / 00 | - | 0000->0000 | [F0]=10 | -; LED=00 |
| 70 / 725 | 017 → 017 | 1CF1 LDI R6,241 | FETCH → EXECUTE | F0 / 10 / 00 | - | 0000->0000 | - | -; LED=00 |
| 71 / 735 | 017 → 017 | 1CF1 LDI R6,241 | EXECUTE → WRITEBACK | 00 / F0 / 00 | - | 0000->0000 | - | -; LED=00 |
| 72 / 745 | 017 → 018 | 1CF1 LDI R6,241 | WRITEBACK → FETCH | 00 / F0 / 00 | R6: F0->F1 | 0000->0000 | - | -; LED=00 |
| 73 / 755 | 018 → 018 | E862 IN R4,0x62 | FETCH → EXECUTE | 00 / F1 / 00 | - | 0000->0000 | - | -; LED=00 |
| 74 / 765 | 018 → 018 | E862 IN R4,0x62 | EXECUTE → WRITEBACK | 00 / 10 / 00 | - | 0000->0000 | - | IN 62=00 ready=1; LED=00 |
| 75 / 775 | 018 → 019 | E862 IN R4,0x62 | WRITEBACK → FETCH | 00 / 10 / 00 | R4: 10->00 | 0000->0000 | - | -; LED=00 |
| 76 / 785 | 019 → 019 | 3980 ST [R6],R4 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 77 / 795 | 019 → 019 | 3980 ST [R6],R4 | EXECUTE → WRITEBACK | F1 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 78 / 805 | 019 → 01A | 3980 ST [R6],R4 | WRITEBACK → FETCH | F1 / 00 / 00 | - | 0000->0000 | [F1]=00 | -; LED=00 |
| 79 / 815 | 01A → 01A | 1CF2 LDI R6,242 | FETCH → EXECUTE | F1 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 80 / 825 | 01A → 01A | 1CF2 LDI R6,242 | EXECUTE → WRITEBACK | 00 / F1 / 00 | - | 0000->0000 | - | -; LED=00 |
| 81 / 835 | 01A → 01B | 1CF2 LDI R6,242 | WRITEBACK → FETCH | 00 / F1 / 00 | R6: F1->F2 | 0000->0000 | - | -; LED=00 |
| 82 / 845 | 01B → 01B | E863 IN R4,0x63 | FETCH → EXECUTE | 00 / F2 / 00 | - | 0000->0000 | - | -; LED=00 |
| 83 / 855 | 01B → 01B | E863 IN R4,0x63 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0000->0000 | - | IN 63=06 ready=1; LED=00 |
| 84 / 865 | 01B → 01C | E863 IN R4,0x63 | WRITEBACK → FETCH | 00 / 00 / 00 | R4: 00->06 | 0000->0000 | - | -; LED=00 |
| 85 / 875 | 01C → 01C | 3980 ST [R6],R4 | FETCH → EXECUTE | 00 / 06 / 00 | - | 0000->0000 | - | -; LED=00 |
| 86 / 885 | 01C → 01C | 3980 ST [R6],R4 | EXECUTE → WRITEBACK | F2 / 06 / 00 | - | 0000->0000 | - | -; LED=00 |
| 87 / 895 | 01C → 01D | 3980 ST [R6],R4 | WRITEBACK → FETCH | F2 / 06 / 00 | - | 0000->0000 | [F2]=06 | -; LED=00 |
| 88 / 905 | 01D → 01D | 1CF3 LDI R6,243 | FETCH → EXECUTE | F2 / 06 / 00 | - | 0000->0000 | - | -; LED=00 |
| 89 / 915 | 01D → 01D | 1CF3 LDI R6,243 | EXECUTE → WRITEBACK | 00 / F2 / 00 | - | 0000->0000 | - | -; LED=00 |
| 90 / 925 | 01D → 01E | 1CF3 LDI R6,243 | WRITEBACK → FETCH | 00 / F2 / 00 | R6: F2->F3 | 0000->0000 | - | -; LED=00 |
| 91 / 935 | 01E → 01E | E864 IN R4,0x64 | FETCH → EXECUTE | 00 / F3 / 00 | - | 0000->0000 | - | -; LED=00 |
| 92 / 945 | 01E → 01E | E864 IN R4,0x64 | EXECUTE → WRITEBACK | 00 / 06 / 00 | - | 0000->0000 | - | IN 64=00 ready=1; LED=00 |
| 93 / 955 | 01E → 01F | E864 IN R4,0x64 | WRITEBACK → FETCH | 00 / 06 / 00 | R4: 06->00 | 0000->0000 | - | -; LED=00 |
| 94 / 965 | 01F → 01F | 3980 ST [R6],R4 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 95 / 975 | 01F → 01F | 3980 ST [R6],R4 | EXECUTE → WRITEBACK | F3 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 96 / 985 | 01F → 020 | 3980 ST [R6],R4 | WRITEBACK → FETCH | F3 / 00 / 00 | - | 0000->0000 | [F3]=00 | -; LED=00 |
| 97 / 995 | 020 → 020 | 1CF4 LDI R6,244 | FETCH → EXECUTE | F3 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 98 / 1005 | 020 → 020 | 1CF4 LDI R6,244 | EXECUTE → WRITEBACK | 00 / F3 / 00 | - | 0000->0000 | - | -; LED=00 |
| 99 / 1015 | 020 → 021 | 1CF4 LDI R6,244 | WRITEBACK → FETCH | 00 / F3 / 00 | R6: F3->F4 | 0000->0000 | - | -; LED=00 |
| 100 / 1025 | 021 → 021 | E865 IN R4,0x65 | FETCH → EXECUTE | 00 / F4 / 00 | - | 0000->0000 | - | -; LED=00 |
| 101 / 1035 | 021 → 021 | E865 IN R4,0x65 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0000->0000 | - | IN 65=01 ready=1; LED=00 |
| 102 / 1045 | 021 → 022 | E865 IN R4,0x65 | WRITEBACK → FETCH | 00 / 00 / 00 | R4: 00->01 | 0000->0000 | - | -; LED=00 |
| 103 / 1055 | 022 → 022 | 3980 ST [R6],R4 | FETCH → EXECUTE | 00 / 01 / 00 | - | 0000->0000 | - | -; LED=00 |
| 104 / 1065 | 022 → 022 | 3980 ST [R6],R4 | EXECUTE → WRITEBACK | F4 / 01 / 00 | - | 0000->0000 | - | -; LED=00 |
| 105 / 1075 | 022 → 023 | 3980 ST [R6],R4 | WRITEBACK → FETCH | F4 / 01 / 00 | - | 0000->0000 | [F4]=01 | -; LED=00 |
| 106 / 1085 | 023 → 023 | 1CF5 LDI R6,245 | FETCH → EXECUTE | F4 / 01 / 00 | - | 0000->0000 | - | -; LED=00 |
| 107 / 1095 | 023 → 023 | 1CF5 LDI R6,245 | EXECUTE → WRITEBACK | 00 / F4 / 00 | - | 0000->0000 | - | -; LED=00 |
| 108 / 1105 | 023 → 024 | 1CF5 LDI R6,245 | WRITEBACK → FETCH | 00 / F4 / 00 | R6: F4->F5 | 0000->0000 | - | -; LED=00 |
| 109 / 1115 | 024 → 024 | E866 IN R4,0x66 | FETCH → EXECUTE | 00 / F5 / 00 | - | 0000->0000 | - | -; LED=00 |
| 110 / 1125 | 024 → 024 | E866 IN R4,0x66 | EXECUTE → WRITEBACK | 00 / 01 / 00 | - | 0000->0000 | - | IN 66=18 ready=1; LED=00 |
| 111 / 1135 | 024 → 025 | E866 IN R4,0x66 | WRITEBACK → FETCH | 00 / 01 / 00 | R4: 01->18 | 0000->0000 | - | -; LED=00 |
| 112 / 1145 | 025 → 025 | 3980 ST [R6],R4 | FETCH → EXECUTE | 00 / 18 / 00 | - | 0000->0000 | - | -; LED=00 |
| 113 / 1155 | 025 → 025 | 3980 ST [R6],R4 | EXECUTE → WRITEBACK | F5 / 18 / 00 | - | 0000->0000 | - | -; LED=00 |
| 114 / 1165 | 025 → 026 | 3980 ST [R6],R4 | WRITEBACK → FETCH | F5 / 18 / 00 | - | 0000->0000 | [F5]=18 | -; LED=00 |
| 115 / 1175 | 026 → 026 | 1CF6 LDI R6,246 | FETCH → EXECUTE | F5 / 18 / 00 | - | 0000->0000 | - | -; LED=00 |
| 116 / 1185 | 026 → 026 | 1CF6 LDI R6,246 | EXECUTE → WRITEBACK | 00 / F5 / 00 | - | 0000->0000 | - | -; LED=00 |
| 117 / 1195 | 026 → 027 | 1CF6 LDI R6,246 | WRITEBACK → FETCH | 00 / F5 / 00 | R6: F5->F6 | 0000->0000 | - | -; LED=00 |
| 118 / 1205 | 027 → 027 | E867 IN R4,0x67 | FETCH → EXECUTE | 00 / F6 / 00 | - | 0000->0000 | - | -; LED=00 |
| 119 / 1215 | 027 → 027 | E867 IN R4,0x67 | EXECUTE → WRITEBACK | 00 / 18 / 00 | - | 0000->0000 | - | IN 67=00 ready=1; LED=00 |
| 120 / 1225 | 027 → 028 | E867 IN R4,0x67 | WRITEBACK → FETCH | 00 / 18 / 00 | R4: 18->00 | 0000->0000 | - | -; LED=00 |
| 121 / 1235 | 028 → 028 | 3980 ST [R6],R4 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 122 / 1245 | 028 → 028 | 3980 ST [R6],R4 | EXECUTE → WRITEBACK | F6 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 123 / 1255 | 028 → 029 | 3980 ST [R6],R4 | WRITEBACK → FETCH | F6 / 00 / 00 | - | 0000->0000 | [F6]=00 | -; LED=00 |
| 124 / 1265 | 029 → 029 | 1CF7 LDI R6,247 | FETCH → EXECUTE | F6 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 125 / 1275 | 029 → 029 | 1CF7 LDI R6,247 | EXECUTE → WRITEBACK | 00 / F6 / 00 | - | 0000->0000 | - | -; LED=00 |
| 126 / 1285 | 029 → 02A | 1CF7 LDI R6,247 | WRITEBACK → FETCH | 00 / F6 / 00 | R6: F6->F7 | 0000->0000 | - | -; LED=00 |
| 127 / 1295 | 02A → 02A | E868 IN R4,0x68 | FETCH → EXECUTE | 00 / F7 / 00 | - | 0000->0000 | - | -; LED=00 |
| 128 / 1305 | 02A → 02A | E868 IN R4,0x68 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0000->0000 | - | IN 68=09 ready=1; LED=00 |
| 129 / 1315 | 02A → 02B | E868 IN R4,0x68 | WRITEBACK → FETCH | 00 / 00 / 00 | R4: 00->09 | 0000->0000 | - | -; LED=00 |
| 130 / 1325 | 02B → 02B | 3980 ST [R6],R4 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 131 / 1335 | 02B → 02B | 3980 ST [R6],R4 | EXECUTE → WRITEBACK | F7 / 09 / 00 | - | 0000->0000 | - | -; LED=00 |
| 132 / 1345 | 02B → 02C | 3980 ST [R6],R4 | WRITEBACK → FETCH | F7 / 09 / 00 | - | 0000->0000 | [F7]=09 | -; LED=00 |
| 133 / 1355 | 02C → 02C | 1CF8 LDI R6,248 | FETCH → EXECUTE | F7 / 09 / 00 | - | 0000->0000 | - | -; LED=00 |
| 134 / 1365 | 02C → 02C | 1CF8 LDI R6,248 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 135 / 1375 | 02C → 02D | 1CF8 LDI R6,248 | WRITEBACK → FETCH | 00 / 00 / 00 | R6: F7->F8 | 0000->0000 | - | -; LED=00 |
| 136 / 1385 | 02D → 02D | E869 IN R4,0x69 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 137 / 1395 | 02D → 02D | E869 IN R4,0x69 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0000->0000 | - | IN 69=00 ready=1; LED=00 |
| 138 / 1405 | 02D → 02E | E869 IN R4,0x69 | WRITEBACK → FETCH | 00 / 00 / 00 | R4: 09->00 | 0000->0000 | - | -; LED=00 |
| 139 / 1415 | 02E → 02E | 3980 ST [R6],R4 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 140 / 1425 | 02E → 02E | 3980 ST [R6],R4 | EXECUTE → WRITEBACK | F8 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 141 / 1435 | 02E → 02F | 3980 ST [R6],R4 | WRITEBACK → FETCH | F8 / 00 / 00 | - | 0000->0000 | [F8]=00 | -; LED=00 |
| 142 / 1445 | 02F → 02F | 1CF9 LDI R6,249 | FETCH → EXECUTE | F8 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 143 / 1455 | 02F → 02F | 1CF9 LDI R6,249 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 144 / 1465 | 02F → 030 | 1CF9 LDI R6,249 | WRITEBACK → FETCH | 00 / 00 / 00 | R6: F8->F9 | 0000->0000 | - | -; LED=00 |
| 145 / 1475 | 030 → 030 | E86A IN R4,0x6A | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 146 / 1485 | 030 → 030 | E86A IN R4,0x6A | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0000->0000 | - | IN 6A=02 ready=1; LED=00 |
| 147 / 1495 | 030 → 031 | E86A IN R4,0x6A | WRITEBACK → FETCH | 00 / 00 / 00 | R4: 00->02 | 0000->0000 | - | -; LED=00 |
| 148 / 1505 | 031 → 031 | 3980 ST [R6],R4 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 149 / 1515 | 031 → 031 | 3980 ST [R6],R4 | EXECUTE → WRITEBACK | F9 / 02 / 00 | - | 0000->0000 | - | -; LED=00 |
| 150 / 1525 | 031 → 032 | 3980 ST [R6],R4 | WRITEBACK → FETCH | F9 / 02 / 00 | - | 0000->0000 | [F9]=02 | -; LED=00 |
| 151 / 1535 | 032 → 032 | 1CFA LDI R6,250 | FETCH → EXECUTE | F9 / 02 / 00 | - | 0000->0000 | - | -; LED=00 |
| 152 / 1545 | 032 → 032 | 1CFA LDI R6,250 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 153 / 1555 | 032 → 033 | 1CFA LDI R6,250 | WRITEBACK → FETCH | 00 / 00 / 00 | R6: F9->FA | 0000->0000 | - | -; LED=00 |
| 154 / 1565 | 033 → 033 | E860 IN R4,0x60 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 155 / 1575 | 033 → 033 | E860 IN R4,0x60 | EXECUTE → WRITEBACK | 00 / 02 / 00 | - | 0000->0000 | - | IN 60=03 ready=1; LED=00 |
| 156 / 1585 | 033 → 034 | E860 IN R4,0x60 | WRITEBACK → FETCH | 00 / 02 / 00 | R4: 02->03 | 0000->0000 | - | -; LED=00 |
| 157 / 1595 | 034 → 034 | 3980 ST [R6],R4 | FETCH → EXECUTE | 00 / 03 / 00 | - | 0000->0000 | - | -; LED=00 |
| 158 / 1605 | 034 → 034 | 3980 ST [R6],R4 | EXECUTE → WRITEBACK | FA / 03 / 00 | - | 0000->0000 | - | -; LED=00 |
| 159 / 1615 | 034 → 035 | 3980 ST [R6],R4 | WRITEBACK → FETCH | FA / 03 / 00 | - | 0000->0000 | [FA]=03 | -; LED=00 |
| 160 / 1625 | 035 → 035 | 1203 LDI R1,3 | FETCH → EXECUTE | FA / 03 / 00 | - | 0000->0000 | - | -; LED=00 |
| 161 / 1635 | 035 → 035 | 1203 LDI R1,3 | EXECUTE → WRITEBACK | 02 / 02 / 00 | - | 0000->0000 | - | -; LED=00 |
| 162 / 1645 | 035 → 036 | 1203 LDI R1,3 | WRITEBACK → FETCH | 02 / 02 / 00 | R1: 00->03 | 0000->0000 | - | -; LED=00 |
| 163 / 1655 | 036 → 036 | E352 OUT 0x52,R1 | FETCH → EXECUTE | 02 / 02 / 00 | - | 0000->0000 | - | -; LED=00 |
| 164 / 1665 | 036 → 036 | E352 OUT 0x52,R1 | EXECUTE → WRITEBACK | 00 / 03 / 00 | - | 0000->0000 | - | OUT 52=03 ready=1; LED=00 |
| 165 / 1675 | 036 → 037 | E352 OUT 0x52,R1 | WRITEBACK → FETCH | 00 / 03 / 00 | - | 0000->0000 | - | -; LED=00 |
| 166 / 1685 | 037 → 037 | 1400 LDI R2,0 | FETCH → EXECUTE | 00 / 03 / 00 | - | 0000->0000 | - | -; LED=00 |
| 167 / 1695 | 037 → 037 | 1400 LDI R2,0 | EXECUTE → WRITEBACK | 02 / 02 / 00 | - | 0000->0000 | - | -; LED=00 |
| 168 / 1705 | 037 → 038 | 1400 LDI R2,0 | WRITEBACK → FETCH | 02 / 02 / 00 | R2: 00->00 | 0000->0000 | - | -; LED=00 |
| 169 / 1715 | 038 → 038 | E553 OUT 0x53,R2 | FETCH → EXECUTE | 02 / 02 / 00 | - | 0000->0000 | - | -; LED=00 |
| 170 / 1725 | 038 → 038 | E553 OUT 0x53,R2 | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0000->0000 | - | OUT 53=00 ready=1; LED=00 |
| 171 / 1735 | 038 → 039 | E553 OUT 0x53,R2 | WRITEBACK → FETCH | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 172 / 1745 | 039 → 039 | 1601 LDI R3,1 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 173 / 1755 | 039 → 039 | 1601 LDI R3,1 | EXECUTE → WRITEBACK | 02 / 02 / 00 | - | 0000->0000 | - | -; LED=00 |
| 174 / 1765 | 039 → 03A | 1601 LDI R3,1 | WRITEBACK → FETCH | 02 / 02 / 00 | R3: 00->01 | 0000->0000 | - | -; LED=00 |
| 175 / 1775 | 03A → 03A | E75A OUT 0x5A,R3 | FETCH → EXECUTE | 02 / 02 / 00 | - | 0000->0000 | - | -; LED=00 |
| 176 / 1785 | 03A → 03A | E75A OUT 0x5A,R3 | EXECUTE → WRITEBACK | 00 / 01 / 00 | - | 0000->0000 | - | OUT 5A=01 ready=1; LED=00 |
| 177 / 1795 | 03A → 03B | E75A OUT 0x5A,R3 | WRITEBACK → FETCH | 00 / 01 / 00 | - | 0000->0000 | - | -; LED=00 |
| 178 / 1805 | 03B → 03B | E75C OUT 0x5C,R3 | FETCH → EXECUTE | 00 / 01 / 00 | - | 0000->0000 | - | -; LED=00 |
| 179 / 1815 | 03B → 03B | E75C OUT 0x5C,R3 | EXECUTE → WRITEBACK | 00 / 01 / 00 | - | 0000->0000 | - | OUT 5C=01 ready=1; LED=00 |
| 180 / 1825 | 03B → 03C | E75C OUT 0x5C,R3 | WRITEBACK → FETCH | 00 / 01 / 00 | - | 0000->0000 | - | -; LED=00 |
| 181 / 1835 | 03C → 03C | E858 IN R4,0x58 | FETCH → EXECUTE | 00 / 01 / 00 | - | 0000->0000 | - | -; LED=00 |
| 182 / 1845 | 03C → 03C | E858 IN R4,0x58 | EXECUTE → WRITEBACK | 03 / 01 / 00 | - | 0000->0000 | - | IN 58=00 ready=1; LED=00 |
| 183 / 1855 | 03C → 03D | E858 IN R4,0x58 | WRITEBACK → FETCH | 03 / 01 / 00 | R4: 03->00 | 0000->0000 | - | -; LED=00 |
| 184 / 1865 | 03D → 03D | 1A10 LDI R5,16 | FETCH → EXECUTE | 03 / 01 / 00 | - | 0000->0000 | - | -; LED=00 |
| 185 / 1875 | 03D → 03D | 1A10 LDI R5,16 | EXECUTE → WRITEBACK | 02 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 186 / 1885 | 03D → 03E | 1A10 LDI R5,16 | WRITEBACK → FETCH | 02 / 00 / 00 | R5: 00->10 | 0000->0000 | - | -; LED=00 |
| 187 / 1895 | 03E → 03E | 6D28 AND R6,R4,R5 | FETCH → EXECUTE | 02 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 188 / 1905 | 03E → 03E | 6D28 AND R6,R4,R5 | EXECUTE → WRITEBACK | 00 / 10 / 00 | - | 0000->0000 | - | -; LED=00 |
| 189 / 1915 | 03E → 03F | 6D28 AND R6,R4,R5 | WRITEBACK → FETCH | 00 / 10 / 00 | R6: FA->00 | 0000->1000 | - | -; LED=00 |
| 190 / 1925 | 03F → 03F | D03C BEQ 0x03C | FETCH → EXECUTE | 00 / 10 / 00 | - | 1000->1000 | - | -; LED=00 |
| 191 / 1935 | 03F → 03F | D03C BEQ 0x03C | EXECUTE → WRITEBACK | 02 / 00 / 00 | - | 1000->1000 | - | -; LED=00 |
| 192 / 1945 | 03F → 03C | D03C BEQ 0x03C | WRITEBACK → FETCH | 02 / 00 / 00 | - | 1000->1000 | - | -; LED=00 |
| 193 / 1955 | 03C → 03C | E858 IN R4,0x58 | FETCH → EXECUTE | 02 / 00 / 00 | - | 1000->1000 | - | -; LED=00 |
| 194 / 1965 | 03C → 03C | E858 IN R4,0x58 | EXECUTE → WRITEBACK | 03 / 01 / 00 | - | 1000->1000 | - | IN 58=11 ready=1; LED=00 |
| 195 / 1975 | 03C → 03D | E858 IN R4,0x58 | WRITEBACK → FETCH | 03 / 01 / 00 | R4: 00->11 | 1000->1000 | - | -; LED=00 |
| 196 / 1985 | 03D → 03D | 1A10 LDI R5,16 | FETCH → EXECUTE | 03 / 01 / 00 | - | 1000->1000 | - | -; LED=00 |
| 197 / 1995 | 03D → 03D | 1A10 LDI R5,16 | EXECUTE → WRITEBACK | 02 / 00 / 00 | - | 1000->1000 | - | -; LED=00 |
| 198 / 2005 | 03D → 03E | 1A10 LDI R5,16 | WRITEBACK → FETCH | 02 / 00 / 00 | R5: 10->10 | 1000->1000 | - | -; LED=00 |
| 199 / 2015 | 03E → 03E | 6D28 AND R6,R4,R5 | FETCH → EXECUTE | 02 / 00 / 00 | - | 1000->1000 | - | -; LED=00 |
| 200 / 2025 | 03E → 03E | 6D28 AND R6,R4,R5 | EXECUTE → WRITEBACK | 11 / 10 / 10 | - | 1000->1000 | - | -; LED=00 |
| 201 / 2035 | 03E → 03F | 6D28 AND R6,R4,R5 | WRITEBACK → FETCH | 11 / 10 / 10 | R6: 00->10 | 1000->0000 | - | -; LED=00 |
| 202 / 2045 | 03F → 03F | D03C BEQ 0x03C | FETCH → EXECUTE | 11 / 10 / 10 | - | 0000->0000 | - | -; LED=00 |
| 203 / 2055 | 03F → 03F | D03C BEQ 0x03C | EXECUTE → WRITEBACK | 02 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 204 / 2065 | 03F → 040 | D03C BEQ 0x03C | WRITEBACK → FETCH | 02 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 205 / 2075 | 040 → 040 | 1EA5 LDI R7,165 | FETCH → EXECUTE | 02 / 00 / 00 | - | 0000->0000 | - | -; LED=00 |
| 206 / 2085 | 040 → 040 | 1EA5 LDI R7,165 | EXECUTE → WRITEBACK | 00 / 11 / 00 | - | 0000->0000 | - | -; LED=00 |
| 207 / 2095 | 040 → 041 | 1EA5 LDI R7,165 | WRITEBACK → FETCH | 00 / 11 / 00 | R7: 00->A5 | 0000->0000 | - | -; LED=00 |
| 208 / 2105 | 041 → 041 | EF02 OUT 0x02,R7 | FETCH → EXECUTE | 00 / 11 / 00 | - | 0000->0000 | - | -; LED=00 |
| 209 / 2115 | 041 → 041 | EF02 OUT 0x02,R7 | EXECUTE → WRITEBACK | 11 / A5 / 00 | - | 0000->0000 | - | OUT 02=A5 ready=1; LED=A5 |
| 210 / 2125 | 041 → 042 | EF02 OUT 0x02,R7 | WRITEBACK → FETCH | 11 / A5 / 00 | - | 0000->0000 | - | -; LED=A5 |
| 211 / 2135 | 042 → 042 | 1001 LDI R0,1 | FETCH → EXECUTE | 11 / A5 / 00 | - | 0000->0000 | - | -; LED=A5 |
| 212 / 2145 | 042 → 042 | 1001 LDI R0,1 | EXECUTE → WRITEBACK | 02 / 02 / 00 | - | 0000->0000 | - | -; LED=A5 |
| 213 / 2155 | 042 → 043 | 1001 LDI R0,1 | WRITEBACK → FETCH | 02 / 02 / 00 | R0: 02->01 | 0000->0000 | - | -; LED=A5 |
| 214 / 2165 | 043 → 043 | E159 OUT 0x59,R0 | FETCH → EXECUTE | 01 / 01 / 00 | - | 0000->0000 | - | -; LED=A5 |
| 215 / 2175 | 043 → 043 | E159 OUT 0x59,R0 | EXECUTE → WRITEBACK | 10 / 01 / 00 | - | 0000->0000 | - | OUT 59=01 ready=1; LED=A5 |
| 216 / 2185 | 043 → 044 | E159 OUT 0x59,R0 | WRITEBACK → FETCH | 10 / 01 / 00 | - | 0000->0000 | - | -; LED=A5 |
| 217 / 2195 | 044 → 044 | 1000 LDI R0,0 | FETCH → EXECUTE | 10 / 01 / 00 | - | 0000->0000 | - | -; LED=A5 |
| 218 / 2205 | 044 → 044 | 1000 LDI R0,0 | EXECUTE → WRITEBACK | 01 / 01 / 00 | - | 0000->0000 | - | -; LED=A5 |
| 219 / 2215 | 044 → 045 | 1000 LDI R0,0 | WRITEBACK → FETCH | 01 / 01 / 00 | R0: 01->00 | 0000->0000 | - | -; LED=A5 |
| 220 / 2225 | 045 → 045 | E160 OUT 0x60,R0 | FETCH → EXECUTE | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=A5 |
| 221 / 2235 | 045 → 045 | E160 OUT 0x60,R0 | EXECUTE → WRITEBACK | 10 / 00 / 00 | - | 0000->0000 | - | OUT 60=00 ready=1; LED=A5 |
| 222 / 2245 | 045 → 046 | E160 OUT 0x60,R0 | WRITEBACK → FETCH | 10 / 00 / 00 | - | 0000->0000 | - | -; LED=A5 |
| 223 / 2255 | 046 → 046 | F000 HLT | FETCH → EXECUTE | 10 / 00 / 00 | - | 0000->0000 | - | -; LED=A5 |
| 224 / 2265 | 046 → 046 | F000 HLT | EXECUTE → WRITEBACK | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=A5 |
| 225 / 2275 | 046 → 046 | F000 HLT | WRITEBACK → HALTED | 00 / 00 / 00 | - | 0000->0000 | - | -; LED=A5 |
