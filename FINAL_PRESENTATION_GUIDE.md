# TrySync DSD-8 Processor — Final Presentation Guide

Use the 14 slides below for a short technical demonstration. The suggested
GTKWave views are prepared, but the GUI still needs to be opened and visually
checked before taking presentation screenshots.

## Slide 1 — TrySync DSD-8 Processor

- **Main points:** Digital System Design project; an 8-bit processor built in
  Verilog; team TrySync.
- **Suggested visual:** Project title and a clean processor block diagram.
- **Simple explanation:** “We designed and verified a small processor that
  executes our DSD-8 instruction set.”
- **Speaker notes:** “This is our TrySync DSD-8 processor project. I will show
  its architecture, programs, simulation results, and current limitations.”

## Slide 2 — Introduction and Objectives

- **Main points:** Build a simple, understandable CPU; implement a datapath,
  control FSM, memory, and I/O; verify behavior with simulations.
- **Suggested visual:** Objectives list beside the CPU/I/O block diagram.
- **Simple explanation:** “The project focuses on how processor blocks work
  together, rather than on a large commercial instruction set.”
- **Speaker notes:** “Our goal was to create a compact processor and use
  repeatable tests to check each part and complete programs.”

## Slide 3 — Processor Architecture

- **Main points:** 8-bit datapath; Harvard organization; 16-bit instructions;
  9-bit PC; 512 × 16 instruction memory; 256 × 8 data memory.
- **Suggested visual:** Architecture diagram from `README.md` or Section 3 of
  `final.md`.
- **Simple explanation:** “Instructions and data use separate memories. The
  CPU connects the program counter, decoder, ALU, registers, and I/O.”
- **Speaker notes:** “The program counter selects an instruction. The control
  unit coordinates the ALU, registers, memory, and peripherals.”

## Slide 4 — Instruction Set and Format

- **Main points:** 16 opcode values; arithmetic, logic, shifts, memory access,
  jumps, conditional branches, I/O, and halt; `MOV`/`NOT` are assembler
  conveniences.
- **Suggested visual:** Instruction-format fields and opcode summary in
  `final.md`.
- **Simple explanation:** “Each instruction is one 16-bit word. Its opcode
  chooses the operation and the remaining bits identify registers or data.”
- **Speaker notes:** “The ISA includes the basic instructions needed to show
  data movement, calculations, branches, and peripheral access.”

## Slide 5 — ALU Design and Operations

- **Main points:** ADD, SUB, AND, OR, XOR, SHL, SHR, and CMP; `Z`, `N`, `C`,
  `V` flags; 8-bit results.
- **Suggested visual:** ALU diagram plus
  `sim/waves/DSD8_Demo_ALU.gtkw`.
- **Simple explanation:** “The ALU performs calculations and updates status
  flags that later branches can test.”
- **Speaker notes:** “The carry flag reports unsigned carry or shift-out, and
  the overflow flag reports signed arithmetic overflow. Compare updates flags
  without writing a result register.”

## Slide 6 — Registers and Memory

- **Main points:** Eight 8-bit registers; two combinational register reads and
  one synchronous write; separate instruction and data memories.
- **Suggested visual:** Register-file and memory organization diagram.
- **Simple explanation:** “Registers hold temporary values. The data memory
  stores bytes separately from the instruction words.”
- **Speaker notes:** “The CPU has R0 through R7. Instructions are fetched from
  instruction memory, while LD and ST access data memory.”

## Slide 7 — Control Unit and FSM

- **Main points:** FETCH, EXECUTE, IO_WAIT, WRITEBACK, HALTED; I/O waits when
  a peripheral is not ready; HLT stops until reset.
- **Suggested visual:** FSM diagram plus
  `sim/waves/DSD8_Demo_CPU_T36.gtkw`.
- **Simple explanation:** “The control unit moves the processor through the
  steps needed to complete each instruction.”
- **Speaker notes:** “Most instructions fetch, execute, and write back. I/O
  can wait for readiness. Halted execution resumes only after reset.”

## Slide 8 — Standard I/O System

- **Main points:** Port-based I/O is separate from data memory; switches
  `0x00`, buttons `0x01`, LEDs `0x02`, seven-segment ports `0x10`/`0x11`, and
  delayed test port `0x40`.
- **Suggested visual:** Port map and the CPU-to-I/O bus connection.
- **Simple explanation:** “IN reads from a port and OUT sends a register value
  to a port.”
- **Speaker notes:** “The I/O-ready handshake lets the CPU wait for the slow
  echo test peripheral. Normal ports respond immediately.”

## Slide 9 — Timer/Event Add-on

