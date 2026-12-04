#!/usr/bin/env python3
"""Verify the published snapshot offline; optional --external also probes cited URLs."""
import argparse
import gzip
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import struct
from urllib.parse import unquote, urlsplit
from urllib.request import Request, urlopen
from xml.etree import ElementTree as ET
import zipfile

from build_evidence import ROOT, DATA, WAVES, PROFILES, profile, pwm_counts, pwm_duty_sweep_counts, program, require, golden
from render_report import DOC, pages
from vcd import VCD
from wave_views import CURATED, VIEWS, layout, render, scope
from build_clock_evidence import check as check_clock_evidence
from run_synthesis import check as check_synthesis


class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.refs=[]; self.ids=set()

    def handle_starttag(self, tag, attrs):
        attrs=dict(attrs)
        if 'id' in attrs:
            require(attrs['id'] not in self.ids,'duplicate anchor '+attrs['id']); self.ids.add(attrs['id'])
        if tag=='img': require(attrs.get('alt','').strip(),'image without alternative text')
        self.refs.extend(attrs[a] for a in ('href','src') if a in attrs)


def check_site(external):
    htmls={}; remote=set(); total=0
    for path in [*DOC.glob('*.html'), ROOT/'web/index.html',ROOT/'DSD8_Interactive_Processor_Simulator.html']:
        parser=Links(); parser.feed(path.read_text(encoding='utf-8')); htmls[path.resolve()]=parser
    for path,parser in htmls.items():
        for ref in parser.refs:
            u=urlsplit(ref)
            if u.scheme in ('https','http'):
                remote.add(ref); continue
            dest=(path.parent/unquote(u.path)).resolve() if u.path else path
            require(dest.is_file(), f'{path.name}: missing {ref}')
            if dest in htmls and u.fragment:
                require(unquote(u.fragment) in htmls[dest].ids,f'{ref}: missing anchor')
            total+=1
    for path in DOC.rglob('*.svg'):
        require(ET.parse(path).getroot().tag=='{http://www.w3.org/2000/svg}svg',str(path))
    for file,text in pages().items(): require((DOC/file).read_text(encoding='utf-8')==text,file+' is stale: run render_report.py')
    if external:
        for url in sorted(remote):
            with urlopen(Request(url,headers={'User-Agent':'DSD8-report-link-check/1.0'}),timeout=15) as r:
                require(200<=r.status<400,url); print(r.status,url)
    print(f'HTML: {len(htmls)} pages, {total} local link/image targets & fragments, {len(remote)} external URLs.')


def load(file): return json.loads(file.read_text(encoding='utf-8'))


def check_results():
    j=load(DATA/'results.json'); log=(DATA/'regression.log').read_text(); base=j['baseline']; unit=j['unit']
    # This is the preserved 3-Dec capture ledger, not current bench discovery.
    # Current complete discovery/source hashes are checked by validate_spec.
    require({r['name'] for r in unit}<={f.name for f in (ROOT/'tb').glob('tb_*.v') if f.name!='tb_dsd8.v'},'archived bench discovery')
    require({r['name'] for r in base}=={f.stem for f in (ROOT/'sim/tests').glob('T*.hex')},'baseline discovery')
    for r in unit+base+j['pipelines']:
        require(r['status']=='PASS' and re.search(r'^'+re.escape(r['name'])+r'\s+PASS\b',log,re.M),str(r))
    n=len(unit)+len(base)+sum(p['duplicate_of'] is None for p in j['pipelines'])
    require(n==j['unique'] and f'SUMMARY: PASS={n} FAIL=0 BLOCKED=0 TOTAL={n}' in log and 'LINT: PASS' in log,'summary mismatch')
    with zipfile.ZipFile(DATA/'baseline-traces.zip') as archive:
        for r in base:
            tid=r['name']; _,image=program('tests/'+tid); gold,state=golden.run(image)
            lines=archive.read(tid+'.dut.trace').decode().splitlines()
            require(lines==[golden.format_trace_line(row).upper() for row in gold]==(image.parent/(tid+'_gold.trace')).read_text().upper().splitlines()
                    and state['halted'] and (len(lines),lines[0],lines[-1])==(r['retired'],r['first'],r['last']),tid)
    print(f'Regression ledger: {n} unique + {len(j["pipelines"])} sample pipelines, all 40 archived trace diffs checked.')


