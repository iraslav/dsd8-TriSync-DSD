#!/usr/bin/env python3
"""Loopback-only project dashboard; real RTL command endpoint and static evidence."""
import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import threading
from urllib.parse import urlsplit
import webbrowser

ROOT=Path(__file__).resolve().parent.parent
RUN_LOCK=threading.Lock()


class DashboardHandler(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs):super().__init__(*args,directory=str(ROOT),**kwargs)
    def json_response(self,status,data):
        raw=json.dumps(data).encode();self.send_response(status);self.send_header('Content-Type','application/json; charset=utf-8');self.send_header('Content-Length',str(len(raw)));self.end_headers();self.wfile.write(raw)
    def do_GET(self):
        path=urlsplit(self.path).path
        if path=='/':
            self.send_response(302);self.send_header('Location','/dashboard/');self.end_headers();return
        elif path=='/api/health':return self.json_response(200,dict(service='TrySync dashboard',engine='recorded Icarus replay + separate JS teaching model',revision=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()))
        elif path=='/api/run_tests':return self.run_tests() # original endpoint retained
        elif path=='/favicon.ico':self.path='/dashboard/static/favicon.svg'
        # Original /style.css and /app.js URLs are kept for legacy launch links.
        elif path in ['/style.css','/app.js']:self.path='/web'+path
        return super().do_GET()
    def do_POST(self):
        path=urlsplit(self.path).path
        if path=='/api/run_tests':return self.run_tests()
        if path=='/api/open-gtkwave':return self.open_gtkwave()
        return self.json_response(404,dict(error='Unknown endpoint'))
    def run_tests(self):
        if not RUN_LOCK.acquire(blocking=False):return self.json_response(409,dict(success=False,error='A regression is already running'))
        try:
            try:
                p=subprocess.run([sys.executable,'scripts/run_all.py'],cwd=ROOT,capture_output=True,text=True,timeout=240)
                self.json_response(200,dict(success=p.returncode==0,returncode=p.returncode,stdout=p.stdout,stderr=p.stderr,command='python scripts/run_all.py'))
            except subprocess.TimeoutExpired:
                self.json_response(504,dict(success=False,error='RTL command exceeded 240 seconds'))
        finally:RUN_LOCK.release()

    def open_gtkwave(self):
        if not RUN_LOCK.acquire(blocking=False):
            return self.json_response(409,dict(success=False,error='Another RTL build or regression is running'))
        try:
            command=[sys.executable,'scripts/run_wave.py','tb_pwm_demo','--no-view']
            try:
                result=subprocess.run(command,cwd=ROOT,capture_output=True,text=True,timeout=180)
                if result.returncode:
                    return self.json_response(500,dict(success=False,error='PWM testbench failed; GTKWave was not opened',stdout=result.stdout,stderr=result.stderr))
                vcd=ROOT/'sim/waves/tb_pwm_demo.vcd'
                layout=ROOT/'sim/waves/PWM_Two_Channel.gtkw'
                if not vcd.is_file() or not layout.is_file():
                    return self.json_response(500,dict(success=False,error='PWM testbench did not produce the expected VCD/layout'))
                zoom=ROOT/'build/gtkwave/pwm_demo_zoom.tcl'
                zoom.parent.mkdir(parents=True,exist_ok=True)
                zoom.write_text('gtkwave::setZoomRangeTimes 125000 385000\n',encoding='utf-8')
                bundled=ROOT/'tools/iverilog/app/gtkwave/bin'/('gtkwave.exe' if os.name=='nt' else 'gtkwave')
                executable=str(bundled) if bundled.is_file() else shutil.which('gtkwave')
                if not executable:
                    return self.json_response(503,dict(success=False,error='GTKWave was not found in the bundled tools or PATH'))
                process=subprocess.Popen([executable,str(vcd),str(layout),'-S',str(zoom)],cwd=ROOT,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
                return self.json_response(200,dict(success=True,message='Fresh PWM RTL simulation opened in GTKWave',waveform='sim/waves/tb_pwm_demo.vcd',layout='sim/waves/PWM_Two_Channel.gtkw',pid=process.pid,simulation=result.stdout.strip()))
            except subprocess.TimeoutExpired:
                return self.json_response(504,dict(success=False,error='PWM testbench exceeded 180 seconds; GTKWave was not opened'))
            except OSError as exc:
                return self.json_response(500,dict(success=False,error='Could not run the PWM testbench or open GTKWave: '+str(exc)))
        finally:
            RUN_LOCK.release()


def main(argv=None):
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--port',type=int,default=8080);ap.add_argument('--no-browser',action='store_true');a=ap.parse_args(argv)
    port=a.port
    while True:
        try:server=ThreadingHTTPServer(('127.0.0.1',port),DashboardHandler);break
        except OSError:
            if a.port==0:raise
            port+=1
            if port>a.port+20:raise
    url=f'http://127.0.0.1:{server.server_address[1]}/'
    print('TrySync dashboard: '+url,flush=True)
    if not a.no_browser:webbrowser.open(url)
    try:server.serve_forever()
    except KeyboardInterrupt:pass
    finally:server.server_close()


if __name__=='__main__':main()
