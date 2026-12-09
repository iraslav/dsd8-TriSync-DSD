#!/usr/bin/env python3
"""Run final UI/document checks and retain actual exit codes/logs.

Use build/doc-venv/Scripts/python for direct PDF/crop inspection. Hardware
campaigns are separately executed by build_final_evidence.py --verify --gate.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'docs/evidence/final-session'


def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--browser',default='C:/Program Files/Google/Chrome/Application/chrome.exe')
    a=ap.parse_args();OUT.mkdir(parents=True,exist_ok=True)
    # Make the linked result path available on a first run without asserting a
    # verdict before checks actually execute. It is replaced below with results.
    (OUT/'final-review.json').write_text(json.dumps(dict(status='RUNNING',started_utc=datetime.now(timezone.utc).isoformat()))+'\n',encoding='utf-8')
    commands=[
        [sys.executable,'-m','unittest','discover','-s','dashboard/tests','-v'],
        [sys.executable,'scripts/validate_report.py'],
        [sys.executable,'scripts/validate_documentation.py'],
        [sys.executable,'scripts/verify_visual_evidence.py'],
        ['node','scripts/check_documentation_browser.mjs',a.browser],
        ['git','diff','--check'],
        ['git','diff','--exit-code','HEAD','--','rtl','tools/dsd8asm.py','tools/dsd8sim.py','sim/tests'],
    ]
    rows=[]
    for i,command in enumerate(commands,1):
        p=subprocess.run(command,cwd=ROOT,capture_output=True,text=True,timeout=180)
        log=OUT/f'review-check-{i}.log';log.write_text(p.stdout+p.stderr,encoding='utf-8')
        rows.append(dict(command=command,returncode=p.returncode,status='PASS' if p.returncode==0 else 'FAIL',log=log.relative_to(ROOT).as_posix(),sha256=sha(log)))
        print(rows[-1]['status'],subprocess.list2cmdline(command))
        if p.returncode:print(p.stdout+p.stderr)
    hardware=json.loads((OUT/'verification.json').read_text())
    gate=json.loads((OUT/'gate-rerun.json').read_text())
    browser=json.loads((ROOT/'dashboard/screenshots/manifest.json').read_text())
    pdf=json.loads((ROOT/'docs/reports/engineering-validation.json').read_text())
    changes=subprocess.check_output(['git','status','--short','--untracked-files=all'],cwd=ROOT,text=True).splitlines()
    record=dict(checked_utc=datetime.now(timezone.utc).isoformat(),revision=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),checks=rows,
        hardware_session=dict(file='docs/evidence/final-session/verification.json',sha256=sha(OUT/'verification.json'),captured_utc=hardware['captured_utc'],commands=hardware['commands']),
        gate_session=dict(file='docs/evidence/final-session/gate-rerun.json',sha256=sha(OUT/'gate-rerun.json'),captured_utc=gate['captured_utc'],passing_cases=sum(r['status']=='PASS' for r in gate['cases'])),
        browser_session=dict(file='dashboard/screenshots/manifest.json',sha256=sha(ROOT/'dashboard/screenshots/manifest.json'),captured_utc=browser['captured_utc'],url=browser['base_url'],screenshots=len(browser['screenshots']),console_errors=browser['console_errors'],failed_requests=browser['failed_requests']),
        pdf=dict(file=pdf['pdf'],pages=pdf['pages'],sha256=pdf['pdf_sha256'],figures=len(pdf['figure_assets'])),
        scope='Local review only. Existing hardware/browser sessions are referenced with timestamps/hashes; this invocation freshly executes the seven checks listed above. No new Yosys synthesis run is claimed.',
        modified_files=changes,status='PASS' if all(r['returncode']==0 for r in rows) else 'FAIL')
    (OUT/'final-review.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
    print('Final review:',record['status'])
    return 0 if record['status']=='PASS' else 1


if __name__=='__main__':raise SystemExit(main())