def check_waves():
    manifest=load(WAVES/'manifest.json'); require(manifest['views']==VIEWS,'stale view definitions')
    performance={r['program']:r for r in load(DATA/'performance.json')}; screens=load(WAVES/'screenshots.json')
    require(set(performance)==set(PROFILES),'incomplete performance record')
    # Numerical witnesses read from the five actual GTKWave captures. Besides
    # checking their exact input and PNG hashes, revisit the same values/times.
    witnesses={'fetch':[(30,'retire_ir',0x120D),(30,'retire_rf_data',13)],
               'transfer':[(360,'dut.io_rd',1),(360,'dut.io_ready',0),(390,'dut.u_cpu.io_sample',5)],
               'configure':[(610,'dut.io_port',0x60),(610,'dut.io_wdata',3),(620,'dut.u_pwm_controller.enable_a',1)],
               'pwm':[(205,'pwm_b_high',0),(205,'pwm_b_low',0),(215,'pwm_b_low',1)],
               'timers':[(100,'dut.timer_a_irq',1),(140,'dut.timer_b_count',2),(160,'dut.timer_b_irq',1)]}
    require(set(witnesses)<=screens.keys(),'missing screenshots')
    for cap,meta in manifest['sources'].items():
        archive=WAVES/(cap+'.vcd.gz'); raw=gzip.decompress(archive.read_bytes()); h=hashlib.sha256(raw).hexdigest()
        require(h==meta['sha256'] and len(raw)==meta['bytes'],cap+' digest')
        v=VCD(archive); require(v.tick_ps==meta['tick_ps'] and v.ns(v.end)==meta['end_ns'],cap+' timescale/end')
        for key,spec in VIEWS.items():
            if spec['capture']!=cap: continue
            require(render(v,spec)==(WAVES/(key+'.svg')).read_text(encoding='utf-8'),key+' SVG divergence')
            if key in screens:
                png=(WAVES/(key+'-gtkw.png')).read_bytes(); rec=screens[key]
                require((h,cap)==(rec['vcd_sha256'],rec['source']) and hashlib.sha256(png).hexdigest()==rec['png_sha256'],key+' screenshot provenance')
                require(png.startswith(b'\x89PNG\r\n\x1a\n') and min(struct.unpack('>II',png[16:24]))>=350,key+' unreadable image')
                base=scope(cap)+'.'; require(rec['signals']==[base+s+v.signals[base+s][2] for s in spec['signals']],key+' GTKWave pins')
                for ns,p,val in witnesses.get(key,[]): require(v.number(base+p,round(ns*1000/v.tick_ps))==val,key+' screenshot witness '+p)
        for save,cut in CURATED.items():
            if VIEWS[cut]['capture']==cap: require((ROOT/'sim/waves'/(save+'.gtkw')).read_text()==layout(save,v),save+' GTKWave layout')
        for name,expected in performance.items():
            if expected['capture']!=cap: continue
            listing,_=program(name); m,rows,trace=profile(v,name,listing)
            require(m=={k:x for k,x in expected.items() if k!='monitor'},name+' measured counters')
            if name=='walkthrough':
                require(rows==load(DATA/'execution.json') and trace==(DATA/'walkthrough.trace').read_text().splitlines(),name+' edge ledger')
            if name=='interrupt_smoke':
                records=(DATA/'smoke-io.tsv').read_text().splitlines()[1:]
                io_rows=[r for r in rows if r['io']]
                require(len(records)==len(io_rows),'I/O log length')
                for line,r in zip(records,io_rows):
                    t,pc,ir,d,p,b=line.split(); io=r['io']
                    require((float(t),int(pc,16),int(ir,16),d,int(p,16),int(b,16))==(io['ns'],r['pc'],r['ir'],io['direction'],io['port'],io['data']),'I/O edge log')
        if cap in ('tb_dsd8_interrupt_top','tb_pwm_demo'):
            require(pwm_counts(v,cap,'dut' if cap=='tb_pwm_demo' else 'dut.u_pwm_controller')==load(DATA/'pwm.json')[cap],cap+' duty/period')
    require(set(manifest['sources'])=={s['capture'] for s in VIEWS.values()}|set(PROFILES.values()),'missing source dump')
    sweep = pwm_duty_sweep_counts(VCD(WAVES/'tb_pwm_duty_sweep.vcd.gz'))
    require(sweep==load(DATA/'pwm-duty-sweep.json'),'PWM duty sweep measurements')
    print(f'Waveforms: {len(manifest["sources"])} raw hashes, {len(VIEWS)} exact SVG re-renders, {len(screens)} GTKWave PNGs; {len(performance)} profiles recomputed.')


