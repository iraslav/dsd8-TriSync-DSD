// Offline browser validation of the static TriSync DSD-8 public site.
import {spawn} from 'node:child_process';
import http from 'node:http';
import {readFile, mkdir, mkdtemp, rm, writeFile} from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {once} from 'node:events';
import assert from 'node:assert/strict';

const root = fileURLToPath(new URL('../', import.meta.url));
const siteDir = path.join(root, 'build', 'public-site');
const out = path.join(root, 'build', 'public-site-review');
await mkdir(out, {recursive: true});
const profile = await mkdtemp(path.join(out, 'profile-'));

const types = {
  '.html': 'text/html; charset=utf-8', '.css': 'text/css; charset=utf-8', '.js': 'text/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8', '.svg': 'image/svg+xml; charset=utf-8', '.png': 'image/png',
  '.pdf': 'application/pdf', '.md': 'text/markdown; charset=utf-8', '.gz': 'application/gzip',
  '.asm': 'text/plain; charset=utf-8', '.hex': 'text/plain; charset=utf-8', '.v': 'text/plain; charset=utf-8', '.vh': 'text/plain; charset=utf-8'
};
const BASE = '/dsd8-TriSync-DSD';
const server = http.createServer(async (req, res) => {
  try {
    let pathname = decodeURIComponent(new URL(req.url, 'http://127.0.0.1').pathname);
    if (pathname === BASE || pathname.startsWith(`${BASE}/`)) pathname = pathname.slice(BASE.length) || '/';
    let relative = pathname === '/' ? 'index.html' : pathname.replace(/^\/+/, '');
    if (relative.endsWith('/')) relative += 'index.html';
    const target = path.resolve(siteDir, relative);
    if (!target.startsWith(path.resolve(siteDir) + path.sep) && target !== path.resolve(siteDir, 'index.html')) {
      res.writeHead(403).end('forbidden'); return;
    }
    const data = await readFile(target);
    res.writeHead(200, {'content-type': types[path.extname(target).toLowerCase()] || 'application/octet-stream'}).end(data);
  } catch {
    res.writeHead(404, {'content-type': 'text/plain'}).end('not found');
  }
});
await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve));
const port = server.address().port;
const origin = `http://127.0.0.1:${port}`;

const browserPath = process.argv[2] || process.env.CHROME_PATH || 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const browser = spawn(browserPath, [
  '--headless=new', '--disable-gpu', '--no-first-run', '--disable-background-networking', '--disable-component-update',
  '--remote-debugging-port=0', `--user-data-dir=${profile}`, 'about:blank'
], {stdio: ['ignore', 'ignore', 'pipe']});
const done = once(browser, 'exit');
const pending = new Map();
let seq = 0, sock, loadWait = null;
const net = {external: [], failed: [], bad: []};
const consoleErrors = [];
let collectNetwork = true;
const watchdog = setTimeout(() => browser.kill(), 150000);

