# Artix-7 bring-up: Digilent Basys 3

**Status:** The LED-only wrapper passed Icarus simulation using the synthesis ROM-loading path. Yosys `synth_xilinx -family xc7` and `check -assert` also passed for this top, without place and route. Vivado implementation, timing closure, bitstream generation, JTAG programming and physical observations are still pending. The existing [generic Yosys evidence](SYNTHESIS.md) does not establish Basys 3 utilization or timing.

## Target and scope

Use this recipe only for a **Digilent Basys 3** with an **XC7A35T-1CPG236C** (Vivado part **`xc7a35tcpg236-1`**). Verify the board model and revision before using the constraints. See the [Digilent board specifications](https://digilent.com/shop/basys-3-artix-7-fpga-trainer-board-recommended-for-introductory-users/), [Digilent master XDC](https://github.com/Digilent/digilent-xdc/blob/master/Basys-3-Master.xdc) and [AMD Vivado programming guide (UG908)](https://docs.amd.com/r/en-US/ug908-vivado-programming-debugging).

| Signal | Board connection | Package pin(s) |
| --- | --- | --- |
| `clk` | 100 MHz oscillator; a 10 ns design constraint | W5 |
| `btnC` | Active-high center button into a two-flop reset synchronizer | U18 |
| `led[7:0]` | Processor's LED byte, from LD7 to LD0 | V14, U14, U15, W18, V19, U19, E19, U16 |
| `led[8]` | HALT indicator, LD8 | V13 |

The [board wrapper](../fpga/basys3/dsd8_basys3_smoke.v) instantiates the original extended DSD-8 system and binds the existing padded `sim/interrupt_smoke.hex` program image. The XDC applies 3.3 V LVCMOS to the listed pins. Switch inputs are tied low, and UART, seven-segment and PWM outputs are not routed out in this smoke build. Vivado can optimize unobserved logic, so the bitstream and any utilization report are only for this LED-only top. The core, ISA and ROM read latency are unchanged.

## 1. Run the preflight simulation

From the repository root, create `build/basys3` if it does not exist. With Icarus on `PATH`, run the following in a shell that expands `*.v` (for example, Bash):

```sh
mkdir -p build/basys3
iverilog -g2012 -DSYNTHESIS -s tb_basys3_smoke -o build/basys3/smoke.vvp rtl/*.v fpga/basys3/*.v
vvp build/basys3/smoke.vvp
```

The [bench](../fpga/basys3/tb_basys3_smoke.v) checks startup, a button reset, and both executions ending with stable HALT and `0xA5`. This is a simulation of the wrapper, not a programmed board test.

## 2. Implement and review in Vivado

1. Install AMD Vivado with 7-series device support and Digilent cable drivers. Use a fresh checkout (or remove any previous `build/basys3/routed.dcp` and reports before this run). From the repository root, run:

   ```sh
   vivado -mode batch -source fpga/basys3/implement.tcl -log build/basys3/vivado.log -journal build/basys3/vivado.jou
   ```

2. Check the exit status and log. The [implementation script](../fpga/basys3/implement.tcl) checks the 512-word image, binds the synthesis ROM path, applies [the Basys 3 XDC](../fpga/basys3/basys3_smoke.xdc), and runs synthesis, placement and routing. Inspect `route-status.rpt`, `drc.rpt`, `timing.rpt` and `utilization.rpt` in `build/basys3/`. Verify complete routing, no unresolved DRC errors, and no setup/hold failures at the requested clock. Explain unconstrained paths: the pushbutton is asynchronous at its first synchronizer stage, and the onboard LEDs have no external synchronous receiver. Unexpected unconstrained internal paths need investigation.
3. Only after a successful run and report review, open Vivado's Tcl Console in the repository root and generate the volatile programming image:

   ```tcl
   open_checkpoint build/basys3/routed.dcp
   write_bitstream build/basys3/dsd8_basys3_smoke.bit
   ```

## 3. Program over USB-JTAG and record the observation

1. Connect a data-capable micro-USB cable to the Basys 3 USB-JTAG port, configure power and programming mode for your board revision per Digilent's manual, and power on. In Vivado, open **Hardware Manager → Open Target → Auto Connect**.
2. Verify that the detected FPGA is the Artix-7 on the Basys 3. Choose **Program Device**, select `build/basys3/dsd8_basys3_smoke.bit`, and wait for programming to finish. This loads SRAM over JTAG; it does not write the board's configuration flash.
3. Press and hold the center button: the LED byte and HALT indicator should clear. Release it: expect **LD8, LD7, LD5, LD2 and LD0 on** (`HALT=1`, `LD7:LD0=0xA5`), with the other mapped LEDs off. Repeat once. This pattern is the expected result from simulation. Record what actually happens, including a failure or mismatch.
4. Retain the commit, board/part and revision, Vivado version, post-route DRC/timing/utilization reports, bitstream checksum, programming log and a photo or video of the actual LED result. A successful LED smoke test would support only this narrow bring-up; exposing or measuring PWM/UART requires a separate pinout and test plan.
