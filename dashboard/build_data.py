"""Build dashboard replay exclusively from fresh Icarus edge records."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent


def build():
    data=ROOT/'docs/evidence/final-session';verification=json.loads((data/'verification.json').read_text())
    payload=dict(revision=verification['revision'],captured_utc=verification['captured_utc'],verification=verification,
        clocks=json.loads((data/'clock-level.json').read_text()),measurements=json.loads((data/'measurements.json').read_text()),
        programs={name:dict(assembly=(ROOT/'sim'/(name+'.asm')).read_text(),hex=(ROOT/'sim'/(name+'.hex')).read_text().split()) for name in ['ldi_add','compare_loop','walkthrough','interrupt_smoke']},
        synthesis=json.loads((ROOT/'docs/evidence/synthesis/summary.json').read_text()),uart_log=(data/'waves/tb_uart_echo.log').read_text())
    dest=ROOT/'dashboard/assets/replay.json';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(json.dumps(payload,indent=2)+'\n',encoding='utf-8')
    print('Built actual RTL edge replay:',dest.relative_to(ROOT))


if __name__=='__main__':build()
