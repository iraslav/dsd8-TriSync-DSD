; Short baseline image: exercise every data destination and a delayed IN.
LDI R0, 0x2A
LDI R1, 5
LDI R2, 3
ADD R3, R1, R2
SUB R4, R3, R2
ST [R0], R4
LD R5, [R0]
CMP R5, R1
BEQ send
HLT                 ; wrong path sentinel
send: OUT 0x40, R5
IN R6, 0x40
JMP show
HLT                 ; wrong path sentinel
show: OUT 0x02, R6
HLT
