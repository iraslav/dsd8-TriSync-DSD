; Verified CMP/BNE loop: count three items and accumulate their sum.
; R0 remains the reset value 00; the terminal values are R1=00 and R2=03.
LDI R1, 3
LDI R2, 0
LDI R3, 1
LOOP: ADD R2, R2, R3
SUB R1, R1, R3
CMP R1, R0
BNE LOOP
HLT
