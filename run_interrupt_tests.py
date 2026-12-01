#!/usr/bin/env python3
"""Legacy shortcut: assemble/check the smoke image, capture both timer views."""
import argparse
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).absolute().parent
if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--no-view', action='store_true'); args = parser.parse_args()
    image = ROOT / 'build/interrupt_smoke.hex'
    image.parent.mkdir(exist_ok=True)
    subprocess.run([sys.executable, 'dsd8asm.py', 'sim/interrupt_smoke.asm', '-o', image], cwd=ROOT, check=True)
    if image.read_text().split() != (ROOT/'sim/interrupt_smoke.hex').read_text().split():
        sys.exit('FAIL: checked-in smoke image does not match assembly')
    for tb in ('tb_interrupt_controller','tb_dsd8_interrupt_top'):
        subprocess.run([sys.executable, 'scripts/run_wave.py', tb,
                        *(['--no-view'] if args.no_view or tb == 'tb_interrupt_controller' else [])], cwd=ROOT, check=True)
