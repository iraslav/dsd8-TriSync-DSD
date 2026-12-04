#!/usr/bin/env python3
"""Render editable Markdown reports to page-checked PDFs and inspection PNGs.

Optional document tools: reportlab==4.4.9, pymupdf==1.26.7. RTL tests need neither.
"""
from html import escape
from io import BytesIO
import hashlib
import json
from pathlib import Path
import re
from xml.etree import ElementTree as ET

import fitz
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle, Image

ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'docs/reports'
PREVIEW=ROOT/'build/report-preview'
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='BodyReport',fontName='Helvetica',fontSize=10.3,leading=14,spaceAfter=8))
styles.add(ParagraphStyle(name='CellReport',fontName='Helvetica',fontSize=8.3,leading=10.8,spaceAfter=2))
styles.add(ParagraphStyle(name='CaptionReport',fontName='Helvetica-Oblique',fontSize=8,leading=11,spaceAfter=10))


def inline(text):
    text=escape(text)
    text=re.sub(r'`([^`]+)`',r'<font name="Courier">\1</font>',text)
    text=re.sub(r'\*\*([^*]+)\*\*',r'<b>\1</b>',text)
    text=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'\1',text)
    return text.replace('→','-&gt;').replace('−','-').replace('≠','!=').replace('≥','&gt;=').replace('–','-').replace('—',' - ')


def coverage():
    # Use the committed current raw log so report regeneration is independent of
    # any untracked build directory or stale local simulator run.
    log=(ROOT/'docs/evidence/spec/unit-tb_alu_random.log').read_text(encoding='utf-8')
    a=re.findall(r'Operand ([AB]) \[0x([0-9A-F]+)\]: (\d+) hits',log)
    op=re.findall(r'^\s+(ADD|SUB|AND|OR|XOR|SHL|SHR|CMP)\s+\(0x[0-9A-F]+\): (\d+) hits',log,re.M)
    assert len(a)==10 and len(op)==8 and sum(int(v) for _,v in op)==12000
    rows=['| Boundary | Operand A hits | Operand B hits |','| --- | --- | --- |']
    d={(side,value):hits for side,value,hits in a}
    rows += [f'| {value} | {d["A",value]} | {d["B",value]} |' for value in ('00','01','7F','80','FF')]
    rows += ['', 'Random opcode hits: '+', '.join(f'{n}={v}' for n,v in op)+'. Total12,000; zero mismatches.','']
    return '\n'.join(rows)


