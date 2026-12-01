#!/usr/bin/env python3
"""Run a supplied, reviewed single-file peer bench. Never count it as a baseline case."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

from run_unit_tests import classify_output
from run_wave import ROOT, tool
from windows_path import repository_path


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('source', type=Path); ap.add_argument('--top', required=True)
    args = ap.parse_args()
    with repository_path(ROOT) as root:
        work = root/'build/partner'; work.mkdir(parents=True,exist_ok=True)
        source = work/'imported.v'
        shutil.copyfile(args.source, source)
        report = dict(top=args.top, source=args.source.name, sha256=hashlib.sha256(source.read_bytes()).hexdigest())
        try:
            p = subprocess.run([tool(root,'iverilog'), '-g2012','-s',args.top,'-o',work/'imported.vvp',
                                *sorted((root/'rtl').glob('*.v')),source], cwd=root, capture_output=True, text=True, timeout=60)
            if p.returncode:
                report.update(status='BLOCKED', detail=p.stderr)
            else:
                p = subprocess.run([tool(root,'vvp'),work/'imported.vvp'], cwd=root, capture_output=True, text=True, timeout=60)
                log = p.stdout+p.stderr
                status,detail = classify_output(log,args.top,p.returncode)
                report.update(status=status,detail=detail,log=log)
        except (OSError,subprocess.TimeoutExpired) as exc:
            report.update(status='BLOCKED',detail=str(exc))
        (work/'result.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
        print(report['status'], args.source.name, '-> build/partner/result.json')
        return int(report['status'] != 'PASS')


if __name__ == '__main__':
    sys.exit(main())
