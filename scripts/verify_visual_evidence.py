#!/usr/bin/env python3
"""Audit every retained GUI/browser PNG against its real source manifest.

Requires Pillow. Contact sheets are review aids, never engineering measurements.
The source screenshots are not edited. Run after browser/wave capture and build.
"""
from datetime import datetime, timezone
import gzip
import hashlib
import json
from pathlib import Path
import re
import zipfile
from PIL import Image, ImageChops, ImageDraw

from vcd import VCD
from wave_views import render
from build_evidence import pwm_counts, pwm_duty_sweep_counts

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'build/visual-review'
RECORD = ROOT / 'docs/evidence/final-session/visual-audit.json'


def sha(path, normalized=False):
    raw = path.read_bytes()
    normalize_text = normalized or path.suffix.lower() in {
        '.asm','.css','.gtkw','.hex','.html','.js','.json','.log','.md',
        '.mjs','.ps1','.py','.sh','.svg','.tcl','.trace','.tsv','.txt',
        '.v','.ys',
    }
    return hashlib.sha256(raw.replace(b'\r\n', b'\n') if normalize_text else raw).hexdigest()


def contacts(items, prefix):
    for start in range(0, len(items), 6):
        sheet = Image.new('RGB', (2200, 1500), '#dae5eb')
        draw = ImageDraw.Draw(sheet)
        for i, (title, path) in enumerate(items[start:start+6]):
            with Image.open(path) as image:
                thumb = image.convert('RGB'); thumb.thumbnail((1080, 450))
            x, y = (i % 2)*1100+10, (i//2)*500+35
            sheet.paste(thumb, (x, y)); draw.text((x, y-25), title, fill='black')
        sheet.save(OUT / f'{prefix}-{start//6+1}.png')


def png(path):
    with Image.open(path) as image:
        image.verify()
    with Image.open(path) as image:
        assert image.format == 'PNG' and min(image.size) >= 150, str(path)
        assert image.convert('L').getextrema()[1]-image.convert('L').getextrema()[0] > 80, str(path)+' blank'
        return list(image.size)


def waves():
    records = []; items = []; seen = set(); cache = {}
    manifest = json.loads((ROOT/'docs/assets/screenshots/manifest.json').read_text())
    for key, row in manifest['waveforms'].items():
        source = ROOT/row['source']; raw = gzip.decompress(source.read_bytes())
        assert sha(source) == row['archive_sha256'], key+' archive'
        assert hashlib.sha256(raw).hexdigest() == row['vcd_sha256'], key+' VCD'
        assert (ROOT/row['testbench']).is_file() and row['command'].startswith('python scripts/run_wave.py ')
        for file, h in row['rtl_sources'].items():
            assert sha(ROOT/file, True) == h, key+' stale RTL '+file
        v = cache.setdefault(row['source'], VCD(source)) if row['source'] not in cache else cache[row['source']]
        spec = row['view']; assert spec['title'].strip() and spec['end_ns'] > spec['start_ns']
        paths = [spec['capture']+'.'+s+v.signals[spec['capture']+'.'+s][2] for s in spec['signals']]
        screen = row['screenshot']; assert paths == screen['signals'], key+' wrong signal labels'
        svg = ROOT/row['svg']
        assert sha(svg, True) == row['svg_sha256'] and svg.read_text(encoding='utf-8') == render(v, spec), key+' plot'
        full, detail = ROOT/screen['file'], ROOT/screen['detail_file']
        assert sha(full) == screen['sha256'] and sha(detail) == screen['detail_sha256'], key+' PNG hashes'
        assert png(full) == screen['pixels']; png(detail)
        with Image.open(full) as original, Image.open(detail) as crop:
            assert ImageChops.difference(original.crop(screen['crop_box']).convert('RGB'), crop.convert('RGB')).getbbox() is None, key+' crop'
        lo, hi = [round(spec[k]*1000/v.tick_ps) for k in ('start_ns', 'end_ns')]
        activity = {s: sum(lo <= t <= hi for t in v.events(spec['capture']+'.'+s)[0]) for s in spec['signals']}
        if key in ('pwm-duty-0', 'pwm-duty-255'):
            # A constant output is the expected boundary measurement, not an
            # empty window. The independent full-period recount below checks it.
            assert activity.get('clk', 0) >= 500, key+' missing measured clock interval'
        else:
            assert any(n > 0 for s, n in activity.items() if s not in ('clk', 'rst_n')), key+' empty/constant window'
        records.append(dict(feature=key, title=spec['title'], source=row['source'], command=row['command'], pngs=[screen['file'],screen['detail_file']], signal_events_in_window=activity, status='PASS'))
        items.append((key+' — '+spec['title'], detail)); seen.update((full, detail))
    actual = set((ROOT/'docs/assets/screenshots').glob('*.png'))
    assert actual == seen, 'Unmanifested or missing waveform screenshots: '+str(actual ^ seen)
    measurements = json.loads((ROOT/'docs/evidence/final-session/measurements.json').read_text())
    assert pwm_counts(VCD(ROOT/'docs/evidence/final-session/waves/tb_pwm_demo.vcd.gz'),'tb_pwm_demo','dut') == measurements['pwm']
    assert pwm_duty_sweep_counts(VCD(ROOT/'docs/evidence/final-session/waves/tb_pwm_duty_sweep.vcd.gz')) == measurements['pwm_sweep']
    contacts(items, 'waveforms')
    return records, len(seen)


def browser():
    manifest = json.loads((ROOT/'dashboard/screenshots/manifest.json').read_text())
    archived = set(manifest.get('archived_sources', []))
    assert archived <= manifest['sources'].keys(), 'Unmanifested archived browser source'
    if archived:
        with zipfile.ZipFile(ROOT/manifest['source_archive']) as archive:
            assert sorted(archive.namelist()) == sorted(archived), 'Browser source archive inventory mismatch'
            for file in archived:
                digest = hashlib.sha256(archive.read(file)).hexdigest()
                assert digest == manifest['sources'][file], 'Archived browser source hash mismatch: '+file
    for file, h in manifest['sources'].items():
        if file not in archived:
            assert sha(ROOT/file) == h, 'Browser source changed after capture: '+file
    assert manifest['console_errors'] == manifest['failed_requests'] == []
    seen=set(); items=[]; rows=[]
    for row in manifest['screenshots']:
        p=ROOT/row['file']; assert sha(p)==row['sha256'], row['file']
        size=png(p); assert row['width']-20 <= size[0] <= row['width'], row['file']+' viewport mismatch'
        assert re.match(r'http://127\.0\.0\.1:\d+/dashboard/', row['url'])
        assert row['observed'] and row['title']
        seen.add(p);items.append((row['title'],p));rows.append(dict(file=row['file'],pixels=size,status='PASS'))
    assert seen==set((ROOT/'dashboard/screenshots').glob('*.png')), 'Missing browser screenshot provenance'
    contacts(items, 'dashboard')
    return rows


def schematic_crops():
    rows=json.loads((ROOT/'docs/assets/schematics/print/manifest.json').read_text())
    for row in rows.values():
        assert sha(ROOT/row['source'],True)==row['source_sha256']
        assert sha(ROOT/row['file'])==row['sha256'];png(ROOT/row['file'])
        assert row['selected_label'] and row['selected_label'] in row['labels']
        try:
            import fitz
        except ImportError:
            continue
        doc=fitz.open(ROOT/row['source'])
        pix=doc[0].get_pixmap(matrix=fitz.Matrix(2,2),clip=fitz.Rect(row['clip_points']),alpha=False)
        assert hashlib.sha256(pix.tobytes('png')).hexdigest()==row['sha256'],'Schematic crop divergence'
    return len(rows)


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    wave_rows, n = waves(); browser_rows = browser();crop_count=schematic_crops()
    record=dict(checked_utc=datetime.now(timezone.utc).isoformat(),waveform_views=len(wave_rows),waveform_pngs=n,browser_pngs=len(browser_rows),schematic_crops=crop_count,waveforms=wave_rows,browser=browser_rows,checks=['PNG decode/dimensions/contrast','all PNGs covered by manifests','raw/archive/image hashes','current normalized RTL hashes','exact crop pixels','exact VCD SVG re-renders and signal names','non-clock activity inside selected windows (constant zero/full duty explicitly recounted)','PWM period/duty/dead-time recounted','browser source hashes, URL, state, console/network results','synthesis crop source/image hashes (exact SVG clip rerender when PyMuPDF available)'],contact_sheets='build/visual-review/',status='PASS')
    RECORD.write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
    print(f'PASS: {len(wave_rows)} actual GTKWave views / {n} PNGs; {len(browser_rows)} browser PNGs; all provenance, source, signal, crop and activity checks.')