def render(source,name,pages):
    text=source.read_text(encoding='utf-8').replace('{{ALU_COVERAGE}}',coverage())
    lines=text.splitlines(); story=[]; i=0
    while i<len(lines):
        line=lines[i].strip()
        if not line: i+=1; continue
        if line=='<!-- pagebreak -->': story.append(PageBreak()); i+=1; continue
        if line.startswith('#'):
            level=len(line)-len(line.lstrip('#'))
            story.append(Paragraph(inline(line[level:].strip()),styles['Title' if level==1 else 'Heading2' if level==2 else 'Heading3']))
            i+=1; continue
        if line.startswith('!['):
            label,path=re.match(r'!\[([^]]*)\]\(([^)]+)\)',line).groups()
            svg=(source.parent/path).read_bytes()
            # MuPDF's SVG importer does not apply this site's CSS class rules.
            # Inline the original rules for PDF rendering; keep source SVGs intact.
            tree=ET.fromstring(svg)
            css=' '.join(el.text or '' for el in tree.iter() if el.tag.endswith('style'))
            rules=re.findall(r'([.\w]+)\s*\{([^}]+)\}',css)
            for el in tree.iter():
                for selector,body in rules:
                    applies=(selector.startswith('.') and selector[1:] in el.get('class','').split()) or selector==el.tag.split('}')[-1]
                    if applies:
                        for item in body.split(';'):
                            if ':' not in item: continue
                            key,value=item.split(':',1); key=key.strip(); value=value.strip()
                            if key=='font':
                                size=re.search(r'(\d+)px',value)
                                if size: el.set('font-size',size[1])
                                el.set('font-family','monospace' if 'monospace' in value else 'sans-serif')
                            else: el.set(key,value)
            def inherit_anchor(el,anchor=None):
                anchor=el.get('text-anchor',anchor)
                if anchor: el.set('text-anchor',anchor)
                for child in el: inherit_anchor(child,anchor)
            inherit_anchor(tree)
            svg=ET.tostring(tree)
            doc=fitz.open(stream=svg,filetype='svg')
            pix=doc[0].get_pixmap(matrix=fitz.Matrix(1.5,1.5),alpha=False)
            width=480; height=min(220,width*pix.height/pix.width)
            width=height*pix.width/pix.height
            story += [Image(BytesIO(pix.tobytes('png')),width=width,height=height),Paragraph(inline(label),styles['CaptionReport'])]
            i+=1; continue
        if line.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].strip().startswith('|'):
                cells=lines[i].strip().strip('|').split('|')
                if not all(re.fullmatch(r'\s*:?-+:?\s*',c) for c in cells):
                    rows.append([Paragraph(inline(c.strip()),styles['CellReport']) for c in cells])
                i+=1
            cols=len(rows[0]); assert all(len(r)==cols for r in rows),'malformed source table'
            widths=[(A4[0]-92)/cols]*cols
            table=Table(rows,colWidths=widths,repeatRows=1,hAlign='LEFT')
            table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#dce9ec')),
                ('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,0),0.7,colors.HexColor('#346674')),
                ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#f5f8f9')]),
                ('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),
                ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))
            story += [table,Spacer(1,9)]; continue
        paragraph=[line]; i+=1
        while i<len(lines) and lines[i].strip() and not lines[i].strip().startswith(('#','|','![','<!--')):
            paragraph.append(lines[i].strip()); i+=1
        story.append(Paragraph(inline(' '.join(paragraph)),styles['BodyReport']))
    pdf=OUT/(name+'.pdf')
    def footer(canvas,doc):
        canvas.saveState(); canvas.setFont('Helvetica',8); canvas.setFillColor(colors.HexColor('#346674'))
        canvas.drawString(46,28,'TrySync DSD-8 | Sukkur IBA University | Digital System Design')
        canvas.drawRightString(A4[0]-46,28,f'{doc.page} / {pages}')
        canvas.restoreState()
    SimpleDocTemplate(str(pdf),pagesize=A4,rightMargin=46,leftMargin=46,topMargin=38,bottomMargin=44,
                      title=name.replace('_',' '),author='TrySync DSD-8 team; AI-assisted engineering report').build(story,onFirstPage=footer,onLaterPages=footer)
    doc=fitz.open(pdf); assert len(doc)==pages,f'{name}: expected {pages} pages, actual {len(doc)}'
    page_records=[]
    for n,page in enumerate(doc,1):
        txt=page.get_text(); assert len(txt)>700,f'{name} page{n} unexpectedly empty'
        assert '\ufffd' not in txt and '{{' not in txt,'bad glyph or unresolved evidence placeholder'
        for block in page.get_text('blocks'):
            assert block[1]>=0 and block[3]<=A4[1],f'{name} page{n} out-of-page text'
        image=PREVIEW/f'{name}-{n}.png'; page.get_pixmap(matrix=fitz.Matrix(1,1),alpha=False).save(image)
        page_records.append(dict(page=n,text_characters=len(txt),preview=str(image.relative_to(ROOT))))
    print(f'PASS: {pdf.relative_to(ROOT)}: {len(doc)} pages, text and bounds checked, all pages rendered.')
    return dict(pdf=pdf.relative_to(ROOT).as_posix(),editable_source=source.relative_to(ROOT).as_posix(),
                source_sha256=hashlib.sha256(source.read_bytes().replace(b'\r\n',b'\n')).hexdigest(),
                pdf_sha256=hashlib.sha256(pdf.read_bytes()).hexdigest(),pages=len(doc),page_records=page_records)


def main():
    OUT.mkdir(parents=True,exist_ok=True); PREVIEW.mkdir(parents=True,exist_ok=True)
    records=[render(ROOT/'doc/DESIGN_REPORT.md','TrySync_Design_Report',8),render(ROOT/'doc/VERIFICATION_REPORT.md','TrySync_Verification_Report',5)]
    (OUT/'validation.json').write_text(json.dumps(records,indent=2)+'\n',encoding='utf-8')
    # Contact sheets retain every rendered page for a quick visual inspection.
    from PIL import Image as PILImage, ImageOps, ImageDraw
    for record in records:
        thumbs=[]
        for row in record['page_records']:
            image=PILImage.open(ROOT/row['preview']).convert('RGB'); image.thumbnail((360,510))
            tile=PILImage.new('RGB',(380,540),'#dce9ec'); tile.paste(image,((380-image.width)//2,20)); thumbs.append(tile)
        sheet=PILImage.new('RGB',(380*min(4,len(thumbs)),540*((len(thumbs)+3)//4)),'white')
        for i,tile in enumerate(thumbs): sheet.paste(tile,((i%4)*380,(i//4)*540))
        sheet.save(PREVIEW/(Path(record['pdf']).stem+'-contact.png'))

if __name__=='__main__': main()
