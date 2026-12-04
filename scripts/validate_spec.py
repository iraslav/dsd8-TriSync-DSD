#!/usr/bin/env python3
"""Standard-library validation of current engineering, report and link evidence."""
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.parse import unquote,urlsplit
import zipfile

from build_spec_evidence import ROOT,check as check_evidence
from render_compliance import page


def check():
    check_evidence()
    assert (ROOT/'docs/compliance.html').read_text(encoding='utf-8')==page(),'stale compliance site'
    for row in json.loads((ROOT/'docs/reports/validation.json').read_text()):
        raw=(ROOT/row['pdf']).read_bytes()
        assert hashlib.sha256(raw).hexdigest()==row['pdf_sha256'],'changed report PDF'
        source=(ROOT/row['editable_source']).read_bytes().replace(b'\r\n',b'\n')
        assert hashlib.sha256(source).hexdigest()==row['source_sha256'],'stale report source'
        assert raw.startswith(b'%PDF-') and len(re.findall(rb'/Type\s*/Page\b',raw))==row['pages']
        expected=8 if 'Design' in row['pdf'] else 5
        assert row['pages']==expected and len(row['page_records'])==expected
    with zipfile.ZipFile(ROOT/'docs/evidence/spec/contracts.zip') as archive:
        for n in range(1,41):
            name=f'C{n:02}'
            assert archive.read(name+'.gold.trace')==archive.read(name+'.dut.trace'),name+' archived diff'
            assert archive.read(name+'.asm') and archive.read(name+'.log')
    # The legacy docs are explicitly retained as history. Check every Markdown
    # relative path across project documentation, excluding generated tool trees.
    files=[ROOT/'README.md',ROOT/'TESTING_REPORT.md',ROOT/'final.md',
           *sorted((ROOT/'doc').rglob('*.md')),*sorted((ROOT/'docs').rglob('*.md'))]
    broken=[]; count=0; fragments=0
    for path in files:
        text=re.sub(r'```[\s\S]*?```','',path.read_text(encoding='utf-8'))
        for ref in re.findall(r'!?\[[^\]\n]*\]\(([^\s)]+)\)',text):
            u=urlsplit(ref)
            if u.scheme or not u.path: continue
            target=(path.parent/unquote(u.path)).resolve()
            if not target.exists(): broken.append(path.relative_to(ROOT).as_posix()+': '+ref)
            elif u.fragment and target.suffix.lower() in ('.md','.html'):
                content=target.read_text(encoding='utf-8')
                if target.suffix.lower()=='.md':
                    anchors=set(); hits={}
                    for title in re.findall(r'^#{1,6}\s+(.+)$',content,re.M):
                        slug=re.sub(r'[^\w\- ]','',title.lower()).replace(' ','-')
                        n=hits.get(slug,0); hits[slug]=n+1
                        anchors.add(slug+(f'-{n}' if n else ''))
                else:
                    class IDs(HTMLParser):
                        def __init__(self): super().__init__(); self.ids=set()
                        def handle_starttag(self,tag,attrs):
                            a=dict(attrs)
                            if 'id' in a: self.ids.add(a['id'])
                    parser=IDs(); parser.feed(content); anchors=parser.ids
                if unquote(u.fragment) not in anchors: broken.append(path.relative_to(ROOT).as_posix()+': missing fragment '+ref)
                fragments+=1
            count+=1
    assert not broken,'Missing Markdown targets:\n'+'\n'.join(broken)
    print(f'PASS: current reports (8/5 pages), 40 expected/actual traces, current website, {count} Markdown targets and {fragments} fragments.')

if __name__=='__main__': check()
