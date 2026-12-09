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

from vcd import VCD
from wave_views import render

ROOT=Path(__file__).resolve().parent.parent
ASSETS=ROOT/'docs/assets/engineering'


def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()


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
    files=[ROOT/'README.md',ROOT/'doc/ENGINEERING_REPORT.md',*[ROOT/'docs'/n for n in ['DOCUMENTATION_PLAN.md','DOCUMENTATION_BUILD.md','DOCUMENTATION_UPDATE_SUMMARY.md','TESTBENCH_STRATEGY.md','BUG_HISTORY.md','ASSET_INVENTORY.md']]]
    parsers={}
    for path in (ROOT/'docs').glob('*.html'):
        p=Links(); p.feed(path.read_text(encoding='utf-8')); parsers[path.resolve()]=p
    for path,p in parsers.items():
        if path.name in ('engineering.html','review.html','compliance.html'): files.append(path)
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
    assert report.images==report.figures==report.captions==18,'Report figure/caption mismatch'
    text=(ROOT/'doc/ENGINEERING_REPORT.md').read_text(encoding='utf-8')
    chapters=[int(n) for n in re.findall(r'^## (\d+)\. ',text,re.M)]
    assert chapters==list(range(1,33)),chapters
    figures=[int(n) for n in re.findall(r'^\*\*Figure (\d+) ',text,re.M)]
    assert figures==list(range(1,19)),figures
    readme=(ROOT/'README.md').read_text(encoding='utf-8')
    assert len(re.findall(r'^!\[',readme,re.M))==len(re.findall(r'^\*\*Figure ',readme,re.M))==10
    print(f'PASS: {total} local documentation links/anchors, 32 report chapters, 18 report figures and 10 README captions.')


def provenance():
    meta=json.loads((ASSETS/'manifest.json').read_text())
    assert set(meta['waveforms'])=={'ldi','add','branch','ram','handshake','uart','timer','pwm'}
    for key,row in meta['waveforms'].items():
        source=ROOT/row['source']; raw=gzip.decompress(source.read_bytes())
        assert sha(source)==row['archive_sha256'] and hashlib.sha256(raw).hexdigest()==row['vcd_sha256'],key+' source mismatch'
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
    print('PASS: eight real VCD sources, exact SVG re-renders, GTKWave hashes/signal lists, crop pixels and instruction-edge witnesses.')


def pdf():
    record=json.loads((ROOT/'docs/reports/engineering-validation.json').read_text())
    assert sha(ROOT/record['source'])==record['source_sha256'] and sha(ROOT/record['pdf'])==record['pdf_sha256']
    assert 30<=record['pages']<=40 and len(record['page_records'])==record['pages']
    try:
        import fitz
        doc=fitz.open(ROOT/record['pdf']); assert len(doc)==record['pages']
        toc=doc.get_toc(); assert len(toc)==33,'Missing PDF chapter bookmarks'
        text=(ROOT/'doc/ENGINEERING_REPORT.md').read_text(encoding='utf-8')
        rows=re.findall(r'^\| (\d+|—) \| ([^|]+) \| (\d+)(?:–\d+)? \|$',text,re.M)
        assert len(rows)==33
        for number,title,page in rows:
            needle=(number+'. ' if number!='—' else '')+title.strip()
            assert needle in doc[int(page)-1].get_text(),f'Contents page reference wrong: {needle} -> {page}'
        for n,p in enumerate(doc,1):
            assert len(p.get_text())==record['page_records'][n-1]['text_characters']
            for block in p.get_text('blocks'): assert 0<=block[1]<block[3]<=p.rect.height
        print(f'PASS: {len(doc)} actual PDF pages, 33 contents references/bookmarks and all text bounds.')
    except ImportError:
        print(f'PASS: PDF/source hashes and {record["pages"]}-page render manifest; install PyMuPDF for direct PDF inspection.')


if __name__=='__main__':
    links(); provenance(); pdf()
