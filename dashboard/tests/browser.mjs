// Real local server + Chrome/Edge, interactive controls, live RTL command and captures.
import {spawn,execFileSync} from 'node:child_process';
import {mkdir,mkdtemp,rm,writeFile,readFile} from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {once} from 'node:events';
import {createHash} from 'node:crypto';
import assert from 'node:assert/strict';
const root=fileURLToPath(new URL('../../',import.meta.url));
const out=path.join(root,'dashboard/screenshots');await mkdir(out,{recursive:true});
const work=path.join(root,'build/dashboard-browser');await mkdir(work,{recursive:true});
const profile=await mkdtemp(path.join(work,'profile-'));
const server=spawn('python',['run_dashboard.py','--port','0','--no-browser'],{cwd:root,stdio:['ignore','pipe','pipe']});
const serverDone=once(server,'exit');let browser,sock,browserDone;const pending=new Map();let seq=0;
const timer=setTimeout(()=>{browser?.kill();server.kill();},180000);
try{
 let message='';for await(const chunk of server.stdout){message+=chunk;if(message.includes('http://127.0.0.1:'))break;}
 const base=message.match(/http:\/\/127\.0\.0\.1:\d+\//)?.[0];assert.ok(base,'No server startup URL');
 browser=spawn(process.argv[2]||'chromium',['--headless=new','--disable-gpu','--no-first-run','--disable-background-networking','--remote-debugging-port=0',`--user-data-dir=${profile}`,'about:blank'],{stdio:['ignore','ignore','pipe']});browserDone=once(browser,'exit');
 message='';for await(const chunk of browser.stderr){message+=chunk;if(/DevTools listening on ws:\/\/127\.0\.0\.1:\d+/.test(message))break;}
 const port=message.match(/ws:\/\/127\.0\.0\.1:(\d+)\//)?.[1];assert.ok(port);
 const targets=await(await fetch(`http://127.0.0.1:${port}/json/list`)).json();sock=new WebSocket(targets.find(t=>t.type==='page').webSocketDebuggerUrl);
 await new Promise((ok,fail)=>{sock.onopen=ok;sock.onerror=fail;});
 sock.onmessage=({data})=>{const m=JSON.parse(data);if(m.id&&pending.has(m.id)){const[ok,fail]=pending.get(m.id);pending.delete(m.id);m.error?fail(Error(m.error.message)):ok(m.result);}else if(m.method==='Page.loadEventFired'&&pending.has('load')){pending.get('load')[0]();pending.delete('load');}};
 const call=(method,params={})=>new Promise((ok,fail)=>{const id=++seq;pending.set(id,[ok,fail]);sock.send(JSON.stringify({id,method,params}));});
 async function evaluate(expression){const r=await call('Runtime.evaluate',{expression,awaitPromise:true,returnByValue:true});assert.ok(!r.exceptionDetails,JSON.stringify(r.exceptionDetails));return r.result.value;}
 async function wait(expression){for(let i=0;i<300;i++){if(await evaluate(expression))return;await new Promise(ok=>setTimeout(ok,100));}throw Error('Wait failed: '+expression);}
 async function open(url){const loaded=new Promise(ok=>pending.set('load',[ok]));await call('Page.navigate',{url});await loaded;}
 const rows=[];
 async function capture(name,width,state){
   await evaluate(`(async()=>{for(const i of document.images)i.loading='eager';await Promise.all([...document.images].map(i=>i.decode()))})()`);
   const dimensions=await evaluate(`({width:document.documentElement.clientWidth,page:document.documentElement.scrollWidth,url:location.href})`);assert.ok(dimensions.page<=dimensions.width,JSON.stringify(dimensions));
   const{data}=await call('Page.captureScreenshot',{format:'png'});const raw=Buffer.from(data,'base64'),file=`dashboard/screenshots/${name}.png`;await writeFile(path.join(root,file),raw);
   rows.push({file,url:dimensions.url,width,observed:state,sha256:createHash('sha256').update(raw).digest('hex')});
 }
 await call('Page.enable');await call('Emulation.setDeviceMetricsOverride',{width:1600,height:1100,deviceScaleFactor:1,mobile:false});await open(base);await wait('window.dashboardReady===true');
 await evaluate(`document.getElementById('instruction').click()`);assert.equal(await evaluate('dashboardState.edge.registers[1]'),5);
 await evaluate(`document.getElementById('finish').click()`);assert.deepEqual(await evaluate('[dashboardState.edge.registers[3],dashboardState.retired,dashboardState.edge.state_after]'),[8,4,'HALTED']);
 await capture('processor-add',1600,await evaluate('dashboardState'));
 await evaluate(`document.getElementById('program').value='walkthrough';document.getElementById('program').dispatchEvent(new Event('change'));document.getElementById('finish').click()`);
 assert.deepEqual(await evaluate('[dashboardState.memory[42],dashboardState.edge.leds,dashboardState.retired]'),[5,'05',14]);
 await capture('memory-io',1600,await evaluate('dashboardState'));
 await evaluate(`document.getElementById('program').value='interrupt_smoke';document.getElementById('program').dispatchEvent(new Event('change'));document.getElementById('finish').click()`);
 assert.deepEqual(await evaluate('[dashboardState.edge.leds,dashboardState.retired,dashboardState.memory.slice(240,251)]'),['A5',75,[16,0,6,0,1,24,0,9,0,2,3]]);
 await evaluate(`document.getElementById('tab-peripherals').click()`);
 assert.deepEqual(await evaluate(`(()=>{const image=document.querySelector('#peripherals .wave-preview img'),button=document.getElementById('open-gtkwave'),cards=document.querySelector('#peripherals .cards'),pwm=cards.firstElementChild;return [image.complete&&image.naturalWidth>0,button.textContent.includes('GTKWave'),getComputedStyle(document.querySelector('#peripherals .wave-figure')).display,getComputedStyle(cards).gridTemplateColumns.split(' ').length,getComputedStyle(pwm).gridColumnEnd]})()`),[true,true,'grid',2,'-1']);
 await capture('peripherals',1600,{mode:'actual RTL PWM/UART/timer evidence',gtkWaveLaunchButton:'Run PWM bench + open GTKWave'});
 await evaluate(`document.getElementById('tab-verification').click();document.getElementById('run-tests').click()`);await wait(`!document.getElementById('run-tests').disabled`);
 const live=await evaluate(`document.getElementById('run-output').textContent`);assert.match(live,/^PASS\n/);assert.match(live,/SUMMARY: PASS=62 FAIL=0 BLOCKED=0 TOTAL=62/);await writeFile(path.join(root,'docs/evidence/final-session/dashboard-live-regression.log'),live);
 await capture('verification-synthesis',1600,{live_command:'python scripts/run_all.py',verdict:'62 PASS, 0 FAIL, 0 BLOCKED'});
 await call('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:false});
 await evaluate(`document.getElementById('tab-peripherals').click();window.scrollTo(0,0)`);
 assert.deepEqual(await evaluate(`(()=>({overflow:document.documentElement.scrollWidth>document.documentElement.clientWidth,columns:getComputedStyle(document.querySelector('#peripherals .cards')).gridTemplateColumns.split(' ').length,imageLoaded:document.querySelector('#peripherals .wave-preview img').naturalWidth>0}))()`),{overflow:false,columns:1,imageLoaded:true});
 await capture('mobile-peripherals',390,{mode:'actual PWM/UART/timer evidence',gtkWaveLaunchButton:'Run PWM bench + open GTKWave'});
 await evaluate(`document.getElementById('tab-processor').click();window.scrollTo(0,0)`);await capture('mobile',390,{mode:'recorded RTL replay'});
 // Compatibility: the original page and reorganized script must still work.
 await open(base+'web/index.html');await wait(`typeof cpu!=='undefined'&&document.getElementById('reg-grid').children.length===8`);
 const old=await evaluate(`(()=>{loadDemo('multiply');while(!cpu.halted&&cpu.cycles<1000)cpu.stepInstruction();return [cpu.regs[3],cpu.leds,cpu.retired]})()`);assert.deepEqual(old,[91,91,51]);
 const sourceFiles=['run_dashboard.py','dashboard/server.py','dashboard/index.html','dashboard/static/app.js','dashboard/static/dashboard.css','dashboard/static/teaching.js','dashboard/assets/replay.json'];const sources={};for(const f of sourceFiles)sources[f]=createHash('sha256').update(await readFile(path.join(root,f))).digest('hex');
 await writeFile(path.join(out,'manifest.json'),JSON.stringify({captured_utc:new Date().toISOString(),revision:execFileSync('git',['rev-parse','HEAD'],{cwd:root,encoding:'utf8'}).trim(),note:'Actual HTTP browser captures; working-tree sources identified by hashes. Recorded RTL replay is distinct from the checked legacy software teaching model.',sources,screenshots:rows,checks:['clock and retirement controls','LDI/ADD state','RAM/echo result','PWM register readbacks','GTKWave real-capture preview and launch control','actual live Icarus API','mobile no horizontal overflow','legacy teaching path']},null,2)+'\n');
 console.log('PASS: real dashboard startup, interactions, fresh browser captures, live 62-case RTL command, mobile layout and legacy entrypoint.');
}finally{clearTimeout(timer);sock?.close();browser?.kill();server.kill();if(browserDone)await browserDone;await serverDone;await rm(profile,{recursive:true,force:true,maxRetries:5,retryDelay:200});}
