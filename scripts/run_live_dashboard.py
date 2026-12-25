#!/usr/bin/env python3
"""Compile and stream a fresh DSD-8 RTL execution for the local dashboard."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import time

from run_wave import ROOT, tool
from vcd import VCD
from windows_path import repository_path

sys.path.insert(0, str(ROOT))
from tools import dsd8asm as assembler


PROGRAMS = {
    "ldi_add": (Path("sim/ldi_add.hex"), False),
    "compare_loop": (Path("sim/compare_loop.hex"), False),
    "walkthrough": (Path("sim/walkthrough.hex"), False),
    "interrupt_smoke": (Path("sim/interrupt_smoke.hex"), True),
}
STATE_NAMES = ("FETCH", "EXECUTE", "IO_WAIT", "WRITEBACK", "HALTED")
PACE_SECONDS = {"fast": 0.015, "normal": 0.045, "slow": 0.1}
WAVE_SIGNALS = (
    "clk", "rst_n", "leds", "halted", "cpu_pc", "cpu_next_pc", "cpu_ir",
    "cpu_state", "cpu_retire", "cpu_rf_we", "cpu_rf_addr", "cpu_rf_data",
    "cpu_flags", "cpu_registers", "cpu_a", "cpu_b", "cpu_alu", "cpu_wb_sel",
    "cpu_mem_we", "cpu_mem_addr", "cpu_mem_data", "cpu_io_rd", "cpu_io_wr",
    "cpu_io_ready", "cpu_io_port", "cpu_io_wdata", "cpu_io_rdata",
    "pwm_outputs",
)
WAVE_DETAIL_SUFFIXES = (
    ".u_cpu.pc_reg", ".u_cpu.instr_reg", ".u_cpu.retire",
    ".u_cpu.flags_out", ".u_cpu.rf_we_w", ".u_cpu.rf_wd_w",
    ".u_cpu.alu_result", ".u_cpu.u_ctrl.state", ".phase_count",
    ".deadtime_count",
)


def emit(event):
    print(json.dumps(event, separators=(",", ":")), flush=True)


def write_wave_layout(vcd_path, layout_path):
    signals = VCD(vcd_path, header_only=True).signals
    top = [f"tb_dashboard_live.{name}" for name in WAVE_SIGNALS]
    details = sorted(
        name for name in signals
        if any(name.endswith(suffix) for suffix in WAVE_DETAIL_SUFFIXES)
    )
    paths = list(dict.fromkeys(name for name in (*top, *details) if name in signals))
    if not paths:
        raise ValueError(f"No dashboard signals found in waveform: {vcd_path}")
    rows = ["[size] 1500 900", "[timestart] 0", "@22"]
    rows.extend(path + signals[path][2] for path in paths)
    layout_path.write_text("\n".join(rows) + "\n", encoding="utf-8")


def live_row(line, previous_flags, previous_registers, listing):
    fields = line.rstrip().split("|")
    if len(fields) != 29 or fields[0] != "LIVE":
        raise ValueError(f"Unexpected simulator record with {len(fields)} fields")
    (
        _, cycle, ns, pc, next_pc, ir, state, state_after, retire, rf_we,
        rf_addr, rf_data, flags, registers, a, b, alu, wb_sel, leds, mem_we,
        mem_addr, mem_data, io_rd, io_wr, io_ready, io_port, io_wdata,
        io_rdata, pwm,
    ) = fields
    state_id = int(state)
    state_after_id = int(state_after)
    if state_id >= len(STATE_NAMES) or state_after_id >= len(STATE_NAMES):
        raise ValueError("Simulator emitted an unknown CPU state")
    pc_value = int(pc, 16)
    if pc_value >= len(listing) or listing[pc_value][1] != int(ir, 16):
        raise ValueError(f"RTL fetch does not match the assembled instruction at PC {pc}")

    packed = int(registers, 16)
    register_values = [(packed >> (8 * (7 - i))) & 0xFF for i in range(8)]
    flag_value = int(flags, 16)
    changed = "-"
    if int(retire) and int(rf_we):
        address = int(rf_addr)
        changed = f"R{address}: {previous_registers[address]:02X}->{register_values[address]:02X}"
    memory = "-"
    if int(retire) and int(mem_we):
        memory = f"[{int(mem_addr, 16):02X}]={int(mem_data, 16):02X}"
    output = "-"
    if int(io_rd) or int(io_wr):
        direction = "IN" if int(io_rd) else "OUT"
        data = io_rdata if int(io_rd) else io_wdata
        output = f"{direction} {int(io_port, 16):02X}={int(data, 16):02X} ready={int(io_ready)}"
    return {
        "type": "cycle",
        "cycle": int(cycle),
        "ns": float(ns),
        "pc": pc.upper(),
        "next_pc": next_pc.upper(),
        "ir": ir.upper(),
        "rom": ir.upper(),
        "asm": listing[pc_value][2],
        "state": STATE_NAMES[state_id],
        "state_after": STATE_NAMES[state_after_id],
        "retire": int(retire),
        "rf_we": int(rf_we),
        "wb_sel": int(wb_sel),
        "a": a.upper(),
        "b": b.upper(),
        "alu": alu.upper(),
        "register_change": changed,
        "flags": f"{previous_flags:04b}->{flag_value:04b}",
        "memory": memory,
        "output": output,
        "leds": leds.upper(),
        "registers": register_values,
        "pwm": pwm.upper(),
        "io_read": bool(int(io_rd)),
        "io_write": bool(int(io_wr)),
        "io_ready": bool(int(io_ready)),
        "io_port": io_port.upper(),
    }, flag_value, register_values


def execute(program, pace):
    image, extended = PROGRAMS[program]
    source = (ROOT / "sim" / (program + ".asm")).read_bytes()
    try:
        source_text = source.decode("utf-8")
    except UnicodeDecodeError:
        source_text = source.decode("cp1252")
    listing = assembler.assemble(source_text)[2]
    with repository_path(ROOT) as root:
        output = Path("build/dashboard-live")
        (root / output).mkdir(parents=True, exist_ok=True)
        binary = output / (program + ".vvp")
        waveform = output / (program + ".vcd")
        layout = output / (program + ".gtkw")
        waveform.unlink(missing_ok=True)
        layout.unlink(missing_ok=True)
        bench = Path("tb/dashboard_live.v")
        compile_command = [
            tool(root, "iverilog"), "-g2012", "-s", "tb_dashboard_live",
            f"-Ptb_dashboard_live.EXTENDED={int(extended)}", "-o", str(binary),
            str(bench), *map(str, sorted((root / "rtl").glob("*.v"))),
        ]
        emit({"type": "status", "message": f"Compiling {program} with Icarus Verilog"})
        compiled = subprocess.run(
            compile_command, cwd=root, capture_output=True, text=True, timeout=60
        )
        if compiled.returncode:
            raise RuntimeError(compiled.stderr.strip() or compiled.stdout.strip() or
                               "Icarus compilation failed")

        command = [
            tool(root, "vvp"), str(binary), f"+IMAGE={image.as_posix()}",
            f"+VCD={waveform.as_posix()}",
        ]
        emit({"type": "status", "message": "Fresh RTL simulation running"})
        process = subprocess.Popen(
            command, cwd=root, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            text=True, bufsize=1,
        )
        cycles = 0
        previous_flags = 0
        previous_registers = [0] * 8
        done = False
        try:
            for line in process.stdout:
                line = line.strip()
                if line.startswith("LIVE|"):
                    row, previous_flags, previous_registers = live_row(
                        line, previous_flags, previous_registers, listing
                    )
                    emit(row)
                    cycles += 1
                    time.sleep(PACE_SECONDS[pace])
                elif line.startswith("DONE|"):
                    done = True
                elif "LIVE_ERROR|" in line or "FATAL:" in line:
                    raise RuntimeError(line)
            returncode = process.wait(timeout=10)
        except Exception:
            process.terminate()
            process.wait(timeout=5)
            raise
        if returncode or not done or not cycles:
            raise RuntimeError(f"RTL simulation ended unexpectedly (exit {returncode})")
        if not waveform.is_file() or waveform.stat().st_size == 0:
            raise RuntimeError("RTL run completed without producing its VCD waveform")
        write_wave_layout(root / waveform, root / layout)
        emit({
            "type": "complete",
            "cycles": cycles,
            "halted": True,
            "waveform": f"/{(output / (program + '.vcd')).as_posix()}",
            "layout": f"/{(output / (program + '.gtkw')).as_posix()}",
        })


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("program", choices=PROGRAMS)
    parser.add_argument("--pace", choices=PACE_SECONDS, default="normal")
    args = parser.parse_args(argv)
    try:
        execute(args.program, args.pace)
    except (OSError, RuntimeError, subprocess.SubprocessError, ValueError) as exc:
        emit({"type": "error", "message": str(exc)})
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
