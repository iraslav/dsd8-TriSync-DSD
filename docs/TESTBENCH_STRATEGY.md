# Testbench strategy and evidence boundaries

The retained current snapshot records **22 self-checking unit/integration benches + 40 repository trace comparisons = 62 unique baseline cases**, with no FAIL/BLOCKED and syntax PASS. Forty public bounded contract executions and 46 post-synthesis executions are separate overlapping layers. Two sample pipelines duplicate T36/T37. Source: [current console](evidence/spec/command-1.log), [manifest](evidence/spec/current.json).

## Unit tests: isolate a contract

Directed tests reset each block, drive boundary/hold/update cases and compare actual outputs with explicit expectations. PC checks include hold, load and 1FF wrap. RF checks include writable R0 and old-before-edge/new-after-update behavior. RAM checks all 256 bytes and reset/write/readback. Decoder tests verify overlapping field slices. Control tests exercise opcode enables, I/O waits and all eight predicates across sixteen flag values. See the [bench catalog](../tb/README.md).

The ALU uses an independent arithmetic/flag model: 200 directed corner combinations plus 12,000 constrained-random trials. Unknown stimulus is fatal. Every opcode bin must be nonzero and their sum exactly 12,000. Operand boundary bins do not alone prove all pairs; the directed 5×5×8 cross-product supplies those selected combinations. [Actual counts](evidence/spec/unit-tb_alu_random.log).

## Integration tests: check the connected design

`tb_cpu_handshake` deliberately changes an accepted A6 response to idle DE before writeback, exposing delayed sampling. `tb_dsd8_top` runs actual ROM/CPU/bus and checks RAM2A, LED05 and halted quiescence. Extended smoke checks all eleven PWM readbacks, autonomous outputs, polled events, clearing, LEDA5 and final disable. `tb_standard_optional` checks decode isolation and standard timer/echo coexistence.

UART unit/standard/system tests are complementary: all 256 TX byte values and RX loopback; bus status/read-clear/overrun/busy-write behavior; actual serial Hi! through the CPU. TX frames are independently decoded from the wire. The non-halting echo loop succeeds only after three correct frames and required state checks; watchdog expiry is failure. [Actual serial log](evidence/spec/tb_uart_echo.log).

## Public bounded conformance

T01–T40 retain original stored traces. C01–C40 generate stronger public programs and expected traces using unchanged course tools, then compare all retirement fields, all 256 RAM bytes and output side effects. `contracts.zip` retains source, image, expected/actual traces and logs. C40 adapts accepted external status/input to the instruction model while independently testing genuine serial wires. C26's self-loop interpretation remains partial. [Full report](CONFORMANCE_REPORT.md).

## Measurement and synthesized behavior

VCD readers distinguish values before an edge from settled updates. CPI includes active execution/stalls/HLT and excludes reset/drain. PWM measurements count actual high/low/both-off output clocks, not just programmed duty. Forty CPU traces and six benches run mapped generic netlists, exposing synthesis-specific failures such as the zero-ROM defect. [Synthesis evidence](SYNTHESIS.md).

## Failure handling and limits

Compilation failures, missing verdicts/goldens, mismatches and timeouts are not accepted as passes. New benches use fatal assertions and reset/stimulus away from sampling edges. Retained negative controls show sensitivity to relevant old defects; they are not current failures.

Unverified scope includes exhaustive operand/sequence coverage, arbitrary asynchronous timing, unbounded wait liveness, physical metastability/baud tolerance, vendor FPGA mapping/timing/power, board operation and private stimulus. No imported peer bench substitutes for signed reciprocal review. Passing snapshots establish their bounded contracts, not universal correctness.
