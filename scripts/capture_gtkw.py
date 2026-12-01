"""Optional Windows GUI capture. Grab only our GTKWave client, never the desktop.

Requires interactive Windows, GTKWave and Pillow >=11.2.1. The VCD/SVG
evidence pipeline works independently of these GUI dependencies.
"""
import argparse
import ctypes as ct
from ctypes import wintypes as wt
import gzip
import hashlib
import json
import subprocess
import time

from build_evidence import WAVES, ROOT, dump, require
from run_wave import tool
from vcd import VCD
from wave_views import VIEWS, scope


def grab(view):
    from PIL import ImageGrab
    spec = VIEWS[view]; name=spec['capture']; work=ROOT/'build/viewer'
    work.mkdir(parents=True,exist_ok=True)
    raw=gzip.decompress((WAVES/(name+'.vcd.gz')).read_bytes())
    source=work/(name+'.vcd'); source.write_bytes(raw)
    v=VCD(source,header_only=True); base=scope(name)+'.'
    paths=[base+s+v.signals[base+s][2] for s in spec['signals']]
    layout=work/(view+'.gtkw')
    layout.write_text('\n'.join(['[size] 1230 650','[pos] 0 0','[sst_width] 180','[sst_expanded] 0','@22',*paths])+'\n')
    # GTKWave Tcl takes base dump time units, not displayed ns.
    script=work/(view+'.tcl'); start,end=[round(spec[k]*1000/v.tick_ps) for k in ('start_ns','end_ns')]
    script.write_text(f'gtkwave::setZoomRangeTimes {start} {end}\n')
    p=subprocess.Popen([tool(ROOT,'gtkwave'),str(source),str(layout),'-S',str(script)],cwd=work)
    user=ct.windll.user32; found=[]
    @ct.WINFUNCTYPE(wt.BOOL,wt.HWND,wt.LPARAM)
    def window(hwnd,unused):
        pid=wt.DWORD(); user.GetWindowThreadProcessId(hwnd,ct.byref(pid))
        title=ct.create_unicode_buffer(512); user.GetWindowTextW(hwnd,title,len(title))
        if pid.value==p.pid and user.IsWindowVisible(hwnd) and name in title.value:
            found.append(hwnd)
        return True
    try:
        for _ in range(50):
            if p.poll() is not None: raise RuntimeError(f'GTKWave exited {p.returncode}')
            user.EnumWindows(window,0)
            if found: break
            time.sleep(.12)
        require(found,'No GTKWave window available')
        hwnd=found[0]; user.ShowWindow(hwnd,9); user.SetWindowPos(hwnd,0,8,8,1240,650,0x0040)
        time.sleep(1); image=ImageGrab.grab(window=hwnd)
        require(image.convert('L').getextrema()[1]-image.convert('L').getextrema()[0]>100,'Blank GTKWave window')
        png=WAVES/(view+'-gtkw.png'); image.save(png)
        return dict(view=view,source=name,vcd_sha256=hashlib.sha256(raw).hexdigest(),
                    png_sha256=hashlib.sha256(png.read_bytes()).hexdigest(),signals=paths)
    finally:
        p.terminate(); p.wait(timeout=5)


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('views',nargs='+',choices=VIEWS)
    manifest=WAVES/'screenshots.json'
    records=json.loads(manifest.read_text()) if manifest.exists() else {}
    for key in ap.parse_args().views:
        records[key]=grab(key); dump(manifest,records); print('Captured:',key)
