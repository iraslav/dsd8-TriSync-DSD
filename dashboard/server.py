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
from urllib.parse import parse_qs,urlsplit
import webbrowser

ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT))
from scripts.vcd import VCD

RUN_LOCK=threading.Lock()
LIVE_WAVEFORM_SIGNALS={
    'common':(
        ('clk','Clock'),('rst_n','Reset_n'),('cpu_pc','PC'),('cpu_ir','Instruction'),
        ('cpu_state','CPU state'),('cpu_retire','Retire'),('cpu_rf_we','RF write enable'),
        ('cpu_rf_addr','RF destination'),('cpu_rf_data','RF write data'),
        ('cpu_flags','Flags'),('leds','LEDs'),
    ),
    'ldi_add':(('cpu_a','ALU operand A'),('cpu_b','ALU operand B'),('cpu_alu','ALU result')),
    'compare_loop':(('cpu_a','ALU operand A'),('cpu_b','ALU operand B'),('cpu_alu','ALU result')),
    'walkthrough':(
        ('cpu_mem_we','RAM write enable'),('cpu_mem_addr','RAM address'),('cpu_mem_data','RAM write data'),
        ('cpu_io_rd','I/O read'),('cpu_io_wr','I/O write'),('cpu_io_ready','I/O ready'),
        ('cpu_io_port','I/O port'),('cpu_io_wdata','I/O write data'),('cpu_io_rdata','I/O read data'),
    ),
    'interrupt_smoke':(
        ('cpu_mem_we','RAM write enable'),('cpu_mem_addr','RAM address'),('cpu_mem_data','RAM write data'),
        ('cpu_io_rd','I/O read'),('cpu_io_wr','I/O write'),('cpu_io_ready','I/O ready'),
        ('cpu_io_port','I/O port'),('cpu_io_wdata','I/O write data'),('cpu_io_rdata','I/O read data'),
        ('pwm_outputs','PWM A_H/A_L B_H/B_L'),
    ),
}


def gtkwave_executable():
    bundled=ROOT/'tools/iverilog/app/gtkwave/bin'/('gtkwave.exe' if os.name=='nt' else 'gtkwave')
    return str(bundled) if bundled.is_file() else shutil.which('gtkwave')


