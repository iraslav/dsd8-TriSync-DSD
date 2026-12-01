; End-to-end smoke test for dsd8_interrupt_top.
; Configures both PWM channels while Timer A raises an IRQ; the CPU polls,
; updates LEDs, clears the flag, and halts.

LDI R0, 0x10
OUT 0x61, R0
LDI R0, 6
OUT 0x63, R0
LDI R0, 0
OUT 0x62, R0
OUT 0x64, R0
LDI R0, 1
OUT 0x65, R0

LDI R0, 0x18
OUT 0x66, R0
LDI R0, 9
OUT 0x68, R0
LDI R0, 0
OUT 0x67, R0
OUT 0x69, R0
LDI R0, 2
OUT 0x6A, R0
LDI R6, 3
OUT 0x60, R6

; Read the programmed PWM settings back and preserve them in data memory F0-FA.
LDI R6, 0xF0
IN R4, 0x61
ST [R6], R4
LDI R6, 0xF1
IN R4, 0x62
ST [R6], R4
LDI R6, 0xF2
IN R4, 0x63
ST [R6], R4
LDI R6, 0xF3
IN R4, 0x64
ST [R6], R4
LDI R6, 0xF4
IN R4, 0x65
ST [R6], R4
LDI R6, 0xF5
IN R4, 0x66
ST [R6], R4
LDI R6, 0xF6
IN R4, 0x67
ST [R6], R4
LDI R6, 0xF7
IN R4, 0x68
ST [R6], R4
LDI R6, 0xF8
IN R4, 0x69
ST [R6], R4
LDI R6, 0xF9
IN R4, 0x6A
ST [R6], R4
LDI R6, 0xFA
IN R4, 0x60
ST [R6], R4

LDI R1, 3
OUT 0x52, R1
LDI R2, 0
OUT 0x53, R2
LDI R3, 1
OUT 0x5A, R3
OUT 0x5C, R3

WAIT:
IN R4, 0x58
LDI R5, 0x10
AND R6, R4, R5
BEQ WAIT

LDI R7, 0xA5
OUT 0x02, R7
LDI R0, 1
OUT 0x59, R0
LDI R0, 0
OUT 0x60, R0
HLT
