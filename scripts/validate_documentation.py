#!/usr/bin/env python3
"""Validate documentation links, authentic waveform provenance and rendered pages.

Standard library for links/hash/VCD checks; optional Pillow verifies actual crop
pixels, and PyMuPDF checks PDF contents and page references when installed.
"""
import gzip
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.parse import unquote,urlsplit
from xml.etree import ElementTree as ET

from build_evidence import pwm_period_counts
from build_visual_evidence import validate as validate_visual_evidence
from vcd import VCD
from wave_views import render

ROOT=Path(__file__).resolve().parent.parent
ASSETS=ROOT/'docs/assets/engineering'


TEXT_SUFFIXES={'.asm','.css','.gtkw','.hex','.html','.js','.json','.log','.md',
               '.mjs','.ps1','.py','.sh','.svg','.tcl','.trace','.tsv','.txt',
               '.v','.ys'}


def sha(path):
    raw=path.read_bytes()
    if path.suffix.lower() in TEXT_SUFFIXES:raw=raw.replace(b'\r\n',b'\n')
    return hashlib.sha256(raw).hexdigest()


class Links(HTMLParser):
    def __init__(self): super().__init__(); self.refs=[]; self.ids=set(); self.images=0; self.figures=0; self.captions=0
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if 'id' in attrs:
            assert attrs['id'] not in self.ids,'Duplicate HTML id '+attrs['id']
            self.ids.add(attrs['id'])
        self.refs += [attrs[k] for k in ('href','src') if k in attrs]
        if tag=='img': assert attrs.get('alt','').strip(),'Missing alt'; self.images+=1
        if tag=='figure': self.figures+=1
        if tag=='figcaption': self.captions+=1


def links():
    files=[ROOT/'README.md',ROOT/'doc/ENGINEERING_REPORT.md',ROOT/'dashboard/README.md',*[ROOT/'docs'/n for n in ['DOCUMENTATION_PLAN.md','DOCUMENTATION_BUILD.md','DOCUMENTATION_UPDATE_SUMMARY.md','TESTBENCH_STRATEGY.md','BUG_HISTORY.md','ASSET_INVENTORY.md','FINAL_FIGURE_INVENTORY.md','FINAL_VISUAL_VERIFICATION.md','PROFESSOR_FEEDBACK_COMPLIANCE.md']]]
    parsers={}
    for path in [*(ROOT/'docs').glob('*.html'),*(ROOT/'dashboard').glob('*.html')]:
        p=Links(); p.feed(path.read_text(encoding='utf-8')); parsers[path.resolve()]=p
    for path,p in parsers.items():
        if path.name in ('engineering.html','review.html','compliance.html','index.html','guide.html'): files.append(path)
    total=0
    for path in files:
        refs=parsers[path.resolve()].refs if path.suffix=='.html' else re.findall(r'!?\[[^\]\n]*\]\(([^\s)]+)\)',path.read_text(encoding='utf-8'))
        for ref in refs:
            u=urlsplit(ref)
            if u.scheme: continue
            dest=(path.parent/unquote(u.path)).resolve() if u.path else path.resolve()
            assert dest.exists(),f'{path.relative_to(ROOT)}: missing {ref}'
            if u.fragment and dest in parsers: assert unquote(u.fragment) in parsers[dest].ids,f'Missing anchor {ref}'
            total+=1
    report=parsers[(ROOT/'docs/engineering.html').resolve()]
    inventory=json.loads((ROOT/'docs/evidence/final-session/report-figures.json').read_text())
    assert report.images==report.figures==report.captions==len(inventory)==37,'Report figure/caption mismatch'
    text=(ROOT/'doc/ENGINEERING_REPORT.md').read_text(encoding='utf-8')
    chapters=[int(n) for n in re.findall(r'^## (\d+)\. ',text,re.M)]
    assert chapters==list(range(1,21)),chapters
    figures=re.findall(r'^\*\*Figure (\d+\.\d+) ',text,re.M)
    assert figures==[f['number'] for f in inventory] and len(set(figures))==37,figures
    table_captions=re.findall(r'^\*\*Table (\d+\.\d+) — (.+?)\.\*\*$',text,re.M)
    assert len(table_captions)==len({number for number,_ in table_captions})==23,table_captions
    figure_list=re.search(r'<!-- figure-list:start -->(.*?)<!-- figure-list:end -->',text,re.S)[1]
    figure_rows=re.findall(r'^\| (\d+\.\d+) \| ([^|]+) \| (\d+) \|$',figure_list,re.M)
    assert [(n,t.strip()) for n,t,_ in figure_rows]==[(f['number'],f['title']) for f in inventory]
    table_list=re.search(r'<!-- table-list:start -->(.*?)<!-- table-list:end -->',text,re.S)[1]
    table_rows=re.findall(r'^\| (\d+\.\d+) \| ([^|]+) \| (\d+) \|$',table_list,re.M)
    assert [(n,t.strip()) for n,t,_ in table_rows]==table_captions
    assert text.index('## 5. Instruction Set Architecture')<text.index('## 6. Clock-Level Instruction Execution')
    for f in inventory:
        assert text.count('**Figure '+f['number']+' — ')==1
        assert 'As shown in Figure '+f['number']+',' in text
        assert (ROOT/f['file']).is_file()
    readme=(ROOT/'README.md').read_text(encoding='utf-8')
    assert len(re.findall(r'^!\[',readme,re.M))==len(re.findall(r'^\*\*Figure ',readme,re.M))==18
    assert [int(n) for n in re.findall(r'^## (\d+)\. ',readme,re.M)]==list(range(1,17))
    assert [int(n) for n in re.findall(r'^\*\*Figure (\d+) ',readme,re.M)]==list(range(1,19))
    print(f'PASS: {total} local documentation links/anchors, 20 report chapters, 37 report figures, 23 captioned tables and 18 README captions.')
    return table_captions, table_rows, figure_rows