class DashboardHandler(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs):super().__init__(*args,directory=str(ROOT),**kwargs)
    def json_response(self,status,data):
        raw=json.dumps(data).encode();self.send_response(status);self.send_header('Content-Type','application/json; charset=utf-8');self.send_header('Content-Length',str(len(raw)));self.end_headers();self.wfile.write(raw)
    def do_GET(self):
        path=urlsplit(self.path).path
        if path=='/':
            self.send_response(302);self.send_header('Location','/dashboard/');self.end_headers();return
        elif path=='/api/health':return self.json_response(200,dict(service='TrySync dashboard',engine='fresh Icarus RTL stream + dashboard VCD plots + recorded replay + separate JS teaching model',revision=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()))
        elif path=='/api/run_tests':return self.run_tests() # original endpoint retained
        elif path=='/api/live':return self.live_execution(urlsplit(self.path).query)
        elif path=='/api/waveform':return self.waveform_data(urlsplit(self.path).query)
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

    def live_execution(self,query):
        try:parameters=parse_qs(query,strict_parsing=True)
        except ValueError:return self.json_response(400,dict(error='Invalid live execution query'))
        program=parameters.get('program',[''])[0]
        pace=parameters.get('pace',['normal'])[0]
        if (set(parameters)-{'program','pace'} or any(len(values)!=1 for values in parameters.values()) or
                program not in {'ldi_add','compare_loop','walkthrough','interrupt_smoke'} or pace not in {'fast','normal','slow'}):
            return self.json_response(400,dict(error='Choose a supported program and pace'))
        if not RUN_LOCK.acquire(blocking=False):
            return self.json_response(409,dict(error='Another RTL build or regression is running'))

        process=None
        self.send_response(200)
        self.send_header('Content-Type','text/event-stream; charset=utf-8')
        self.send_header('Cache-Control','no-cache, no-transform')
        self.send_header('Connection','keep-alive')
        self.send_header('X-Accel-Buffering','no')
        self.end_headers()

        def send_event(event):
            raw=json.dumps(event,separators=(',',':')).encode('utf-8')
            self.wfile.write(b'data: '+raw+b'\n\n')
            self.wfile.flush()

        try:
            command=[sys.executable,'scripts/run_live_dashboard.py',program,'--pace',pace]
            process=subprocess.Popen(command,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,bufsize=1)
            complete_event=None
            saw_error=False
            for line in process.stdout:
                try:
                    event=json.loads(line)
                except json.JSONDecodeError:
                    send_event(dict(type='error',message='Live simulator returned an invalid event'))
                    saw_error=True
                    process.terminate()
                    break
                if event.get('type')=='complete':
                    complete_event=event
                    continue
                send_event(event)
                saw_error=saw_error or event.get('type')=='error'
                if event.get('type')=='error':
                    break
            returncode=process.wait(timeout=10)
            if returncode and not saw_error:
                send_event(dict(type='error',message='RTL simulator exited before completing the program'))
            elif not returncode and complete_event is None and not saw_error:
                send_event(dict(type='error',message='RTL simulator ended without a completion record'))
            elif not returncode and complete_event is not None:
                wave_dir=ROOT/'build/dashboard-live'
                vcd=wave_dir/(program+'.vcd')
                layout=wave_dir/(program+'.gtkw')
                if not vcd.is_file() or vcd.stat().st_size==0 or not layout.is_file():
                    send_event(dict(type='error',message='RTL completed but its fresh VCD or GTKWave layout is missing'))
                else:
                    complete_event.update(
                        waveform=f'/build/dashboard-live/{program}.vcd',
                        layout=f'/build/dashboard-live/{program}.gtkw',
                    )
                    send_event(complete_event)
        except (BrokenPipeError,ConnectionResetError):
            if process is not None and process.poll() is None:
                process.terminate()
                process.wait(timeout=5)
        except (OSError,subprocess.SubprocessError) as exc:
            try:send_event(dict(type='error',message='Could not run the RTL simulator: '+str(exc)))
            except (BrokenPipeError,ConnectionResetError):pass
            if process is not None and process.poll() is None:
                process.terminate()
                process.wait(timeout=5)
        finally:
            if process is not None and process.poll() is None:
                process.terminate()
                process.wait(timeout=5)
            RUN_LOCK.release()
            self.close_connection=True

    def waveform_data(self,query):
        try:parameters=parse_qs(query,strict_parsing=True)
        except ValueError:return self.json_response(400,dict(error='Invalid waveform query'))
        program=parameters.get('program',[''])[0]
        if (set(parameters)!={'program'} or len(parameters['program'])!=1 or
                program not in LIVE_WAVEFORM_SIGNALS or program=='common'):
            return self.json_response(400,dict(error='Choose one supported program waveform'))
        vcd_path=ROOT/'build/dashboard-live'/(program+'.vcd')
        if not vcd_path.is_file():
            return self.json_response(404,dict(error='No waveform exists yet; run the selected RTL program first'))
        try:
            capture=VCD(vcd_path)
            signals=[]
            names=LIVE_WAVEFORM_SIGNALS['common']+LIVE_WAVEFORM_SIGNALS[program]
            for name,label in names:
                path='tb_dashboard_live.'+name
                if path not in capture.signals:
                    return self.json_response(500,dict(error='Generated VCD is missing signal '+path))
                code,width,_=capture.signals[path]
                times,values=capture.series[code]
                signals.append(dict(
                    name=name,label=label,width=width,
                    events=[
                        dict(time_ns=round(time*capture.tick_ps/1000,3),value=value)
                        for time,value in zip(times,values)
                    ],
                ))
        except (OSError,ValueError) as exc:
            return self.json_response(500,dict(error='Could not read the generated VCD: '+str(exc)))
        return self.json_response(200,dict(
            program=program,
            duration_ns=round(capture.end*capture.tick_ps/1000,3),
            tick_ps=capture.tick_ps,
            signals=signals,
        ))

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
                executable=gtkwave_executable()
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