try {
  let message = '';
  for await (const chunk of browser.stderr) {
    message += chunk;
    if (/DevTools listening on ws:\/\/127\.0\.0\.1:\d+/.test(message)) break;
  }
  const devtoolsPort = message.match(/ws:\/\/127\.0\.0\.1:(\d+)\//)?.[1];
  assert.ok(devtoolsPort, 'No DevTools endpoint');
  const targets = await (await fetch(`http://127.0.0.1:${devtoolsPort}/json/list`)).json();
  sock = new WebSocket(targets.find((t) => t.type === 'page').webSocketDebuggerUrl);
  await new Promise((ok, fail) => { sock.onopen = ok; sock.onerror = fail; });
  sock.onmessage = ({data}) => {
    const m = JSON.parse(data);
    if (m.id && pending.has(m.id)) {
      const [ok, fail] = pending.get(m.id); pending.delete(m.id);
      m.error ? fail(Error(m.error.message)) : ok(m.result);
      return;
    }
    if (m.method === 'Page.loadEventFired' && loadWait) { const ok = loadWait; loadWait = null; ok(); }
    if (m.method === 'Network.requestWillBeSent') {
      const url = m.params.request.url;
      if (collectNetwork && /^https?:/i.test(url) && !url.startsWith(origin)) net.external.push(url);
    }
    if (m.method === 'Network.responseReceived' && collectNetwork) {
      const {url, status} = m.params.response;
      if (url.startsWith(origin) && status >= 400) net.bad.push(`${status} ${url}`);
    }
    if (m.method === 'Network.loadingFailed' && collectNetwork) {
      const rid = m.params.requestId;
      net.failed.push(`${m.params.errorText} ${rid}`);
    }
    if (m.method === 'Runtime.exceptionThrown') {
      consoleErrors.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text);
    }
    if (m.method === 'Runtime.consoleAPICalled' && m.params.type === 'error') {
      consoleErrors.push(m.params.args.map((a) => a.value || a.description || '').join(' '));
    }
  };
  const call = (method, params = {}) => new Promise((ok, fail) => {
    const id = ++seq; pending.set(id, [ok, fail]);
    sock.send(JSON.stringify({id, method, params}));
  });
  async function evaluate(expression) {
    const r = await call('Runtime.evaluate', {expression, awaitPromise: true, returnByValue: true});
    assert.ok(!r.exceptionDetails, JSON.stringify(r.exceptionDetails));
    return r.result.value;
  }
  async function open(url) {
    net.external.length = 0; net.failed.length = 0; net.bad.length = 0; consoleErrors.length = 0;
    const loaded = new Promise((ok) => { loadWait = ok; });
    await call('Page.navigate', {url});
    await loaded;
    await new Promise((r) => setTimeout(r, 120));
  }
  async function shot(name) {
    const {data} = await call('Page.captureScreenshot', {format: 'png'});
    await writeFile(path.join(out, name), Buffer.from(data, 'base64'));
  }
  async function settleImages() {
    return evaluate(`(async()=>{
      for (const d of document.querySelectorAll('details')) d.open = true;
      const imgs = [...document.images];
      for (const i of imgs) i.loading = 'eager';
      await Promise.all(imgs.map(async (i) => {
        if (!i.complete) await new Promise((r) => { i.addEventListener('load', r, {once:true}); i.addEventListener('error', r, {once:true}); });
        try { await i.decode(); } catch {}
      }));
      return {total: imgs.length, broken: imgs.filter((i) => !i.naturalWidth).map((i) => i.currentSrc || i.src)};
    })()`);
  }
  async function viewportAudit() {
    return evaluate(`(()=>{
      const badAnchors = [...document.querySelectorAll('a[href^="#"]')].map((a) => decodeURIComponent(a.hash.slice(1))).filter((id) => id && !document.getElementById(id));
      return {
        viewport: document.documentElement.clientWidth,
        pageWidth: document.documentElement.scrollWidth,
        badAnchors: [...new Set(badAnchors)],
        h1: document.querySelector('h1')?.textContent || '',
        sections: document.querySelectorAll('main > section').length,
        title: document.title
      };
    })()`);
  }
  async function runSiteTests(base, width, {screenshots}) {
    await call('Emulation.setDeviceMetricsOverride', {width, height: width === 390 ? 844 : 1000, deviceScaleFactor: 1, mobile: width === 390});
    await open(`${origin}${base}`);

    assert.equal(net.external.length, 0, `external requests on initial load: ${net.external.join(', ')}`);
    assert.equal(net.bad.length, 0, `HTTP errors on initial load: ${net.bad.join(', ')}`);
    assert.deepEqual(consoleErrors, [], `console errors on load: ${consoleErrors.join(' | ')}`);

    const images = await settleImages();
    const audit = await viewportAudit();
    assert.ok(images.total > 40, `too few images: ${images.total}`);
    assert.deepEqual(images.broken, [], `broken images: ${images.broken.join(', ')}`);
    if (audit.pageWidth > audit.viewport + 1) {
      console.log('OVERFLOW', width, await evaluate(`JSON.stringify([...document.querySelectorAll('body *')].filter((e) => e.getBoundingClientRect().right > document.documentElement.clientWidth + 1).slice(0, 25).map((e) => ({tag:e.tagName,cls:e.className,id:e.id,right:Math.round(e.getBoundingClientRect().right),width:Math.round(e.getBoundingClientRect().width),text:(e.textContent||'').trim().slice(0,50)})))`));
    }
    assert.ok(audit.pageWidth <= audit.viewport + 1, `horizontal overflow at ${base} ${width}px: page ${audit.pageWidth} vs viewport ${audit.viewport}`);
    assert.equal(audit.sections, 12, 'expected 12 numbered sections');
    assert.equal(audit.badAnchors.length, 0, `broken page anchors: ${audit.badAnchors.join(', ')}`);
    assert.ok(audit.h1.includes('8-bit processor'));
    assert.equal(net.bad.length, 0, `HTTP errors after images: ${net.bad.join(', ')}`);

    if (width === 1440) {
      const navFit = await evaluate(`(()=>{const nav=document.getElementById('site-nav').getBoundingClientRect();return [...document.querySelectorAll('#site-nav > a')].map((a)=>{const r=a.getBoundingClientRect();return {text:a.textContent,left:r.left,right:r.right,top:r.top,visible:r.width>0&&r.right<=nav.right+1&&r.left>=nav.left-1};});})()`);
      assert.equal(navFit.length, 12, 'desktop nav should expose all 12 section links');
      assert.ok(navFit.every((item) => item.visible), `desktop nav links clipped: ${JSON.stringify(navFit.filter((i) => !i.visible))}`);
    }

    if (width === 390) {
      await evaluate(`(()=>{const t=document.querySelector('[data-menu-toggle]');t.click();return document.getElementById('site-nav').classList.contains('open')})()`);
      const openState = await evaluate(`document.getElementById('site-nav').classList.contains('open')`);
      assert.equal(openState, true, 'mobile menu did not open');
      await evaluate(`document.querySelector('#site-nav a[href="#overview"]').click()`);
      const closedState = await evaluate(`document.getElementById('site-nav').classList.contains('open')`);
      assert.equal(closedState, false, 'mobile menu did not close after navigation');
    }

    // Recorded replay.
    const replayInitial = await evaluate(`(()=>({
      tabs: document.querySelectorAll('#replay-tabs [role="tab"]').length,
      selected: document.querySelector('#replay-tabs [aria-selected="true"]')?.dataset.program,
      meta: document.querySelector('#replay-meta').textContent,
      max: Number(document.querySelector('#replay-range').max),
      states: document.querySelectorAll('#replay-state .state-cell').length,
      regs: document.querySelectorAll('#replay-regs .reg').length,
      flags: document.querySelectorAll('#replay-flags span').length,
      wavePaths: document.querySelectorAll('#replay-wave path').length,
      trace: document.querySelectorAll('#replay-cycles .cycle-row').length
    }))()`);
    assert.equal(replayInitial.tabs, 4);
    assert.equal(replayInitial.selected, 'ldi_add');
    assert.equal(replayInitial.max, 11);
    assert.equal(replayInitial.states, 16);
    assert.equal(replayInitial.regs, 8);
    assert.equal(replayInitial.flags, 4);
    assert.ok(replayInitial.wavePaths > 10);
    assert.equal(replayInitial.trace, 4);
    assert.match(replayInitial.meta, /12 edges · 4 retired/);

    await evaluate(`document.querySelector('#replay-tabs [data-program="walkthrough"]').click()`);
    const wt = await evaluate(`(()=>({
      meta: document.querySelector('#replay-meta').textContent,
      max: Number(document.querySelector('#replay-range').max),
      trace: document.querySelectorAll('#replay-cycles .cycle-row').length
    }))()`);
    assert.match(wt.meta, /45 edges · 14 retired · 3 stalls/);
    assert.equal(wt.max, 44);
    assert.equal(wt.trace, 14);
    const beforeRetire = await evaluate(`Number(document.querySelector('#replay-range').value)`);
    await evaluate(`document.querySelector('[data-replay="retire"]').click()`);
    const afterRetire = await evaluate(`Number(document.querySelector('#replay-range').value)`);
    assert.ok(afterRetire > beforeRetire, 'Next retirement did not advance the replay');
    assert.match(await evaluate(`document.querySelector('#replay-state').textContent`), /YES/);
    await evaluate(`document.querySelector('[data-replay="next"]').click()`);
    assert.equal(await evaluate(`Number(document.querySelector('#replay-range').value)`), afterRetire + 1, 'Next edge did not advance by one');
    await evaluate(`document.querySelector('[data-replay="last"]').click()`);
    const wtEnd = await evaluate(`(()=>({mem:document.querySelector('#replay-mem').textContent,out:document.querySelector('#replay-range-out').textContent,regs:document.querySelector('#replay-regs').textContent,note:document.querySelector('#replay-note').textContent}))()`);
    assert.equal(wtEnd.out, 'edge 45 / 45');
    assert.ok(wtEnd.mem.includes('[2A]=05'), 'walkthrough RAM write missing at end');
    assert.ok(wtEnd.note.includes('post-edge state'));
    assert.ok(wtEnd.regs.includes('05'));
    await evaluate(`(()=>{const r=document.querySelector('#replay-range');r.value=4;r.dispatchEvent(new Event('input',{bubbles:true}))})()`);
    assert.equal(await evaluate(`document.querySelector('#replay-range-out').textContent`), 'edge 5 / 45');

    await evaluate(`document.querySelector('#replay-tabs [data-program="interrupt_smoke"]').click()`);
    const smokeMeta = await evaluate(`document.querySelector('#replay-meta').textContent`);
    assert.match(smokeMeta, /225 edges · 75 retired · 0 stalls/);
    assert.equal(await evaluate(`document.querySelectorAll('#replay-cycles .cycle-row').length`), 75);
    await evaluate(`document.querySelector('[data-replay="last"]').click()`);
    const smokeEnd = await evaluate(`(()=>({state:document.querySelector('#replay-state').textContent,regs:document.querySelector('#replay-regs').textContent}))()`);
    assert.ok(smokeEnd.state.includes('HALTED'), 'interrupt_smoke did not end halted');
    assert.ok(smokeEnd.state.includes('A5'), 'interrupt_smoke final LEDs should be A5');
    assert.ok(smokeEnd.regs.includes('A5'), 'interrupt_smoke R7 should be A5');

    // Assembly explorer.
    assert.equal(await evaluate(`document.querySelectorAll('#explorer-list .prog-btn').length`), 4);
    await evaluate(`document.querySelector('#explorer-list [data-program="walkthrough"]').click()`);
    const exp1 = await evaluate(`(()=>({title:document.querySelector('#explorer-title-small').textContent,asm:document.querySelector('#explorer-asm').textContent,ops:document.querySelectorAll('#explorer-asm .op').length,labels:document.querySelectorAll('#explorer-asm .lbl').length,hex:document.querySelector('#explorer-hex').textContent,meta:document.querySelector('#explorer-meta').textContent}))()`);
    assert.equal(exp1.title, 'walkthrough.asm');
    assert.ok(exp1.asm.includes('Short baseline image'));
    assert.ok(exp1.ops > 5 && exp1.labels >= 1);
    assert.match(exp1.hex, /^000: /m);
    assert.ok(exp1.hex.split('\n').length === 32, 'expected 32 hex rows for 512 words');
    assert.ok(exp1.meta.includes('14 retired / 45 edges'));
    await evaluate(`document.querySelector('#explorer-list [data-program="interrupt_smoke"]').click()`);
    assert.equal(await evaluate(`document.querySelector('#explorer-title-small').textContent`), 'interrupt_smoke.asm');
    assert.ok((await evaluate(`document.querySelector('#explorer-meta').textContent`)).includes('75 retired / 225 edges'));

    // PWM lab.
    const pwmDefault = await evaluate(`(()=>({high:document.querySelector('#pwm-high').textContent,low:document.querySelector('#pwm-low').textContent,off:document.querySelector('#pwm-off').textContent,frac:document.querySelector('#pwm-fraction').textContent,status:document.querySelector('#pwm-status').textContent,plot:document.querySelectorAll('#pwm-plot path').length}))()`);
    assert.equal(pwmDefault.high, '126');
    assert.equal(pwmDefault.low, '125');
    assert.equal(pwmDefault.off, '4');
    assert.equal(pwmDefault.frac, '50.20%');
    assert.match(pwmDefault.status, /Normal region/);
    assert.ok(pwmDefault.plot >= 2);
    await evaluate(`document.querySelector('[data-pwm-preset="255,0,0"]').click()`);
    const pwmD0 = await evaluate(`(()=>({high:document.querySelector('#pwm-high').textContent,low:document.querySelector('#pwm-low').textContent,off:document.querySelector('#pwm-off').textContent,status:document.querySelector('#pwm-status').textContent}))()`);
    assert.deepEqual([pwmD0.high, pwmD0.low, pwmD0.off], ['0', '0', '255']);
    assert.match(pwmD0.status, /D = 0 boundary/);
    const setPwm = async (p, d, t) => evaluate(`(()=>{const p=document.querySelector('#pwm-period'),d=document.querySelector('#pwm-duty'),t=document.querySelector('#pwm-dead');p.value=${p};d.value=${d};t.value=${t};d.dispatchEvent(new Event('input',{bubbles:true}));})()`);
    await setPwm(255, 255, 0);
    const pwmDp = await evaluate(`(()=>({high:document.querySelector('#pwm-high').textContent,status:document.querySelector('#pwm-status').textContent}))()`);
    assert.equal(pwmDp.high, '—');
    assert.match(pwmDp.status, /D ≥ P boundary/);
    await setPwm(8, 6, 3);
    const pwmDead = await evaluate(`(()=>({high:document.querySelector('#pwm-high').textContent,status:document.querySelector('#pwm-status').textContent}))()`);
    assert.equal(pwmDead.high, '—');
    assert.match(pwmDead.status, /Dead-time boundary/);
    await evaluate(`document.querySelector('[data-pwm-preset="24,9,2"]').click()`);
    const pwmB = await evaluate(`(()=>({high:document.querySelector('#pwm-high').textContent,low:document.querySelector('#pwm-low').textContent,off:document.querySelector('#pwm-off').textContent}))()`);
    assert.deepEqual([pwmB.high, pwmB.low, pwmB.off], ['7', '13', '4']);

    // Reset engines to representative states for screenshots.
    await setPwm(255, 128, 2);
    await evaluate(`document.querySelector('#replay-tabs [data-program="walkthrough"]').click()`);
    await evaluate(`(()=>{const d=JSON.parse(document.getElementById('replay-data').textContent);const i=d.clocks.walkthrough.cycles.findIndex(c=>String(c.memory).includes('[2A]'));const r=document.querySelector('#replay-range');r.value=i<0?0:i;r.dispatchEvent(new Event('input',{bubbles:true}));})()`);
    assert.ok((await evaluate(`document.querySelector('#replay-mem').textContent`)).includes('[2A]=05'));

    if (screenshots) {
      await evaluate(`window.scrollTo({top:0,behavior:'instant'})`);
      await shot(`home-${width}.png`);
      await evaluate(`document.getElementById('replay').scrollIntoView({behavior:'instant',block:'start'})`);
      await new Promise((r) => setTimeout(r, 120));
      await shot(`replay-${width}.png`);
      await evaluate(`document.getElementById('pwm-lab').scrollIntoView({behavior:'instant',block:'start'})`);
      await new Promise((r) => setTimeout(r, 120));
      await shot(`pwm-${width}.png`);
      if (width === 1440) {
        await evaluate(`document.getElementById('gallery').scrollIntoView({behavior:'instant',block:'start'})`);
        await new Promise((r) => setTimeout(r, 160));
        await shot(`gallery-${width}.png`);
      }
    }

    // Video privacy facade: no iframe or external request before click.
    assert.equal(await evaluate(`document.querySelectorAll('#video-frame iframe').length`), 0, 'video iframe loaded before user click');
    assert.equal(net.external.length, 0, `external requests before video click: ${net.external.join(', ')}`);
    const embed = await evaluate(`document.querySelector('#video-load').dataset.embed`);
    assert.ok(embed.startsWith('https://www.youtube-nocookie.com/embed/VkzEDX9iVrg'));
    assert.ok(await evaluate(`Boolean(document.querySelector('#video-frame noscript'))`), 'video noscript fallback missing');
    await evaluate(`document.querySelector('#video-load').click()`);
    const iframeSrc = await evaluate(`document.querySelector('#video-frame iframe')?.src || ''`);
    assert.ok(iframeSrc.includes('youtube-nocookie.com/embed/VkzEDX9iVrg'), 'video facade did not create iframe');
    assert.equal(await evaluate(`document.querySelectorAll('#video-load').length`), 0, 'video facade button not removed');

    assert.deepEqual(consoleErrors, [], `console errors after interactions: ${consoleErrors.join(' | ')}`);
    assert.equal(net.bad.length, 0, `local HTTP errors after interactions: ${net.bad.join(', ')}`);

    return {base, width, images: images.total, sections: audit.sections, replay: replayInitial, walkthrough: wt, pwmDefault, pageWidth: audit.pageWidth};
  }

  async function runReportTests(base, width, {screenshots}) {
    await call('Emulation.setDeviceMetricsOverride', {width, height: width === 390 ? 844 : 1000, deviceScaleFactor: 1, mobile: width === 390});
    await open(`${origin}${base}report.html`);
    assert.equal(net.external.length, 0, `external requests on report load: ${net.external.join(', ')}`);
    assert.equal(net.bad.length, 0, `HTTP errors on report load: ${net.bad.join(', ')}`);
    const images = await settleImages();
    const audit = await viewportAudit();
    assert.ok(images.total >= 37, `report image count dropped: ${images.total}`);
    assert.deepEqual(images.broken, [], `broken report images: ${images.broken.join(', ')}`);
    assert.ok(audit.pageWidth <= audit.viewport + 1, `report horizontal overflow at ${width}px: ${audit.pageWidth} vs ${audit.viewport}`);
    assert.deepEqual(audit.badAnchors, [], `broken report anchors: ${audit.badAnchors.join(', ')}`);
    assert.match(audit.h1, /processor project/i);
    assert.equal(net.bad.length, 0, `report HTTP errors: ${net.bad.join(', ')}`);
    if (screenshots) {
      await evaluate(`window.scrollTo({top:0,behavior:'instant'})`);
      await shot(`report-${width}.png`);
    }
    return {width, images: images.total, anchors: 0, pageWidth: audit.pageWidth};
  }

  await call('Page.enable');
  await call('Runtime.enable');
  await call('Network.enable');
  const results = {site: [], report: []};
  for (const width of [390, 1440]) {
    results.site.push(await runSiteTests(`${BASE}/`, width, {screenshots: true}));
    console.log(`PASS site ${BASE}/ ${width}px`);
    results.site.push(await runSiteTests('/', width, {screenshots: false}));
    console.log(`PASS site / ${width}px`);
    results.report.push(await runReportTests(`${BASE}/`, width, {screenshots: true}));
    console.log(`PASS report ${BASE}/report.html ${width}px`);
  }
  await writeFile(path.join(out, 'results.json'), JSON.stringify(results, null, 2) + '\n');
  console.log('PASS: static public site, both base paths and report at 390px/1440px; replay/explorer/PWM/video interactions; all local assets decode; no overflow, external pre-load requests, broken anchors or HTTP errors.');
} finally {
  clearTimeout(watchdog);
  sock?.close();
  browser.kill();
  await done;
  await new Promise((resolve) => server.close(resolve));
  await rm(profile, {recursive: true, force: true, maxRetries: 5, retryDelay: 200});
}