def provenance():
    meta=json.loads((ASSETS/'manifest.json').read_text())
    assert set(meta['waveforms'])=={'ldi','add','branch','ram','handshake','uart','timer','pwm'}
    for key,row in meta['waveforms'].items():
        source=ROOT/row['source']; archive=source.read_bytes()
        assert hashlib.sha256(archive).hexdigest()==row['archive_sha256'],f'{key}: archive hash mismatch ({row["source"]})'
        raw=gzip.decompress(archive)
        assert hashlib.sha256(raw).hexdigest()==row['vcd_sha256'],f'{key}: raw VCD hash mismatch ({row["source"]})'
        v=VCD(source); spec=row['view']
        svg=ASSETS/(key+'.svg')
        assert sha(svg)==row['svg_sha256'] and svg.read_text(encoding='utf-8')==render(v,spec),key+' SVG not from recorded VCD'
        screen=row['screenshot']; png=ROOT/screen['file']; detail=ROOT/screen['detail_file']
        assert sha(png)==screen['sha256'] and sha(detail)==screen['detail_sha256'],key+' screenshot mismatch'
        expected=[spec['capture']+'.'+s+v.signals[spec['capture']+'.'+s][2] for s in spec['signals']]
        assert screen['signals']==expected,key+' signal selection mismatch'
        try:
            from PIL import Image,ImageChops
            with Image.open(png) as original,Image.open(detail) as crop:
                assert list(original.size)==screen['pixels']
                assert ImageChops.difference(original.crop(screen['crop_box']).convert('RGB'),crop.convert('RGB')).getbbox() is None,key+' crop pixels differ'
        except ImportError: pass
    for path,h in meta['diagram_sources'].items(): assert sha(ROOT/path)==h,'Changed diagram source '+path
    for name,h in meta['explanatory_diagrams'].items():
        assert sha(ASSETS/name)==h,name
        ET.parse(ASSETS/name)
    # Revisit specific values independently of screenshot pixels/appearance.
    v=VCD(ROOT/meta['waveforms']['ldi']['source']); tick=lambda ns:round(ns*1000/v.tick_ps)
    assert v.number('tb_dsd8_top.dut.cpu_retire_rf_data',tick(55),True)==5
    assert v.number('tb_dsd8_top.dut.cpu_retire_rf_data',tick(115),True)==8
    integration=VCD(ROOT/'docs/evidence/final-session/waves/tb_dsd8_interrupt_top.vcd.gz')
    prefix='tb_dsd8_interrupt_top.'
    def at(signal,ns,before=False):return integration.number(prefix+signal,tick_for_integration(ns),before)
    def tick_for_integration(ns):return round(ns*1000/integration.tick_ps)
    for ns,port,data in [(75,0x61,0x10),(615,0x60,0x03)]:
        assert at('dut.io_wr',ns,True)==at('dut.io_ready',ns,True)==1
        assert at('dut.io_port',ns,True)==port and at('dut.io_wdata',ns,True)==data
        assert at('dut.io_wr',ns)==0
    assert at('dut.u_pwm_controller.period_a',75)==16
    assert at('dut.u_pwm_controller.enable_a',615)==at('dut.u_pwm_controller.enable_b',615)==1
    assert pwm_period_counts(integration,'tb_dsd8_interrupt_top','a',1500)==dict(high=5,low=9,both_off=2,period=16)
    assert pwm_period_counts(integration,'tb_dsd8_interrupt_top','b',1500)==dict(high=7,low=13,both_off=4,period=24)
    print(f'PASS: {len({row["source"] for row in meta["waveforms"].values()})} real VCD archives, eight exact SVG re-renders, GTKWave hashes/signal lists, crop checks and instruction-edge witnesses.')


