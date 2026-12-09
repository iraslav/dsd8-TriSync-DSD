#!/usr/bin/env python3
"""Enlarge exact regions of retained Yosys graphs for readable report figures.

This crops/rasterizes existing SVG geometry; it never redraws connections.
Full vectors remain the authority. Requires PyMuPDF.
"""
import hashlib
import json
from pathlib import Path
import re
from xml.etree import ElementTree as ET
import fitz

ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'docs/assets/schematics/print'
SELECTIONS={'dsd8_cpu':'u_alu','alu':'$add','register_file':'$memrd','pwm_controller':'u_pwm_a','uart':'tx_busy'}


def sha(p):
    raw=p.read_bytes()
    if p.suffix.lower()=='.svg':raw=raw.replace(b'\r\n',b'\n')
    return hashlib.sha256(raw).hexdigest()


def build():
    OUT.mkdir(parents=True,exist_ok=True);rows={}
    for top,label in SELECTIONS.items():
        source=ROOT/'docs/assets/schematics'/(top+'.svg');tree=ET.fromstring(source.read_bytes())
        graph=next(g for g in tree if g.get('class')=='graph')
        tx,ty=map(float,re.search(r'translate\(([-\d.]+) ([-\d.]+)\)',graph.get('transform')).groups())
        node=next(g for g in graph if g.get('class')=='node' and any(t.text==label for t in g if t.tag.endswith('text')))
        texts=[t for t in node if t.tag.endswith('text')];xs=[float(t.get('x'))+tx for t in texts];ys=[float(t.get('y'))+ty for t in texts]
        doc=fitz.open(source);page=doc[0]
        clip=fitz.Rect(min(xs)-180,min(ys)-60,max(xs)+180,max(ys)+60)&page.rect
        image=OUT/(top+'-detail.png');page.get_pixmap(matrix=fitz.Matrix(2,2),clip=clip,alpha=False).save(image)
        rows[top]=dict(source=source.relative_to(ROOT).as_posix(),source_sha256=sha(source),selected_node=node.get('id'),selected_label=label,labels=[t.text for t in texts],clip_points=list(clip),file=image.relative_to(ROOT).as_posix(),sha256=sha(image),method='PyMuPDF 2x raster of exact SVG clip; no geometry or labels changed')
    (OUT/'manifest.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8',newline='\n')
    print('PASS: five readable exact Yosys graph crops with source/clip/image provenance.')


if __name__=='__main__':build()
