; Original specification Appendix B.4, unchanged non-halting polling loop.
WAIT: IN R1, 0x22
LDI R2, 0x02
AND R3, R1, R2
BEQ WAIT
IN R4, 0x21
OUT 0x20, R4
JMP WAIT