def check_submission():
    peer=load(DATA/'partner-haq-flags.json')
    digest=hashlib.sha256((ROOT/'tests/partner/haq_flags.v').read_bytes()).hexdigest()
    require(peer['status']=='PASS' and peer['sha256']==peer['upstream_sha256']==digest,'peer source provenance')
    require(peer['log']==(DATA/'partner-haq-flags.log').read_text(encoding='utf-8')
            and 'TESTBENCH: PASS' in peer['log'],'peer console record')
    repos=load(DATA/'external-repositories.json')
    require(len(repos)==9 and len({r['repo'] for r in repos})==9
            and all(r['status']=='INSPECTED' and len(r['commit'])==40 and r['files'] for r in repos),'external survey')
    # Inspect the actual editable deck without optional python-pptx/Pillow.
    with zipfile.ZipFile(DOC/'assets/presentation/TriSync_DSD8_Final_Viva.pptx') as deck:
        slides=[n for n in deck.namelist() if re.fullmatch(r'ppt/slides/slide\d+\.xml',n)]
        notes=[n for n in deck.namelist() if re.fullmatch(r'ppt/notesSlides/notesSlide\d+\.xml',n)]
        require(len(slides)==len(notes)==31,'presentation slide/notes count')
        ns={'a':'http://schemas.openxmlformats.org/drawingml/2006/main'}
        for note in notes:
            texts=ET.fromstring(deck.read(note)).findall('.//a:t',ns)
            require(len(' '.join(t.text or '' for t in texts))>80,note+' lacks speaker notes')
        content=' '.join(deck.read(n).decode('utf-8') for n in slides)
        require('52 edges, 17 retirements' in content,'deck missing concurrent measurement')
    # New/updated handoff links, including actual RTL source links, must resolve.
    files=['README.md',*['docs/'+n for n in ('PROFESSOR_AUDIO_REQUIREMENTS.md','CLOCK_LEVEL_ENGINEERING.md',
        'GROUP_COMPARISON.md','FINAL_PROJECT_AUDIT.md','PUBLICATION.md','PULL_REQUEST_BODY.md',
        'CROSS_TEAM.md','FINAL_SUBMISSION_CHECKLIST.md','SYNTHESIS.md')]]
    count=0
    for name in files:
        path=ROOT/name
        for ref in re.findall(r'!?\[[^\]\n]+\]\(([^\s)]+)\)',path.read_text(encoding='utf-8')):
            u=urlsplit(ref)
            if u.scheme or not u.path:
                continue
            target=(path.parent/unquote(u.path)).resolve()
            require(target.exists(),name+': missing '+ref)
            if u.fragment and target.suffix=='.md':
                headings=re.findall(r'^#+\s+(.+)$',target.read_text(encoding='utf-8'),re.M)
                anchors={re.sub(r'[^\w\- ]','',h.lower()).replace(' ','-') for h in headings}
                require(unquote(u.fragment) in anchors,name+': missing Markdown anchor '+ref)
            count+=1
    print(f'Submission: pinned external bench, nine-group survey, 31-slide deck with notes, {count} local Markdown targets.')


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('--external',action='store_true'); a=ap.parse_args()
    check_results(); check_waves(); check_clock_evidence(); check_synthesis(); check_submission(); check_site(a.external)
    from validate_spec import check as check_spec
    check_spec()
