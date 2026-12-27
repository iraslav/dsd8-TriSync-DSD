#!/usr/bin/env python3
"""Build comprehensive Markdown into an offline browser report and audited PDF.

Optional packages: reportlab==4.4.9, pymupdf==1.26.7, markdown==3.10.2, Pillow.
Does not change RTL, reference tools, original reports or recorded measurements.
"""
from html import escape
from io import BytesIO
import hashlib
import json
from pathlib import Path
import re
import os
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET

ROOT=Path(__file__).resolve().parent.parent
SOURCE=ROOT/'doc/ENGINEERING_REPORT.md'
OUT=ROOT/'docs/reports'
PREVIEW=ROOT/'build/engineering-preview'


TEXT_SUFFIXES={'.asm','.css','.gtkw','.hex','.html','.js','.json','.log','.md',
               '.mjs','.ps1','.py','.sh','.svg','.tcl','.trace','.tsv','.txt',
               '.v','.ys'}


def sha(path):
    raw=path.read_bytes()
    if path.suffix.lower() in TEXT_SUFFIXES:raw=raw.replace(b'\r\n',b'\n')
    return hashlib.sha256(raw).hexdigest()


def write_text(path,text):
    path.write_text(text,encoding='utf-8',newline='\n')


def html_page():
    import markdown
    text=SOURCE.read_text(encoding='utf-8')
    # Resolve paths from the browser edition in docs/, not the Markdown in doc/.
    def relative_link(m):
        u=urlsplit(m[1])
        if u.scheme or not u.path:return m[0]
        dest=(SOURCE.parent/u.path).resolve()
        return ']('+Path(os.path.relpath(dest,ROOT/'docs')).as_posix()+('#'+u.fragment if u.fragment else '')+')'
    text=re.sub(r'\]\(([^)]+)\)',relative_link,text)
    content=markdown.markdown(text,extensions=['tables','fenced_code','toc'],extension_configs={'toc':{'toc_depth':'2-3'}})
    content='\n'.join(line.rstrip() for line in content.splitlines())
    # Attach the source Markdown's explicit captions to the preceding images.
    content=re.sub(r'<p>(<img [^>]+>)</p>\s*<p>(<strong>Figure \d+(?:\.\d+)? .*?</p>)',
        lambda m:'<figure>'+m[1].replace('<img ','<img loading="lazy" ')+'<figcaption>'+m[2][:-4]+'</figcaption></figure>',content,flags=re.S)
    headings=re.findall(r'<h2 id="([^"]+)">(.*?)</h2>',content)
    toc=''.join(f'<li><a href="#{anchor}">{title}</a></li>' for anchor,title in headings)
    chapter_count=len(re.findall(r'^## \d+\. ',SOURCE.read_text(encoding='utf-8'),re.M))
    page_count=json.loads((OUT/'engineering-validation.json').read_text())['pages']
    result=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>TriSync DSD-8 | Comprehensive Engineering Report</title><link rel="stylesheet" href="assets/engineering.css"></head>
