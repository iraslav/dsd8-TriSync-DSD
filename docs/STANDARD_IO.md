# Standard I/O implementation and verification

The binding contract is specification §§7.1–7.3, R19–R21, p21–22. The original starter `86b8c02:rtl/io_bus.v` allowed changes to the peripheral-facing interface and proposed forwarding UART/timer/echo to `sim/peripherals.v`. That supplied model is simulation-only, has permanently empty RX, and is not instantiated by the previous implementation. It is preserved unchanged as reference material.

The current bus instead implements the complete register map in synthesizable RTL. `uart.v` is a real 8N1 serial transmitter/receiver, not a scripted receive queue. `dsd8_uart_top.v` connects physical serial signals while preserving all original `dsd8_top` pins and the frozen CPU interface. The fixed original top has no UART pins; its RX is explicitly idle. Consequently a real received character must be demonstrated through the serial-capable wrapper. Instructor confirmation of the desired baseline board connection remains open; no physical board is claimed.

| Port | Access | As-built contract | Direct check |
| --- | --- | --- | --- |
| 00 | R | Eight switches | A5 read in standard and public C31 |
| 01 | R | Five already-debounced buttons, upper three bits zero | 1B read; no extra debounce |
| 02 | W | Eight-bit latched LED output | 5B; continuous 12 then34 accepted without request gap |
| 10 | W | Eight-bit hexadecimal display value | All16 glyphs; byte shown as00HH |
| 11 | W | Bit n enables digit n; zero blanks all | All16 masks and four scan slots |
| 20 | W | Start one byte if TX idle; busy writes ignored without stalling bus | Busy overwrite attempt; independent serial frame decoding |
| 21 | R | Received mailbox byte; accepting read clears valid; empty reads00 | Serial receive69, status02, read69, status00 |
| 22 | R | bit0 TX busy;bit1 RX valid;others zero | Status00→01→00 and00→02→00 |
| 30 | R | Low eight bits of free-running enabled counter | Counting,disabled retention,256-clock wrap |
| 31 | W | bit0 enable;bit1 clear;clear wins count increment | Enable+clear,disable,clear while disabled |
| 40 | R/W | Last accepted byte; pseudo-random0–7 pre-ack wait edges | 512 accepted echo transfers,all eight bins |
| Others / wrong access direction | — | Reads00,writes discarded,no indefinite waits | All256 addresses read; unmapped output ignored |

## Edge semantics and design choices

An access completes only at a rising edge with request and ready. Slow-echo delay is selected at request start from an eight-bit nonzero LFSR. Zero accepts immediately; otherwise the request waits exactly the selected1–7 edges. The data write occurs only on the accepting edge. The next transfer may keep request asserted. The slow state is isolated to port40 and cannot block LEDs, UART, standard timer, or optional ports. The CPU's existing `io_sample` retains the acknowledged byte until WRITEBACK.

The PDF does not specify display segment order, polarity or scan frequency. This implementation documents **active-low abcdefg**, active-low one-hot digit selects, low nibble on digit0, high nibble on digit1 and zero on enabled digits2/3. `DISPLAY_DIV_BITS` controls scanning; a board integrator must select it for an actual clock. Reset clears the value and enables, leaving every digit blank.

`UART_CLKS_PER_BIT`/`CLKS_PER_BIT` defines baud division (minimum4). RX passes through two synchronizer registers, validates the start center and samples eight LSB-first bits and a stop bit. Invalid stop frames are discarded. There is one receive mailbox: unread bytes survive overrun; a simultaneous consume/new valid frame retains the new byte. The PDF leaves framing, overruns and baud unspecified; these are explicit engineering decisions, not added grading requirements. This is verified digital RTL; oscillator tolerance, metastability MTBF and a physical serial adapter are not characterized.

The standard counter at30/31 is separate from the optional two16-bit event counters at50–5F. Optional PWM remains at60–6A and does not change CPU timing/ISA. `tb_standard_optional` obtains standard count26, reads optional event14 then00, drives LED A5 and observes eight PWM rising edges without overlap. The original integrated smoke still completes in225 active clocks with LED A5.

## Reproduction and authentic evidence

```powershell
python scripts/run_wave.py tb_standard_io --no-view
python scripts/run_wave.py tb_uart --no-view
python scripts/run_wave.py tb_uart_echo --no-view
python scripts/run_wave.py tb_standard_optional --no-view
python scripts/run_spec_contracts.py
python scripts/build_spec_evidence.py
python scripts/build_spec_evidence.py --check
```

- [Standard I/O transaction view](evidence/spec/standard-io.svg) and [original VCD](evidence/spec/tb_standard_io.vcd.gz).
- [Actual UART polling/echo view](evidence/spec/uart-echo.svg), [original VCD](evidence/spec/tb_uart_echo.vcd.gz), [console](evidence/spec/tb_uart_echo.log).
- [Standard/optional coexistence view](evidence/spec/coexistence.svg), [VCD](evidence/spec/tb_standard_optional.vcd.gz).
- [Current delayed CPU transfer](evidence/spec/current-transfer.svg), [VCD](evidence/spec/tb_dsd8_top_walkthrough.vcd.gz).
- [Current source hashes, tests, six profiles and PWM measurements](evidence/spec/current.json).
- [Public contract conformance report](CONFORMANCE_REPORT.md); every expected/actual trace and source is archived, with separate output checks.

Original 3-Dec captures, five GTKWave images and the earlier45-netlist-check history remain genuine historical evidence. Their old echo times/CPI are not current: the corrected walkthrough uses45clocks/14retirements/3stalls (CPI3.214286); local T34 uses15/4/3 (3.750). Other original four profiles and the exact LDI/ADD and three-iteration loop are unchanged in cycle counts.
