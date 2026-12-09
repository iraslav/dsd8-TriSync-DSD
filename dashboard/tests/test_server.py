"""Meaningful routing and failure-path checks; live RTL is checked by the browser test."""
from http.server import ThreadingHTTPServer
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
        with urlopen(self.base+'/') as r:self.assertTrue(r.url.endswith('/dashboard/'));self.assertIn(b'Recorded RTL replay',r.read())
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
        finally:RUN_LOCK.release()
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
