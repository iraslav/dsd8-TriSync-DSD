"""Meaningful routing and failure-path checks; live RTL is checked by the browser test."""
from http.server import ThreadingHTTPServer
from io import StringIO
import json
import os
from pathlib import Path
import tempfile
import threading
import unittest
from urllib.error import HTTPError
from urllib.request import Request,urlopen
import subprocess
from types import SimpleNamespace
from unittest.mock import ANY,patch

from dashboard.server import DashboardHandler,RUN_LOCK


class DashboardHTTP(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server=ThreadingHTTPServer(('127.0.0.1',0),DashboardHandler)
        cls.thread=threading.Thread(target=cls.server.serve_forever,daemon=True);cls.thread.start()
        cls.base=f'http://127.0.0.1:{cls.server.server_port}'
    @classmethod
    def tearDownClass(cls):cls.server.shutdown();cls.server.server_close();cls.thread.join()
    def test_root_redirect_resolves_relative_assets(self):
        with urlopen(self.base+'/') as r:self.assertTrue(r.url.endswith('/dashboard/'));self.assertIn(b'Live RTL simulator',r.read())
        with urlopen(self.base+'/dashboard/guide.html') as r:
            guide=r.read()
        self.assertIn(b'<title>Dashboard guide | TrySync DSD-8</title>',guide)
        self.assertIn(b'python run_dashboard.py',guide)
        with urlopen(self.base+'/dashboard/') as r:
            self.assertIn(b'href="guide.html">Dashboard guide</a>',r.read())
        for p in ['/dashboard/static/app.js','/dashboard/assets/replay.json','/web/app.js','/docs/STANDARD_IO.md','/rtl/alu.v','/api/health','/favicon.ico']:
            with self.subTest(p=p),urlopen(self.base+p) as r:self.assertEqual(r.status,200)
    def test_failure_cannot_be_reported_as_pass(self):
        with patch('dashboard.server.subprocess.run',return_value=subprocess.CompletedProcess([],1,'FAIL actual test','compiler error')):
            with urlopen(self.base+'/api/run_tests') as r:j=json.load(r)
        self.assertFalse(j['success']);self.assertEqual(j['returncode'],1);self.assertIn('compiler error',j['stderr'])
    def test_concurrent_build_is_rejected(self):
        RUN_LOCK.acquire()
        try:
            for endpoint in ['/api/run_tests','/api/open-gtkwave']:
                with self.subTest(endpoint=endpoint),self.assertRaises(HTTPError) as e:
                    urlopen(Request(self.base+endpoint,method='POST'))
                self.assertEqual(e.exception.code,409)
                e.exception.close()
            with self.assertRaises(HTTPError) as e:
                urlopen(self.base+'/api/live?program=ldi_add')
            self.assertEqual(e.exception.code,409);e.exception.close()
        finally:RUN_LOCK.release()
    def test_live_endpoint_streams_simulator_events_and_releases_lock(self):
        events=[
            {'type':'status','message':'Fresh RTL simulation running'},
            {'type':'cycle','cycle':1,'pc':'000','ir':'1205'},
            {'type':'complete','cycles':1,'halted':True},
        ]
        process=SimpleNamespace(stdout=StringIO(''.join(json.dumps(e)+'\n' for e in events)),
                               wait=lambda timeout:0,poll=lambda:0)
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);wave_dir=root/'build/dashboard-live';wave_dir.mkdir(parents=True)
            vcd=wave_dir/'ldi_add.vcd';layout=wave_dir/'ldi_add.gtkw'
            vcd.write_text('$enddefinitions $end\n',encoding='ascii');layout.write_text('[timestart] 0\n',encoding='ascii')
            with patch('dashboard.server.ROOT',root),patch('dashboard.server.subprocess.Popen',return_value=process) as launch:
                with urlopen(self.base+'/api/live?program=ldi_add&pace=fast') as response:
                    self.assertEqual(response.headers.get_content_type(),'text/event-stream')
                    received=[json.loads(line[6:]) for line in response.read().decode().splitlines() if line.startswith('data: ')]
        self.assertEqual(received[:2],events[:2])
        self.assertEqual(received[-1]['type'],'complete')
        self.assertEqual(received[-1]['waveform'],'/build/dashboard-live/ldi_add.vcd')
        self.assertEqual(received[-1]['layout'],'/build/dashboard-live/ldi_add.gtkw')
        launch.assert_called_once_with([ANY,'scripts/run_live_dashboard.py','ldi_add','--pace','fast'],
                                       cwd=root,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,bufsize=1)
        self.assertFalse(RUN_LOCK.locked())

    def test_waveform_api_returns_real_selected_vcd_transitions(self):
        vcd_text='''$timescale 1ns $end
$scope module tb_dashboard_live $end
$var wire 1 A clk $end
$var wire 1 B rst_n $end
$var wire 9 C cpu_pc [8:0] $end
$var wire 16 D cpu_ir [15:0] $end
$var wire 3 E cpu_state [2:0] $end
$var wire 1 F cpu_retire $end
$var wire 1 G cpu_rf_we $end
$var wire 3 H cpu_rf_addr [2:0] $end
$var wire 8 I cpu_rf_data [7:0] $end
$var wire 4 J cpu_flags [3:0] $end
$var wire 8 K leds [7:0] $end
$var wire 8 L cpu_a [7:0] $end
$var wire 8 M cpu_b [7:0] $end
$var wire 8 N cpu_alu [7:0] $end
$upscope $end
$enddefinitions $end
#0
0A
0B
b000000000 C
b0000000000000000 D
b000 E
0F
0G
b000 H
b00000000 I
b0000 J
b00000000 K
b00000000 L
b00000000 M
b00000000 N
#5
1A
1B
b000000001 C
b0001001000000101 D
b001 E
1F
1G
b001 H
b00000101 I
b0000 J
b00000101 K
b00000101 L
b00000011 M
b00001000 N
#10
0A
'''
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);wave_dir=root/'build/dashboard-live';wave_dir.mkdir(parents=True)
            (wave_dir/'ldi_add.vcd').write_text(vcd_text,encoding='ascii')
            with patch('dashboard.server.ROOT',root):
                with urlopen(self.base+'/api/waveform?program=ldi_add') as response:
                    self.assertEqual(response.status,200);result=json.load(response)
        self.assertEqual(result['program'],'ldi_add')
        self.assertEqual(result['duration_ns'],10)
        pc=next(signal for signal in result['signals'] if signal['name']=='cpu_pc')
        self.assertEqual(pc['events'],[{'time_ns':0.0,'value':'000000000'},{'time_ns':5.0,'value':'000000001'}])
        self.assertIn('ALU result',[signal['label'] for signal in result['signals']])
        with self.assertRaises(HTTPError) as error:urlopen(self.base+'/api/waveform?program=common')
        self.assertEqual(error.exception.code,400);error.exception.close()
    def test_live_endpoint_rejects_unknown_program_and_pace(self):
        for query in ('program=../rtl/alu.v','program=ldi_add&pace=turbo','program=ldi_add&program=walkthrough'):
            with self.subTest(query=query),patch('dashboard.server.subprocess.Popen') as launch:
                with self.assertRaises(HTTPError) as error:urlopen(self.base+'/api/live?'+query)
                self.assertEqual(error.exception.code,400);error.exception.close();launch.assert_not_called()
    def test_open_gtkwave_runs_fresh_pwm_bench_and_opens_its_vcd(self):
        platforms=(os.name,'posix' if os.name=='nt' else 'nt')
        for platform_name in platforms:
            with self.subTest(platform=platform_name),tempfile.TemporaryDirectory() as directory:
                root=Path(directory);vcd=root/'sim/waves/tb_pwm_demo.vcd';layout=root/'sim/waves/PWM_Two_Channel.gtkw'
                executable_name='gtkwave.exe' if platform_name=='nt' else 'gtkwave'
                executable=root/'tools/iverilog/app/gtkwave/bin'/executable_name
                zoom=root/'build/gtkwave/pwm_demo_zoom.tcl'
                vcd.parent.mkdir(parents=True,exist_ok=True);executable.parent.mkdir(parents=True,exist_ok=True)
                executable.touch();vcd.touch();layout.touch()
                with patch('dashboard.server.os',SimpleNamespace(name=platform_name)),patch('dashboard.server.ROOT',root),patch('dashboard.server.subprocess.run',return_value=subprocess.CompletedProcess([],0,'PASS: tb_pwm_demo\n','')) as run,patch('dashboard.server.subprocess.Popen',return_value=SimpleNamespace(pid=4321)) as launch:
                    with urlopen(Request(self.base+'/api/open-gtkwave',method='POST')) as response:result=json.load(response)
                self.assertTrue(result['success']);self.assertEqual(result['pid'],4321)
                run.assert_called_once_with([ANY,'scripts/run_wave.py','tb_pwm_demo','--no-view'],cwd=root,capture_output=True,text=True,timeout=180)
                self.assertEqual(zoom.read_text(encoding='utf-8'),'gtkwave::setZoomRangeTimes 125000 385000\n')
                launch.assert_called_once_with([str(executable),str(vcd),str(layout),'-S',str(zoom)],cwd=root,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    def test_failed_pwm_bench_does_not_open_gtkwave(self):
        with patch('dashboard.server.subprocess.run',return_value=subprocess.CompletedProcess([],1,'','PWM assertion failed')) as run,patch('dashboard.server.subprocess.Popen') as launch:
            with self.assertRaises(HTTPError) as error:urlopen(Request(self.base+'/api/open-gtkwave',method='POST'))
        self.assertEqual(error.exception.code,500);error.exception.close();run.assert_called_once();launch.assert_not_called()
    def test_missing_iverilog_is_reported_and_does_not_open_gtkwave(self):
        with patch('dashboard.server.subprocess.run',return_value=subprocess.CompletedProcess([],1,'','iverilog not found on PATH or under tools/iverilog/app')) as run,patch('dashboard.server.subprocess.Popen') as launch:
            with self.assertRaises(HTTPError) as error:urlopen(Request(self.base+'/api/open-gtkwave',method='POST'))
        self.assertEqual(error.exception.code,500)
        self.assertIn('iverilog not found',json.loads(error.exception.read())['stderr'])
        error.exception.close();run.assert_called_once();launch.assert_not_called()
    def test_missing_gtkwave_is_reported_after_successful_pwm_simulation(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);(root/'sim/waves').mkdir(parents=True)
            (root/'sim/waves/tb_pwm_demo.vcd').touch();(root/'sim/waves/PWM_Two_Channel.gtkw').touch()
            with patch('dashboard.server.ROOT',root),patch('dashboard.server.subprocess.run',return_value=subprocess.CompletedProcess([],0,'PASS: tb_pwm_demo\n','')) as run,patch('dashboard.server.shutil.which',return_value=None),patch('dashboard.server.subprocess.Popen') as launch:
                with self.assertRaises(HTTPError) as error:urlopen(Request(self.base+'/api/open-gtkwave',method='POST'))
        self.assertEqual(error.exception.code,503)
        self.assertIn('GTKWave was not found',json.loads(error.exception.read())['error'])
        error.exception.close();run.assert_called_once();launch.assert_not_called()


if __name__=='__main__':unittest.main()
