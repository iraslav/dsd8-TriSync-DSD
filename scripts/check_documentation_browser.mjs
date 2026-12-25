// Offline browser validation of the comprehensive report. Node 22+, Chrome/Edge.
import {spawn} from 'node:child_process';
import {mkdir,mkdtemp,rm,writeFile} from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath,pathToFileURL} from 'node:url';
import {once} from 'node:events';
import assert from 'node:assert/strict';

const root=fileURLToPath(new URL('../',import.meta.url));
const out=path.join(root,'build/documentation-browser');
await mkdir(out,{recursive:true});
const profile=await mkdtemp(path.join(out,'profile-'));
const browser=spawn(process.argv[2]||'chromium',['--headless=new','--disable-gpu','--no-first-run','--disable-background-networking','--remote-debugging-port=0',`--user-data-dir=${profile}`,'about:blank'],{stdio:['ignore','ignore','pipe']});
const done=once(browser,'exit');
const pending=new Map();let seq=0,sock;
const watchdog=setTimeout(()=>browser.kill(),90000);
try{
  let message='';
  for await(const chunk of browser.stderr){message+=chunk;if(/DevTools listening on ws:\/\/127\.0\.0\.1:\d+/.test(message))break;}
  const port=message.match(/ws:\/\/127\.0\.0\.1:(\d+)\//)?.[1];assert.ok(port,'No DevTools endpoint');
  const targets=await(await fetch(`http://127.0.0.1:${port}/json/list`)).json();
  sock=new WebSocket(targets.find(t=>t.type==='page').webSocketDebuggerUrl);
  await new Promise((ok,fail)=>{sock.onopen=ok;sock.onerror=fail;});
  sock.onmessage=({data})=>{const m=JSON.parse(data);if(m.id&&pending.has(m.id)){const[ok,fail]=pending.get(m.id);pending.delete(m.id);m.error?fail(Error(m.error.message)):ok(m.result);}else if(m.method==='Page.loadEventFired'&&pending.has('load')){pending.get('load')[0]();pending.delete('load');}};
  const call=(method,params={})=>new Promise((ok,fail)=>{const id=++seq;pending.set(id,[ok,fail]);sock.send(JSON.stringify({id,method,params}));});
  async function evaluate(expression){const r=await call('Runtime.evaluate',{expression,awaitPromise:true,returnByValue:true});assert.ok(!r.exceptionDetails,JSON.stringify(r.exceptionDetails));return r.result.value;}
  async function open(name){const loaded=new Promise(ok=>pending.set('load',[ok]));await call('Page.navigate',{url:pathToFileURL(path.join(root,'docs',name+'.html')).href});await loaded;}
  await call('Page.enable');const results=[];
  for(const width of[390,1440]){
    await call('Emulation.setDeviceMetricsOverride',{width,height:width===390?844:1000,deviceScaleFactor:1,mobile:false});
    for(const name of['engineering','review']){
      await open(name);
      const r=await evaluate(`(async()=>{for(const i of document.images)i.loading='eager';await Promise.all([...document.images].map(i=>i.decode()));const bad=[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(decodeURIComponent(a.hash.slice(1))));const frame=document.querySelector('#video .video-frame'),iframe=document.querySelector('#video iframe');return {viewport:document.documentElement.clientWidth,pageWidth:document.documentElement.scrollWidth,images:document.images.length,figures:document.querySelectorAll('figure').length,brokenAnchors:bad.length,heading:document.querySelector('h1').textContent,videoSrc:iframe?.src,videoFallback:[...document.querySelectorAll('#video a')].some(a=>a.href==='https://youtu.be/VkzEDX9iVrg'),videoRatio:frame?frame.getBoundingClientRect().width/frame.getBoundingClientRect().height:null}})()`);
       if(r.pageWidth>r.viewport)console.log(await evaluate(`JSON.stringify([...document.querySelectorAll('main *')].filter(e=>e.getBoundingClientRect().right>document.documentElement.clientWidth+1).map(e=>({tag:e.tagName,cls:e.className,width:e.getBoundingClientRect().width,text:e.textContent.slice(0,70)})))`));
       assert.ok(r.pageWidth<=r.viewport,`${name} horizontal overflow at ${width}: ${JSON.stringify(r)}`);
      assert.equal(r.brokenAnchors,0);
       if(name==='engineering'){
         assert.equal(r.images,37);assert.equal(r.figures,37);
         assert.equal(r.videoSrc,'https://www.youtube-nocookie.com/embed/VkzEDX9iVrg');
         assert.equal(r.videoFallback,true);
         assert.ok(Math.abs(r.videoRatio-16/9)<.03,`Non-responsive video aspect ratio at ${width}px: ${r.videoRatio}`);
       }
      results.push({name,width,...r});
      const{data}=await call('Page.captureScreenshot',{format:'png'});await writeFile(path.join(out,`${name}-${width}.png`),Buffer.from(data,'base64'));
      if(name==='engineering'){
         const top=await evaluate(`(()=>{const h=document.getElementById('12-simulation-and-waveform-analysis');h.scrollIntoView({behavior:'instant',block:'start'});return h.getBoundingClientRect().top})()`);
        assert.ok(top>=0&&top<200,'Waveform chapter did not scroll into view');
        const{data}=await call('Page.captureScreenshot',{format:'png'});await writeFile(path.join(out,`waveforms-${width}.png`),Buffer.from(data,'base64'));
      }
    }
  }
  await writeFile(path.join(out,'results.json'),JSON.stringify(results,null,2)+'\n');
  console.log('PASS: engineering/review at 390px and 1440px, video embed/fallback aspect ratio, all images decoded, figures, anchors and no horizontal overflow.');
}finally{
  clearTimeout(watchdog);sock?.close();browser.kill();await done;
  await rm(profile,{recursive:true,force:true,maxRetries:5,retryDelay:200});
}