<body><a class="skip" href="#main">Skip to report</a><header class="masthead"><a class="brand" href="engineering.html">TriSync <span>DSD-8</span></a><nav aria-label="Project"><a href="index.html">Project notebook</a><a href="review.html">Evidence summary</a><a href="modules.html">RTL atlas</a><a href="ASSET_INVENTORY.md">Assets</a><a href="../README.md">README</a></nav></header>
<div class="layout"><aside><p class="eyebrow">Report contents</p><ol>{toc}</ol><a href="#video">Demonstration video</a><br><a href="#downloads">Downloads</a></aside>
<main id="main"><section class="hero"><p class="eyebrow">Sukkur IBA University · Digital System Design</p><h1>A processor project you can inspect.</h1><p class="lead">Follow <code>sim/interrupt_smoke.asm</code> from PC 001 / E161 through bus acceptance at 75 ns and retirement at 85 ns, eleven PWM bytes read back in RAM, measured complementary outputs and concurrent timer polling. Every result links to recorded project evidence.</p><div class="actions"><a class="button" href="reports/TrySync_Engineering_Report.pdf">Download engineering report</a><a href="../doc/ENGINEERING_REPORT.md">Editable Markdown</a><a href="../dashboard/analysis.html">Measured graphs and FSM guide</a></div>
<div class="metrics"><div><strong>62/62</strong>local baseline</div><div><strong>40/40</strong>public bounded runs</div><div><strong>7</strong>generic targets</div><div><strong>46</strong>netlist checks</div></div><p class="note">These layers overlap. The team-supplied video URL, title and author were checked through YouTube oEmbed; signed-out playback and technical-content review remain pending. No private score, physical FPGA result or completed defence is inferred. Documentation edition: 27 December 2026; full capture provenance is retained.</p></section>
<section class="reader"><h2>Choose a review path</h2><div class="cards"><div><h3>New to processors?</h3><p>Start with the overview and architecture, then inspect LDI and ADD in Chapter 6. A clock edge, an instruction retirement and an I/O acknowledgment are different events.</p><a href="#4-baseline-dsd-8-architecture">Read the overview</a></div><div><h3>Professor review</h3><p>Requirements, module behavior, gradual integration, bugs, test strategy and limitations are explicit. Contribution fields remain pending genuine team confirmation.</p><a href="#5-instruction-set-architecture">Inspect requirements</a></div><div><h3>Engineering review</h3><p>Accepted-data timing, random-bin integrity and the synthesized ROM defect explain the decisions behind the pass counts.</p><a href="#15-bugs-and-resolutions">Inspect bugs and fixes</a></div></div></section>
<article aria-label="Comprehensive engineering report">{content}</article>
<section id="video" class="status"><h2>Project demonstration video</h2><p class="eyebrow">YouTube · supplied runtime 13:41</p><div class="video-frame"><iframe src="https://www.youtube-nocookie.com/embed/VkzEDX9iVrg" title="From Code to Signal | 8-Bit CPU Design with Timer &amp; PWM in Verilog | DSD-8 Final Project" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe></div><p><strong>Verified metadata:</strong> <em>From Code to Signal | 8-Bit CPU Design with Timer &amp; PWM in Verilog | DSD-8 Final Project</em> — author Wasia Khan (YouTube oEmbed).</p><p><strong>Review status:</strong> The link, title, author and supplied runtime/timestamp markers are recorded; signed-out playback and technical-content review remain pending. No video-specific result is claimed here.</p><p class="note">Supplied timestamp markers; chapter titles were not provided.</p><ul class="video-times" aria-label="Supplied timestamp markers"><li>02:00</li><li>03:43</li><li>04:17</li><li>04:50</li><li>06:20</li><li>07:11</li><li>08:10</li><li>08:35</li><li>09:41</li><li>10:48</li><li>11:26</li><li>12:07</li></ul><p><a class="button" href="https://youtu.be/VkzEDX9iVrg">Open the demonstration on YouTube</a></p><p>Contribution sign-offs, reciprocal review and individual defence completion still require genuine human input.</p><a href="VIDEO.md">Video storyboard and status</a> · <a href="assets/presentation/TriSync_DSD8_Final_Viva.pptx">31-slide PowerPoint</a> · <a href="viva/SYSTEM_ANSWERS.md">Viva preparation</a></section>
<section id="downloads"><h2>Reports and evidence downloads</h2><ul><li><a href="reports/TrySync_Engineering_Report.pdf">Comprehensive engineering PDF</a> / <a href="../doc/ENGINEERING_REPORT.md">Markdown source</a></li><li><a href="reports/TrySync_Design_Report.pdf">Original 8-page design PDF</a> / <a href="../doc/DESIGN_REPORT.md">source</a></li><li><a href="reports/TrySync_Verification_Report.pdf">Original 5-page verification PDF</a> / <a href="../doc/VERIFICATION_REPORT.md">source</a></li><li><a href="assets/engineering/manifest.json">Figure provenance and full screenshot paths</a></li><li><a href="evidence/spec/contracts.zip">Public expected/actual trace archive</a></li><li><a href="reports/engineering-validation.json">Rendered page count, bounds and hashes</a></li></ul></section>
</main></div><footer>TriSync DSD-8 · Evidence-based digital design · <a href="DOCUMENTATION_BUILD.md">Reproduce documentation</a> · <a href="PUBLICATION.md">Publication history</a></footer></body></html>\n'''
    return result.replace('full capture provenance is retained.',f'{chapter_count} chapters / {page_count} actual PDF pages; full capture provenance is retained.')


def compliance_page():
    # Extend the existing page from its real generator without altering the
    # source-hashed measurement scripts or historical notebook pages.
    from render_compliance import page
    text=page()
    text=text.replace('<div><a href="FINAL_SPEC', '<div><a href="engineering.html">Full engineering report</a><a href="FINAL_SPEC',1)
    text=text.replace('<section id="reports"><h2>', '<section id="engineering"><h2>Comprehensive engineering story</h2><p>The <a href="engineering.html">20-chapter engineering report</a> explains architecture and ISA before clock-level execution, modules, PWM, standard I/O, synthesis, testing and bugs. Its 26 real GTKWave views retain VCDs, signal lists, run commands, image hashes and crop records.</p><p><a href="reports/TrySync_Engineering_Report.pdf">Download comprehensive PDF</a> · <a href="../doc/ENGINEERING_REPORT.md">Editable Markdown</a> · <a href="PROFESSOR_FEEDBACK_COMPLIANCE.md">Professor feedback compliance</a> · <a href="ASSET_INVENTORY.md">Asset inventory</a> · <a href="../dashboard/">Live dashboard (start the local server)</a></p></section><section id="reports"><h2>',1)
    text=text.replace('<figcaption><a href="evidence/spec/uart-echo', '<figcaption><strong>Figure 1 — Real UART receive and echo.</strong> The VCD-derived plot shows status polling, received-byte consumption and transmission in the serial-capable shell. It is a signal plot rather than a GTKWave screenshot. <a href="evidence/spec/uart-echo',1)
    text=text.replace('human recording and oral defence remain outstanding.', 'the supplied video URL awaits signed-out playback and technical-content review; oral defence remains outstanding.')
    text=text.replace('Private grading, signed ownership, reciprocal review, original audio/announcement, the supplied video URL awaits signed-out playback and technical-content review; oral defence remains outstanding.', 'Private grading, signed ownership, reciprocal review, original audio/announcement and oral defence remain outstanding. The team-supplied video URL awaits signed-out playback and technical-content review.')
    text=text.replace('7:30 recording script</a>', '7:30 recording script and supplied video URL</a>')
    text=text.replace('None substitutes for actual attendance, signatures or a recording.', 'Video playback/content review remains pending and does not substitute for actual attendance or signatures.')
    text=text.replace('<title>Current specification compliance | TrySync DSD-8</title>','<title>Current specification compliance | TriSync DSD-8</title>')
    text=text.replace('<a class="brand" href="index.html">TrySync / DSD-8</a>','<a class="brand" href="index.html">TriSync DSD-8</a>')
    text=text.replace('TrySync \u00b7 Sukkur IBA University','TriSync DSD-8 \u00b7 Sukkur IBA University')
    return text.replace('href="../dashboard/"','href="../dashboard/index.html"')


def pdf_report():
    import fitz
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,PageBreak,Table,TableStyle,Image,Preformatted,KeepTogether
    from PIL import Image as PILImage,ImageDraw
    styles=getSampleStyleSheet()
    font='Helvetica'; bold='Helvetica-Bold'; mono='Courier'
    fontdir=Path('C:/Windows/Fonts')
    if (fontdir/'segoeui.ttf').exists():
        for name,file in [('Report','segoeui.ttf'),('ReportBold','segoeuib.ttf'),('ReportMono','consola.ttf')]:
            pdfmetrics.registerFont(TTFont(name,str(fontdir/file)))
        pdfmetrics.registerFontFamily('Report',normal='Report',bold='ReportBold',italic='Report',boldItalic='ReportBold')
        font,bold,mono='Report','ReportBold','ReportMono'
    styles.add(ParagraphStyle(name='BodyDoc',fontName=font,fontSize=9.5,leading=13,spaceAfter=7))
    styles.add(ParagraphStyle(name='CellDoc',fontName=font,fontSize=8.4,leading=11,spaceAfter=0))
    styles.add(ParagraphStyle(name='CaptionDoc',fontName=font,fontSize=8.5,leading=11.5,spaceAfter=9,textColor=colors.HexColor('#315569')))
    styles.add(ParagraphStyle(name='PairBodyDoc',fontName=font,fontSize=8.5,leading=10,spaceAfter=2))
    styles.add(ParagraphStyle(name='PairCaptionDoc',fontName=font,fontSize=8,leading=9.5,spaceAfter=2,textColor=colors.HexColor('#315569')))
    styles.add(ParagraphStyle(name='PairSourceDoc',fontName=font,fontSize=8,leading=9,spaceAfter=1))
    for key,size in [('Title',22),('Heading2',16),('Heading3',12)]:
        styles[key].fontName=bold; styles[key].fontSize=size; styles[key].leading=size*1.25
    width=A4[0]-92
    def inline(t):
        t=escape(t)
        t=re.sub(r'`([^`]+)`',lambda m:f'<font name="{mono}">{m[1]}</font>',t)
        t=re.sub(r'\*\*([^*]+)\*\*',r'<b>\1</b>',t)
        def link(m):
            u=urlsplit(m[2]);target=m[2]
            if not u.scheme and u.path:
                rel=(SOURCE.parent/u.path).resolve().relative_to(ROOT).as_posix()
                target='https://github.com/iraslav/dsd8-TriSync-DSD/blob/main/'+rel+('#'+u.fragment if u.fragment else '')
            return f'<a href="{target}" color="#1c5e77">{m[1]}</a>'
        return re.sub(r'\[([^\]]+)\]\(([^)]+)\)',link,t)
    def image(path,max_width=width,max_height=175):
        if path.suffix=='.svg':
            tree=ET.fromstring(path.read_bytes())
            css=' '.join(el.text or '' for el in tree.iter() if el.tag.endswith('style'))
            for el in tree.iter():
                for selector,body in re.findall(r'([.\w]+)\s*\{([^}]+)\}',css):
                    if (selector.startswith('.') and selector[1:] in el.get('class','').split()) or selector==el.tag.split('}')[-1]:
                        for part in body.split(';'):
                            if ':' not in part: continue
                            k,v=part.split(':',1); k,v=k.strip(),v.strip()
                            if k=='font':
                                size=re.search(r'(\d+)px',v)
                                if size: el.set('font-size',size[1])
                                el.set('font-family','monospace' if 'monospace' in v else 'sans-serif')
                            else: el.set(k,v)
            doc=fitz.open(stream=ET.tostring(tree),filetype='svg')
            pix=doc[0].get_pixmap(matrix=fitz.Matrix(1.8,1.8),alpha=False)
            data=pix.tobytes('png'); iw,ih=pix.width,pix.height
        else:
            data=path.read_bytes()
            with PILImage.open(BytesIO(data)) as im: iw,ih=im.size
        h=min(max_height,max_width*ih/iw); w=h*iw/ih
        return Image(BytesIO(data),width=w,height=h)
    lines=SOURCE.read_text(encoding='utf-8').splitlines(); story=[]; i=0
    while i<len(lines):
        line=lines[i].strip()
        if not line: i+=1; continue
        if line=='<!-- figure-pair:start -->':
            i+=1; groups=[[],[]]; current=0
            while i<len(lines) and lines[i].strip()!='<!-- figure-pair:end -->':
                item=lines[i].strip()
                if item=='<!-- figure-pair:second -->':
                    current=1
                elif item.startswith('As shown in Figure '):
                    groups[current].append(Paragraph(inline(item),styles['PairBodyDoc']))
                elif item.startswith('!['):
                    _,path=re.match(r'!\[([^]]*)\]\(([^)]+)\)',item).groups()
                    groups[current].append(image((SOURCE.parent/path).resolve(),(width-18)/2,110))
                elif item.startswith('**Figure '):
                    groups[current].append(Paragraph(inline(item),styles['PairCaptionDoc']))
                elif item.startswith('**Source:**'):
                    groups[current].append(Paragraph(inline(item),styles['PairSourceDoc']))
                i+=1
            assert i<len(lines), 'Unclosed report figure pair'
            assert all(groups), 'A report figure pair must contain two figures'
            pair=Table([groups],colWidths=[(width-18)/2]*2,hAlign='LEFT')
            pair.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),9),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0)]))
            story.append(pair); i+=1; continue
        if line=='<!-- pagebreak -->':
            if story and isinstance(story[-1],Spacer): story.pop()
            story.append(PageBreak()); i+=1; continue
        if line.startswith('<!--'):i+=1;continue
        if line.startswith('#'):
            level=len(line)-len(line.lstrip('#')); story.append(Paragraph(inline(line[level:].strip()),styles['Title' if level==1 else 'Heading2' if level==2 else 'Heading3'])); i+=1; continue
        if line.startswith('```'):
            code=[]; i+=1
            while i<len(lines) and not lines[i].startswith('```'): code.append(lines[i]); i+=1
            story += [Preformatted('\n'.join(code),ParagraphStyle(name='Code',fontName=mono,fontSize=7.5,leading=10),maxLineLength=98,splitChars=' ,',newLineChars='    '),Spacer(1,8)]; i+=1; continue
        if line.startswith('!['):
            label,path=re.match(r'!\[([^]]*)\]\(([^)]+)\)',line).groups()
            group=[image((SOURCE.parent/path).resolve()),Spacer(1,5)]; i+=1
            while i<len(lines) and not lines[i].strip():i+=1
            if i<len(lines) and lines[i].strip().startswith('**Figure'):
                group.append(Paragraph(inline(lines[i].strip()),styles['CaptionDoc']));i+=1
            story.append(KeepTogether(group));continue
        if line.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].strip().startswith('|'):
                cells=lines[i].strip().strip('|').split('|')
                if not all(re.fullmatch(r'\s*:?-+:?\s*',c) for c in cells): rows.append([Paragraph(inline(c.strip()),styles['CellDoc']) for c in cells])
                i+=1
            cols=len(rows[0]); assert all(len(row)==cols for row in rows)
            compact_figure_list=rows[0][0].getPlainText()=='Figure'
            table=Table(rows,colWidths=[width/cols]*cols,repeatRows=1,hAlign='LEFT')
            vertical_padding=2 if compact_figure_list else 4
            table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#dcebee')),('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,0),.6,colors.HexColor('#286775')),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#f5f8fa')]),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),vertical_padding),('BOTTOMPADDING',(0,0),(-1,-1),vertical_padding)]))
            story += [table,Spacer(1,9)]; continue
        paragraph=[line]; i+=1
        while i<len(lines) and lines[i].strip() and not lines[i].strip().startswith(('#','|','![','<!--','```')):
            paragraph.append(lines[i].strip()); i+=1
        story.append(Paragraph(inline(' '.join(paragraph)),styles['CaptionDoc' if line.startswith(('**Figure','**Table')) else 'BodyDoc']))
    pdf=OUT/'TrySync_Engineering_Report.pdf'
    def footer(canvas,doc):
        canvas.saveState(); canvas.setFont(font,8); canvas.setFillColor(colors.HexColor('#315569'))
        canvas.drawString(46,26,'TriSync DSD-8 | Sukkur IBA University')
        canvas.drawRightString(A4[0]-46,26,str(doc.page)); canvas.restoreState()
    class ReportDocument(SimpleDocTemplate):
        def afterFlowable(self,flowable):
            if isinstance(flowable,Paragraph) and flowable.style.name=='Heading2':
                title=flowable.getPlainText(); key='heading-'+re.sub(r'\W+','-',title)
                self.canv.bookmarkPage(key); self.canv.addOutlineEntry(title,key,level=0,closed=False)
    ReportDocument(str(pdf),pagesize=A4,rightMargin=46,leftMargin=46,topMargin=38,bottomMargin=44,title='TriSync DSD-8 Comprehensive Engineering Report',author='TriSync DSD-8 project; AI-assisted documentation',subject='DSD-8 engineering report, verification evidence and public demonstration').build(story,onFirstPage=footer,onLaterPages=footer)
    doc=fitz.open(pdf); records=[]
    for n,page in enumerate(doc,1):
        text=page.get_text()
        assert len(text)>100,f'Empty page {n}'
        assert '\ufffd' not in text,f'Unsupported glyph page {n}'
        for block in page.get_text('blocks'): assert 0<=block[1]<block[3]<=A4[1],f'Out-of-page text {n}'
        png=PREVIEW/f'page-{n:02}.png'; page.get_pixmap(matrix=fitz.Matrix(1.2,1.2),alpha=False).save(png)
        records.append(dict(page=n,text_characters=len(text),preview=png.relative_to(ROOT).as_posix()))
    assert 30<=len(doc)<=40,f'Report outside requested range: {len(doc)} pages'
    tiles=[]
    for r in records:
        im=PILImage.open(ROOT/r['preview']).convert('RGB'); im.thumbnail((290,410))
        tile=PILImage.new('RGB',(310,440),'#dcebee'); tile.paste(im,((310-im.width)//2,10)); ImageDraw.Draw(tile).text((10,421),str(r['page']),fill='#173646'); tiles.append(tile)
    for start in range(0,len(tiles),12):
        batch=tiles[start:start+12]; sheet=PILImage.new('RGB',(310*4,440*((len(batch)+3)//4)),'white')
        for j,tile in enumerate(batch): sheet.paste(tile,((j%4)*310,(j//4)*440))
        sheet.save(PREVIEW/f'contact-{start//12+1}.png')
    figures={(SOURCE.parent/ref).resolve().relative_to(ROOT).as_posix():sha((SOURCE.parent/ref).resolve()) for ref in re.findall(r'^!\[[^\]]*\]\(([^)]+)\)',SOURCE.read_text(encoding='utf-8'),re.M)}
    record=dict(pdf=pdf.relative_to(ROOT).as_posix(),pages=len(doc),source=SOURCE.relative_to(ROOT).as_posix(),source_sha256=sha(SOURCE),pdf_sha256=sha(pdf),figure_assets=figures,page_records=records,bookmarks=doc.get_toc(),checks=['30-40 pages','nonempty text','no replacement glyph','text within page bounds','every page rendered','source image hashes retained'])
    write_text(OUT/'engineering-validation.json',json.dumps(record,indent=2)+'\n')
    print(f'PASS: comprehensive report {len(doc)} pages; every page rendered and bounds checked.')


if __name__=='__main__':
    OUT.mkdir(parents=True,exist_ok=True); PREVIEW.mkdir(parents=True,exist_ok=True)
    pdf_report()
    # Resolve all printed page references from the rendered PDF, not estimates.
    import fitz
    for _ in range(5):
        meta=json.loads((OUT/'engineering-validation.json').read_text())
        rows=[['—',title,str(page)] if not re.match(r'^\d+\. ',title) else [*re.match(r'^(\d+)\. (.*)$',title).groups(),str(page)] for _,title,page in meta['bookmarks']]
        contents='| Chapter | Title | Page |\n| --- | --- | ---: |\n'+'\n'.join('| '+' | '.join(row)+' |' for row in rows)
        old=SOURCE.read_text(encoding='utf-8')
        new=re.sub(r'(?<=<!-- contents:start -->).*?(?=<!-- contents:end -->)','\n'+contents+'\n',old,flags=re.S)
        rendered=fitz.open(ROOT/meta['pdf'])
        page_text=[re.sub(r'\s+',' ',p.get_text()) for p in rendered]
        rendered.close()
        def locate(kind,number,title):
            needle=f'{kind} {number} — {title}'
            found=[i+1 for i,text in enumerate(page_text) if needle in text]
            assert len(found)==1,f'{kind} {number} caption page is ambiguous: {found}'
            return str(found[0])
        def index_table(kind,captions):
            rows=[[number,title,locate(kind,number,title)] for number,title in captions]
            return '| '+kind+' | Title | Page |\n| --- | --- | ---: |\n'+'\n'.join('| '+' | '.join(row)+' |' for row in rows)
        figures=[(number,title.rstrip('.')) for number,title in re.findall(r'^\*\*Figure (\d+\.\d+) — (.+?)\.\*\*',old,re.M)]
        tables=[(number,title.rstrip('.')) for number,title in re.findall(r'^\*\*Table (\d+\.\d+) — (.+?)\.\*\*$',old,re.M)]
        assert figures and tables,'Missing caption inventory for report page lists'
        figure_list=index_table('Figure',figures); table_list=index_table('Table',tables)
        new=re.sub(r'(?<=<!-- figure-list:start -->).*?(?=<!-- figure-list:end -->)','\n'+figure_list+'\n',new,flags=re.S)
        new=re.sub(r'(?<=<!-- table-list:start -->).*?(?=<!-- table-list:end -->)','\n'+table_list+'\n',new,flags=re.S)
        if new==old:break
        write_text(SOURCE,new);pdf_report()
    else:raise AssertionError('PDF contents and figure/table page lists did not converge')
    write_text(ROOT/'docs/engineering.html',html_page())
    write_text(ROOT/'docs/review.html',compliance_page())
    print('Built engineering.html and review.html evidence summary.')
