#!/usr/bin/env python3
"""Compile one bench, require a fresh successful VCD, optionally open GTKWave."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys

from run_unit_tests import classify_output
from windows_path import repository_path
from vcd import VCD

ROOT = Path(__file__).absolute().parent.parent


def tool(root, name):
    subdir = 'gtkwave/bin' if name == 'gtkwave' else 'bin'
    local = root / 'tools/iverilog/app' / subdir / (name + '.exe')
    found = str(local) if os.name == 'nt' and local.is_file() else shutil.which(name)
    if not found:
        raise FileNotFoundError(f'{name} not found on PATH or under tools/iverilog/app')
    return found


def capture(root, tb, image=None):
    source = Path('tb') / (tb + '.v')
    if source.parent != Path('tb') or not (root / source).is_file():
        raise ValueError(f'Unknown testbench: {tb}')
    out = Path('sim/waves')
    (root / out).mkdir(exist_ok=True)
    base = tb + ('_' + image.stem if image else '')
    vcd = out / (base + '.vcd')
    binary = out / (tb + '.vvp')
    # Always rebuild: old .vvp files can embed a different temporary drive/VPI path.
    subprocess.run([tool(root,'iverilog'), '-g2012', '-s', tb, '-o', binary,
                    source, *sorted((root / 'rtl').glob('*.v'))], cwd=root, check=True)
    args = [tool(root,'vvp'), binary, '+VCD=' + vcd.as_posix()]
    if image:
        if not (root / image).is_file():
            raise FileNotFoundError(image)
        args.append('+IMAGE=' + image.as_posix())
    if tb == 'tb_dsd8':
        args.append('+TRACE=' + (out / (base + '.trace')).as_posix())
    (root / vcd).unlink(missing_ok=True)
    result = subprocess.run(args, cwd=root, text=True, capture_output=True, timeout=120)
    log = result.stdout + result.stderr
    (root / out / (base + '.log')).write_text(log, encoding='utf-8')
    if tb == 'tb_dsd8':
        ok = result.returncode == 0 and 'Halted=1,' in log and 'ERROR:' not in log
    else:
        ok = classify_output(log, tb, result.returncode)[0] == 'PASS'
    if not ok or not (root / vcd).is_file():
        raise RuntimeError(f'{tb} produced no successful capture:\n{log}')
    header = VCD(root / vcd, header_only=True)
    hide = {'image','image_file','trace_file','wave_vcd_file','IMAGE','i','f','seq','errors'}
    paths = [p for p in header.signals if p.count('.') == 1 and p.split('.')[1] not in hide]
    paths.sort(key=lambda p: (p.split('.')[-1] not in ('clk','rst_n'),p))
    if tb == 'tb_dsd8':
        paths += [tb+'.u_cpu.'+s for s in ('u_ctrl.state','instr_reg','pc_reg','wb_sel','io_sample')]
    if tb == 'tb_dsd8_interrupt_top':
        paths += [tb+'.dut.'+s for s in ('io_port','io_wdata','io_wr','io_rd','io_rdata','u_cpu.retire')]
    layout = vcd.with_suffix('.gtkw')
    (root / layout).write_text('\n'.join(['[size] 1200 720', '[timestart] 0', '@22',
        *[p + header.signals[p][2] for p in paths]]) + '\n', encoding='utf-8')
    print(f'{base}: {vcd.as_posix()} ({(root / vcd).stat().st_size:,} bytes); {layout.name}')
    return vcd, layout


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('tb'); group = ap.add_mutually_exclusive_group()
    for opt in ('test','asm','image'):
        group.add_argument('--'+opt)
    ap.add_argument('--no-view', action='store_true'); a = ap.parse_args()
    tb = a.tb.removesuffix('.v')
    if (a.test or a.asm or a.image) and tb not in ('tb_dsd8','tb_dsd8_top'):
        ap.error('only tb_dsd8 and tb_dsd8_top accept an image')
    image = (Path('sim/tests')/(a.test.upper()+'.hex') if a.test else
             Path('sim')/(a.asm+'.hex') if a.asm else Path(a.image) if a.image else
             Path('sim/multiply.hex') if tb == 'tb_dsd8' else None)
    try:
        with repository_path(ROOT) as root:
            vcd, layout = capture(root, tb, image)
        if not a.no_view:
            subprocess.Popen([tool(ROOT,'gtkwave'), ROOT/vcd, ROOT/layout], cwd=ROOT)
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
        sys.exit(str(exc))


if __name__ == '__main__':
    main()