- **Main points:** Two 16-bit timers and software-triggered sources; status at
  `0x58`, clear at `0x59`, source at `0x5B`; connected through
  `dsd8_interrupt_top`.
- **Suggested visual:** Timer register map and
  `sim/waves/DSD8_Demo_Timer_Controller.gtkw`.
- **Simple explanation:** “The peripheral sets status flags, and the program
  checks those flags through ordinary I/O instructions.”
- **Speaker notes:** “This is software polling, not automatic hardware
  interrupt handling. The CPU has no interrupt input or automatic vector
  jump. The vector-base field at `0x5A` is stored and read back only.”

## Slide 10 — Simulation and Waveform Evidence

- **Main points:** Existing VCD evidence for ALU, CPU execution, timer
  behavior, and CPU/add-on integration; curated GTKWave save files select
  useful signals.
- **Suggested visual:** After manual GTKWave inspection, capture the ALU,
  T36, timer-controller, and polling-integration views.
- **Simple explanation:** “Waveforms show how signals change over simulation
  time, including the timer flag and the CPU’s I/O requests.”
- **Speaker notes:** “The VCD headers and transitions were checked
  programmatically. We still need to open GTKWave and visually confirm the
  final signal layout before presenting screenshots.”

## Slide 11 — Testing Methodology

- **Main points:** 12 module/integration testbenches; 40 baseline golden-trace
  cases; additional assembly/reference/DUT pipeline checks; RTL syntax lint.
- **Suggested visual:** Flow diagram: assemble/reference → Icarus simulation
  → trace comparison → summary.
- **Simple explanation:** “Tests check individual modules and then compare
  complete CPU programs against expected traces.”
- **Speaker notes:** “The runner reports each result and fails the overall run
  if a test fails or is blocked. Lint is reported separately from test cases.”

## Slide 12 — Testing Results

- **Main points:** 52 unique regression cases passed; zero failed and zero
  blocked; two additional sample pipelines passed but duplicate T36/T37;
  `make lint` passed.
- **Suggested visual:** Actual `make all` summary output, with the duplicate
  sample note.
- **Simple explanation:** “All included tests passed. The two samples are
  useful pipeline checks, but they are not counted twice because they match
  baseline cases.”
- **Speaker notes:** “The unique count is 12 plus 40, which is 52. Both sample
  programs also passed assembly, reference simulation, and RTL trace
  comparison, and their images and traces match T36 and T37.”

## Slide 13 — Limitations and Future Improvements

- **Main points:** No hardware interrupt entry or vectoring; `0x5A` vector
  base is unused by the CPU; no synthesis, FPGA, physical-board, or formal
  verification; GUI waveform review remains.
- **Suggested visual:** “Implemented” versus “Future work” two-column list.
- **Simple explanation:** “Simulation evidence is strong for the included
  cases, but it does not prove FPGA or physical-hardware operation.”
- **Speaker notes:** “Future work could add more timer boundary tests, direct
  top-level tests, waveform screenshots, synthesis, and board validation.”

## Slide 14 — Conclusion

- **Main points:** Small working processor; verified datapath/control and
  example programs; documented polling add-on; clear follow-up items.
- **Suggested visual:** Full architecture diagram with a short results
  summary.
- **Simple explanation:** “The project demonstrates a complete simulated
  processor system and its verified capabilities.”
- **Speaker notes:** “We have a passing regression and an honest description
  of what is and is not implemented. Our next step is to finish manual
  waveform review and prepare the demonstration.”

## Recommended waveform launch commands

Run these from the project root in PowerShell. GTKWave GUI inspection and
screenshots are still to be completed.

```powershell
& ".\tools\iverilog\app\gtkwave\bin\gtkwave.exe" ".\sim\waves\tb_alu.vcd" ".\sim\waves\DSD8_Demo_ALU.gtkw"
& ".\tools\iverilog\app\gtkwave\bin\gtkwave.exe" ".\sim\waves\T36.vcd" ".\sim\waves\DSD8_Demo_CPU_T36.gtkw"
& ".\tools\iverilog\app\gtkwave\bin\gtkwave.exe" ".\sim\waves\GTKwave_interrupt_controller.vcd" ".\sim\waves\DSD8_Demo_Timer_Controller.gtkw"
& ".\tools\iverilog\app\gtkwave\bin\gtkwave.exe" ".\sim\waves\GTKwave.vcd" ".\sim\waves\DSD8_Demo_Polling_Integration.gtkw"
```

See [TESTING_REPORT.md](./TESTING_REPORT.md) for the full execution record and
manual waveform-review checklist.
