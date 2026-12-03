// Optional offline portfolio smoke test: Node 22+ and Chrome/Edge, no npm deps.
// Usage: node scripts/check_browser.mjs "path/to/chrome"
import {spawn} from 'node:child_process';
import {mkdir, mkdtemp, readFile, rm, writeFile} from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath, pathToFileURL} from 'node:url';
import assert from 'node:assert/strict';
import {once} from 'node:events';

const root = fileURLToPath(new URL('../', import.meta.url));
const out = path.join(root, 'build/browser');
await mkdir(out, {recursive:true});
const profile = await mkdtemp(path.join(out, 'profile-'));
const browser = spawn(process.argv[2] || 'chromium', ['--headless=new', '--disable-gpu', '--no-first-run',
  '--disable-background-networking', '--remote-debugging-port=0', `--user-data-dir=${profile}`, 'about:blank'],
  {stdio:['ignore','ignore','pipe']});
const done = once(browser,'exit');
const pending = new Map(); let seq = 0, sock;
const watchdog = setTimeout(() => browser.kill(), 60000);
try {
  let message='';
  for await (const chunk of browser.stderr) {
    message += chunk;
    if (message.includes('DevTools listening on ws://') && /:\d+\/devtools\/browser\//.test(message)) break;
  }
  const port=message.match(/ws:\/\/127\.0\.0\.1:(\d+)\//)?.[1];
  assert.ok(port,'headless DevTools endpoint unavailable');
  const targets=await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();
  sock=new WebSocket(targets.find(t=>t.type==='page').webSocketDebuggerUrl);
  await new Promise((ok,fail)=>{sock.onopen=ok; sock.onerror=fail});
  sock.onmessage=({data})=>{const m=JSON.parse(data); if (m.id && pending.has(m.id)) {
    const [ok,fail]=pending.get(m.id); pending.delete(m.id); if(m.error) fail(Error(m.error.message)); else ok(m.result);
  } else if(m.method==='Page.loadEventFired' && pending.has('load')) {pending.get('load')[0]();pending.delete('load')}};
  function call(method,params={}) { const id=++seq; return new Promise((ok,fail)=>{
    pending.set(id,[ok,fail]); sock.send(JSON.stringify({id,method,params})); }); }
  async function open(name) {
    const loaded=new Promise(ok=>pending.set('load',[ok]));
    await call('Page.navigate',{url:pathToFileURL(path.join(root,name)).href}); await loaded;
  }
  async function evaluate(expression) {
    const r=await call('Runtime.evaluate',{expression,awaitPromise:true,returnByValue:true});
    assert.ok(!r.exceptionDetails,JSON.stringify(r.exceptionDetails)); return r.result.value;
  }
  await call('Page.enable');
  const result=[];
  for(const width of [390,1440]) {
    await call('Emulation.setDeviceMetricsOverride',{width,height:width===390?844:900,deviceScaleFactor:1,mobile:false});
    for(const name of ['index','modules','execution','cycles','results','handoff']) {
      await open(`docs/${name}.html`);
      const r=await evaluate(`(async()=>{for(const i of document.images)i.loading='eager'; await Promise.all([...document.images].map(i=>i.decode())); return {viewport:document.documentElement.clientWidth, pageWidth:document.documentElement.scrollWidth, images:document.images.length, heading:document.querySelector('h1').textContent}})()`);
      assert.ok(r.pageWidth<=r.viewport,`${name} overflows at ${width}: ${JSON.stringify(r)}`);
      result.push({name,width,...r});
      if(name==='index'||name==='cycles') { const {data}=await call('Page.captureScreenshot',{format:'png'});
        await writeFile(path.join(out,`${name==='index'?'report':'cycles'}-${width}.png`),Buffer.from(data,'base64')); }
    }
  }
  // The stand-alone tutorial should also run the actual ready-I/O smoke image.
  await open('DSD8_Interactive_Processor_Simulator.html');
  const asm=await readFile(path.join(root,'sim/interrupt_smoke.asm'),'utf8');
  const model=await evaluate(`(()=>{loadSource(${JSON.stringify(asm)});while(!S.halted&&S.cycles<1000)stepClock();return [S.halted,S.retired,S.cycles,S.io.leds,...S.dmem.slice(240,251)]})()`);
  assert.deepEqual(model,[true,75,225,165,16,0,6,0,1,24,0,9,0,2,3]);
  await open('web/index.html');
  assert.match(await evaluate(`(async()=>{await reRunAllTests(document.querySelector('#view-tests button'));return document.querySelector('#run-output').textContent})()`),/^No live verdict:/);
  await writeFile(path.join(out,'results.json'),JSON.stringify(result,null,2)+'\n');
  console.log(`${result.length} page/viewport checks passed; all images decoded, smoke model and offline dashboard verdict checked.`);
} finally {
  clearTimeout(watchdog); sock?.close(); browser.kill(); await done;
  await rm(profile,{recursive:true,force:true,maxRetries:5,retryDelay:200});
}