def pdf(table_captions,table_rows,figure_rows):
    record=json.loads((ROOT/'docs/reports/engineering-validation.json').read_text())
    assert sha(ROOT/record['source'])==record['source_sha256'] and sha(ROOT/record['pdf'])==record['pdf_sha256']
    assert len(record['figure_assets'])==37
    for path,h in record['figure_assets'].items():assert sha(ROOT/path)==h,'PDF figure changed after render: '+path
    assert 30<=record['pages']<=41 and len(record['page_records'])==record['pages']
    try:
        import fitz
        doc=fitz.open(ROOT/record['pdf']); assert len(doc)==record['pages']
        toc=doc.get_toc(); assert len(toc)==22,'Missing PDF chapter bookmarks'
        text=(ROOT/'doc/ENGINEERING_REPORT.md').read_text(encoding='utf-8')
        contents=re.search(r'<!-- contents:start -->(.*?)<!-- contents:end -->',text,re.S)[1]
        rows=re.findall(r'^\| (\d+|—) \| ([^|]+) \| (\d+)(?:–\d+)? \|$',contents,re.M)
        assert len(rows)==22
        for number,title,page in rows:
            needle=(number+'. ' if number!='—' else '')+title.strip()
            assert needle in doc[int(page)-1].get_text(),f'Contents page reference wrong: {needle} -> {page}'
        for n,p in enumerate(doc,1):
            assert len(p.get_text())==record['page_records'][n-1]['text_characters']
            for block in p.get_text('blocks'):
                assert 35<=block[0]<block[2]<=p.rect.width-35 and 0<=block[1]<block[3]<=p.rect.height, f'Out-of-page text {n}: {block[:4]}'
        caption_count=sum(len(re.findall(r'Figure \d+\.\d+ — ',p.get_text())) for p in doc)
        # Each figure is introduced as well, but only the bold caption includes —.
        assert caption_count==37,('PDF captions',caption_count)
        page_text=[re.sub(r'\s+',' ',p.get_text()) for p in doc]
        for f in json.loads((ROOT/'docs/evidence/final-session/report-figures.json').read_text()):
            needle='Figure '+f['number']+' — '+f['title']
            pages=[i for i,text in enumerate(page_text,1) if needle in text]
            assert len(pages)==1 and doc[pages[0]-1].get_images(),f['number']+' caption separated from image'
        for (number,title),(_,_,page) in zip(table_captions,table_rows):
            needle='Table '+number+' — '+title
            actual=[i for i,text in enumerate(page_text,1) if needle in text]
            assert len(actual)==1 and str(actual[0])==page,f'Table page reference wrong: {number} -> {page}, actual {actual}'
        for (number,title),(_,_,page) in zip([(f['number'],f['title']) for f in json.loads((ROOT/'docs/evidence/final-session/report-figures.json').read_text())],figure_rows):
            needle='Figure '+number+' — '+title
            actual=[i for i,text in enumerate(page_text,1) if needle in text]
            assert len(actual)==1 and str(actual[0])==page,f'Figure page reference wrong: {number} -> {page}, actual {actual}'
        assert '<!--' not in ''.join(p.get_text() for p in doc),'HTML authoring markers leaked into PDF'
        print(f'PASS: {len(doc)} actual PDF pages, 22 contents references/bookmarks, 37 figure pages, 23 table pages and all text bounds.')
    except ImportError:
        print(f'PASS: PDF/source hashes and {record["pages"]}-page render manifest; install PyMuPDF for direct PDF inspection.')


if __name__=='__main__':
    table_captions,table_rows,figure_rows=links()
    provenance()
    validate_visual_evidence()
    pdf(table_captions,table_rows,figure_rows)
