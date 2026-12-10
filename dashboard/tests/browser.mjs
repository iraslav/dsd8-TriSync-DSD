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
const externalURL=process.argv[3],keepServer=process.env.TRYSYNC_KEEP_SERVER==='1';
const server=externalURL?null:spawn('python',['dashboard/server.py','--port',process.env.TRYSYNC_PORT||'0','--no-browser'],{cwd:root,detached:keepServer,stdio:['ignore','pipe',keepServer?'ignore':'pipe']});
const serverDone=server&&!keepServer?once(server,'exit'):null;let browser,sock,browserDone,success=false;const pending=new Map();let seq=0;
const errors=[],failedRequests=[],responses=[],checks=[];
const timer=setTimeout(()=>{browser?.kill();server?.kill();},240000);
try{
 let message='';if(server)for await(const chunk of server.stdout){message+=chunk;if(message.includes('http://127.0.0.1:'))break;}
 const base=externalURL||message.match(/http:\/\/127\.0\.0\.1:\d+\//)?.[0];assert.ok(base,'No server startup URL');console.log('Testing actual dashboard:',base);
 browser=spawn(process.argv[2]||'chromium',['--headless=new','--disable-gpu','--no-first-run','--disable-background-networking','--remote-debugging-port=0',`--user-data-dir=${profile}`,'about:blank'],{stdio:['ignore','ignore','pipe']});browserDone=once(browser,'exit');
 message='';for await(const chunk of browser.stderr){message+=chunk;if(/DevTools listening on ws:\/\/127\.0\.0\.1:\d+/.test(message))break;}
 const port=message.match(/ws:\/\/127\.0\.0\.1:(\d+)\//)?.[1];assert.ok(port);
 const targets=await(await fetch(`http://127.0.0.1:${port}/json/list`)).json();sock=new WebSocket(targets.find(t=>t.type==='page').webSocketDebuggerUrl);
 await new Promise((ok,fail)=>{sock.onopen=ok;sock.onerror=fail;});
 sock.onmessage=({data})=>{const m=JSON.parse(data);if(m.id&&pending.has(m.id)){const[ok,fail]=pending.get(m.id);pending.delete(m.id);m.error?fail(Error(m.error.message)):ok(m.result);}else if(m.method==='Page.loadEventFired'&&pending.has('load')){pending.get('load')[0]();pending.delete('load');}
 else if(m.method==='Runtime.exceptionThrown')errors.push(m.params.exceptionDetails);
 else if(m.method==='Runtime.consoleAPICalled'&&m.params.type==='error')errors.push(m.params);
 else if(m.method==='Log.entryAdded'&&m.params.entry.level==='error')errors.push(m.params.entry);
 else if(m.method==='Network.loadingFailed')failedRequests.push(m.params);
 else if(m.method==='Network.responseReceived'){const r=m.params.response;responses.push({url:r.url,status:r.status,type:m.params.type});if(r.status>=400)failedRequests.push({url:r.url,status:r.status});}};
 const call=(method,params={})=>new Promise((ok,fail)=>{const id=++seq;pending.set(id,[ok,fail]);sock.send(JSON.stringify({id,method,params}));});
 async function evaluate(expression){const r=await call('Runtime.evaluate',{expression,awaitPromise:true,returnByValue:true});assert.ok(!r.exceptionDetails,JSON.stringify(r.exceptionDetails));return r.result.value;}
 async function wait(expression){for(let i=0;i<300;i++){if(await evaluate(expression))return;await new Promise(ok=>setTimeout(ok,100));}throw Error('Wait failed: '+expression);}
 async function open(url){const loaded=new Promise(ok=>pending.set('load',[ok]));await call('Page.navigate',{url});await loaded;}
 const rows=[];
 async function capture(name,width,state,full=false){
   await evaluate(`(async()=>{for(const i of document.images)i.loading='eager';await Promise.all([...document.images].map(i=>i.decode()))})()`);
   const dimensions=await evaluate(`({width:document.documentElement.clientWidth,page:document.documentElement.scrollWidth,url:location.href})`);
   if(dimensions.page>dimensions.width)dimensions.overflowing=await evaluate(`({innerWidth,bodyScroll:document.body.scrollWidth,elements:[...document.querySelectorAll('body *')].map(e=>({tag:e.tagName,id:e.id,className:typeof e.className==='string'?e.className:'',left:Math.round(e.getBoundingClientRect().left),right:Math.round(e.getBoundingClientRect().right),scroll:e.scrollWidth,client:e.clientWidth,overflow:getComputedStyle(e).overflowX})).filter(e=>e.scroll>e.client+1||e.right>innerWidth||e.left<0).slice(0,30)})`);
   assert.ok(dimensions.page<=dimensions.width,JSON.stringify(dimensions));
   const metrics=await call('Page.getLayoutMetrics');const clip=full?{x:0,y:0,width:metrics.cssContentSize.width,height:metrics.cssContentSize.height,scale:1}:undefined;
   const{data}=await call('Page.captureScreenshot',{format:'png',captureBeyondViewport:full,...(clip?{clip}:{})});const raw=Buffer.from(data,'base64'),file=`dashboard/screenshots/${name}.png`;await writeFile(path.join(root,file),raw);
   rows.push({file,title:name.replaceAll('-',' '),url:dimensions.url,width,client_width:dimensions.width,full_page:full,observed:state,sha256:createHash('sha256').update(raw).digest('hex')});
 }
 await call('Page.enable');await call('Runtime.enable');await call('Log.enable');await call('Network.enable');await call('Emulation.setDeviceMetricsOverride',{width:1600,height:1100,deviceScaleFactor:1,mobile:false});await open(base);await wait('window.dashboardReady===true');
 const health=await evaluate(`fetch('/api/health').then(r=>r.json())`);assert.equal(health.service,'TrySync dashboard');
 assert.equal(await evaluate(`getComputedStyle(document.body).backgroundColor`),'rgb(11, 23, 33)');
 await capture('processor-overview-desktop',1600,await evaluate('dashboardState'));
 await evaluate(`document.getElementById('step').click()`);assert.equal(await evaluate('dashboardState.index'),1);
 await evaluate(`document.getElementById('clock').value=8;document.getElementById('clock').dispatchEvent(new Event('input'))`);
 assert.deepEqual(await evaluate(`[dashboardState.edge.ir,dashboardState.edge.registers[3],document.getElementById('a').textContent,document.getElementById('b').textContent,document.getElementById('alu').textContent,[...document.querySelectorAll('.flags b')].map(e=>e.textContent).join('')]`),['4650',8,'05','03','08','0000']);
 await capture('add-writeback-datapath',1600,await evaluate('dashboardState'));
 await evaluate(`document.getElementById('reset').click()`);assert.equal(await evaluate('dashboardState.index'),0);
 await evaluate(`document.querySelector('nav a[href="guide.html"]').click()`);await wait(`location.pathname.endsWith('/dashboard/guide.html')&&document.querySelector('h1').textContent.trim()==='Dashboard guide'`);
 assert.deepEqual(await evaluate(`(()=>({title:document.title,hasStartCommand:document.body.innerText.includes('python run_dashboard.py'),hasBackLink:[...document.querySelectorAll('a')].some(a=>a.textContent.includes('Back to the engineering dashboard')),overflow:document.documentElement.scrollWidth>document.documentElement.clientWidth}))()`),{title:'Dashboard guide | TrySync DSD-8',hasStartCommand:true,hasBackLink:true,overflow:false});
 await open(base);await wait('window.dashboardReady===true');
 await evaluate(`document.getElementById('instruction').click()`);assert.equal(await evaluate('dashboardState.edge.registers[1]'),5);
 await evaluate(`document.getElementById('finish').click()`);assert.deepEqual(await evaluate('[dashboardState.edge.registers[3],dashboardState.retired,dashboardState.edge.state_after]'),[8,4,'HALTED']);
 await capture('processor-add',1600,await evaluate('dashboardState'));
 await evaluate(`document.getElementById('program').value='walkthrough';document.getElementById('program').dispatchEvent(new Event('change'));document.getElementById('finish').click()`);
 assert.deepEqual(await evaluate('[dashboardState.memory[42],dashboardState.edge.leds,dashboardState.retired]'),[5,'05',14]);
 await capture('memory-io',1600,await evaluate('dashboardState'));
 await capture('memory-io-desktop-full',1600,await evaluate('dashboardState'),true);
 await evaluate(`document.getElementById('program').value='compare_loop';document.getElementById('program').dispatchEvent(new Event('change'));document.getElementById('finish').click()`);
 assert.deepEqual(await evaluate(`[dashboardState.edge.registers[1],dashboardState.edge.registers[2],dashboardState.retired,[...document.querySelectorAll('.flags b')].map(e=>e.textContent).join('')]`),[0,3,16,'1010']);
 checks.push('Next clock, slider, reset, LDI retirement, ADD operands/result/writeback, CMP flags/branch, RAM and I/O final states');
 await evaluate(`document.getElementById('program').value='interrupt_smoke';document.getElementById('program').dispatchEvent(new Event('change'));document.getElementById('finish').click()`);
 assert.deepEqual(await evaluate('[dashboardState.edge.leds,dashboardState.retired,dashboardState.memory.slice(240,251)]'),['A5',75,[16,0,6,0,1,24,0,9,0,2,3]]);
 await evaluate(`document.getElementById('tab-peripherals').click()`);
 assert.deepEqual(await evaluate(`(()=>{const image=document.querySelector('#peripherals .wave-preview img'),button=document.getElementById('open-gtkwave'),cards=document.querySelector('#peripherals .cards'),pwm=cards.firstElementChild;return [image.complete&&image.naturalWidth>0,button.textContent.includes('GTKWave'),getComputedStyle(document.querySelector('#peripherals .wave-figure')).display,getComputedStyle(cards).gridTemplateColumns.split(' ').length,getComputedStyle(pwm).gridColumnEnd]})()`),[true,true,'grid',2,'-1']);
 await capture('peripherals',1600,{mode:'actual RTL PWM/UART/timer evidence',gtkWaveLaunchButton:'Run PWM bench + open GTKWave'});
 await capture('pwm-timer-uart-desktop-full',1600,{mode:'PWM duty sweep, complementary dead-time, UART echo and timer evidence'},true);
 await evaluate(`document.querySelector('#peripherals .cards>.card:nth-child(2)').scrollIntoView({block:'start'})`);
 assert.match(await evaluate(`document.getElementById('uart-log').textContent`),/Hi!/);
 await capture('uart-timer-evidence',1600,{mode:'real UART echo and timer counting'});
 await evaluate(`window.scrollTo(0,0);document.getElementById('open-gtkwave').click()`);await wait(`!document.getElementById('open-gtkwave').disabled`);
 assert.match(await evaluate(`document.getElementById('gtkwave-status').textContent`),/Fresh PWM RTL simulation opened in GTKWave/);
 checks.push('Actual browser GTKWave button reruns PWM simulation and opens GUI');
 await evaluate(`document.getElementById('tab-verification').click();document.getElementById('run-tests').click()`);await wait(`!document.getElementById('run-tests').disabled`);
 const live=await evaluate(`document.getElementById('run-output').textContent`);assert.match(live,/^PASS\n/);assert.match(live,/SUMMARY: PASS=62 FAIL=0 BLOCKED=0 TOTAL=62/);await writeFile(path.join(root,'docs/evidence/final-session/dashboard-live-regression.log'),live);
 await capture('verification-synthesis',1600,{live_command:'python scripts/run_all.py',verdict:'62 PASS, 0 FAIL, 0 BLOCKED'});
 await capture('verification-synthesis-desktop-full',1600,{live_command:'python scripts/run_all.py',verdict:'62 PASS, 0 FAIL, 0 BLOCKED'},true);
 await evaluate(`document.querySelector('nav a[href="analysis.html"]').click()`);await wait(`location.pathname.endsWith('/dashboard/analysis.html')&&document.querySelectorAll('.section-nav a').length===15`);await evaluate(`(async()=>Promise.all([...document.images].map(i=>i.decode())))()`);
 assert.deepEqual(await evaluate(`(()=>({sections:document.querySelectorAll('main>section[id]').length,graphs:document.querySelectorAll('.results-chart img').length,diagrams:document.querySelectorAll('.fsm-grid img, #moore-mealy img').length,imagesLoaded:[...document.images].every(i=>i.complete&&i.naturalWidth>0),overflow:document.documentElement.scrollWidth>document.documentElement.clientWidth,columns:getComputedStyle(document.querySelector('.section-nav')).gridTemplateColumns.split(' ').length}))()`),{sections:15,graphs:4,diagrams:8,imagesLoaded:true,overflow:false,columns:5});
 await capture('analysis-results-desktop',1600,{sectionCount:15,measurementGraphs:4,fsmAndSequentialDiagrams:8},true);
 await call('Emulation.setDeviceMetricsOverride',{width:390,height:844,deviceScaleFactor:1,mobile:true});
 await open(base+'dashboard/analysis.html');await wait(`location.pathname.endsWith('/dashboard/analysis.html')&&document.querySelectorAll('.section-nav a').length===15`);await evaluate(`(async()=>Promise.all([...document.images].map(i=>i.decode())))()`);
 assert.deepEqual(await evaluate(`(()=>({sections:document.querySelectorAll('main>section[id]').length,graphs:document.querySelectorAll('.results-chart img').length,diagrams:document.querySelectorAll('.fsm-grid img, #moore-mealy img').length,imagesLoaded:[...document.images].every(i=>i.complete&&i.naturalWidth>0),overflow:document.documentElement.scrollWidth>document.documentElement.clientWidth,columns:getComputedStyle(document.querySelector('.section-nav')).gridTemplateColumns.split(' ').length}))()`),{sections:15,graphs:4,diagrams:8,imagesLoaded:true,overflow:false,columns:2});
 await capture('analysis-results-mobile',390,{sectionCount:15,measurementGraphs:4,fsmAndSequentialDiagrams:8,noHorizontalOverflow:true},true);
 checks.push('15-section dashboard guide loads all four measured graphs and eight RTL diagrams on desktop/mobile');
 await open(base);await wait('window.dashboardReady===true');
 await evaluate(`document.getElementById('tab-peripherals').click();window.scrollTo(0,0)`);
 assert.deepEqual(await evaluate(`(()=>({overflow:document.documentElement.scrollWidth>document.documentElement.clientWidth,columns:getComputedStyle(document.querySelector('#peripherals .cards')).gridTemplateColumns.split(' ').length,imageLoaded:document.querySelector('#peripherals .wave-preview img').naturalWidth>0}))()`),{overflow:false,columns:1,imageLoaded:true});
 await capture('mobile-peripherals',390,{mode:'actual PWM/UART/timer evidence',gtkWaveLaunchButton:'Run PWM bench + open GTKWave'});
 await capture('pwm-timer-uart-mobile-full',390,{mode:'readable stacked peripheral evidence'},true);
 await evaluate(`document.querySelector('nav a[href="guide.html"]').click()`);await wait(`location.pathname.endsWith('/dashboard/guide.html')&&document.querySelector('h1').textContent.trim()==='Dashboard guide'`);
 assert.deepEqual(await evaluate(`({overflow:document.documentElement.scrollWidth>document.documentElement.clientWidth,guideVisible:document.querySelector('.guide-card')!==null})`),{overflow:false,guideVisible:true});
 await open(base);await wait('window.dashboardReady===true');
 await evaluate(`document.getElementById('tab-processor').click();window.scrollTo(0,0)`);await capture('mobile',390,{mode:'recorded RTL replay'});
 await capture('processor-mobile-full',390,await evaluate('dashboardState'),true);
 await evaluate(`document.getElementById('instruction').click()`);assert.equal(await evaluate('dashboardState.edge.registers[1]'),5);
 // Compatibility: the original page and reorganized script must still work.
 await open(base+'web/index.html');await wait(`typeof cpu!=='undefined'&&document.getElementById('reg-grid').children.length===8`);
 const old=await evaluate(`(()=>{loadDemo('multiply');while(!cpu.halted&&cpu.cycles<1000)cpu.stepInstruction();return [cpu.regs[3],cpu.leds,cpu.retired]})()`);assert.deepEqual(old,[91,91,51]);
 assert.deepEqual(errors,[],'Browser console/runtime errors');assert.deepEqual(failedRequests,[],'Failed network requests');
 const sourceFiles=['run_dashboard.py','dashboard/server.py','dashboard/index.html','dashboard/analysis.html','dashboard/guide.html','dashboard/static/app.js','dashboard/static/dashboard.css','dashboard/static/teaching.js','dashboard/static/favicon.svg','dashboard/assets/replay.json','dashboard/tests/browser.mjs','scripts/build_visual_evidence.py','docs/evidence/visual-evidence.json','docs/assets/results/pwm-duty-sweep.svg','docs/assets/results/integrated-pwm-periods.svg','docs/assets/results/yosys-generic-resources.svg','docs/assets/results/processor-performance.svg','docs/assets/fsm/moore-mealy.svg','docs/assets/fsm/cpu-controller.svg','docs/assets/fsm/uart-rx.svg','docs/assets/fsm/uart-tx.svg','docs/assets/fsm/pwm-phase.svg','docs/assets/fsm/pwm-deadtime.svg','docs/assets/fsm/event-timers.svg','docs/assets/fsm/slow-echo.svg','docs/assets/screenshots/manifest.json','docs/assets/screenshots/pwm-detail.png','docs/assets/screenshots/uart-detail.png','docs/assets/screenshots/timer-detail.png','docs/assets/schematics/dsd8_cpu.svg'];const textExtensions=new Set(['.css','.html','.js','.json','.mjs','.py','.svg']);const sources={};for(const f of sourceFiles){const raw=await readFile(path.join(root,f));const bytes=textExtensions.has(path.extname(f).toLowerCase())?Buffer.from(raw.toString('utf8').replace(/\r\n/g,'\n')):raw;sources[f]=createHash('sha256').update(bytes).digest('hex');}
 await writeFile(path.join(out,'manifest.json'),JSON.stringify({captured_utc:new Date().toISOString(),revision:execFileSync('git',['rev-parse','HEAD'],{cwd:root,encoding:'utf8'}).trim(),base_url:base,note:'Actual HTTP browser captures; working-tree sources identified by hashes. Recorded RTL replay is distinct from the checked legacy software teaching model. Full-page screenshots include offscreen browser content without redrawing.',sources,screenshots:rows,checks:[...checks,'desktop/mobile navigation and decoded images','actual live Icarus API: 62 PASS','mobile no horizontal overflow and functional controls','legacy multiply: R3=LED=5B, 51 retired','zero console/runtime errors','zero failed network requests'],console_errors:errors,failed_requests:failedRequests,network_responses:responses},null,2)+'\n');
 console.log('PASS: real dashboard startup, interactions, fresh browser captures, live 62-case RTL command, mobile layout and legacy entrypoint.');
 success=true;if(keepServer&&server)console.log('Server retained for visual review:',base);
}finally{clearTimeout(timer);sock?.close();browser?.kill();if(keepServer&&success&&server){server.stdout.destroy();server.unref();}else server?.kill();if(browserDone)await browserDone;if(serverDone)await serverDone;await rm(profile,{recursive:true,force:true,maxRetries:5,retryDelay:200});}
