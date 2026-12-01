// 0301 ground-truth probe: how many treasures does the page actually place?
// Calls the page's own newState() N times for each board shape and counts tiles
// that carry a treasure. Read-only: it never touches S or the live game.
// Usage: node treasure-count-probe.js <page-url>
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

const URL_ = process.argv[2] || 'http://127.0.0.1:8974/index.html';
const OUT = process.argv[3] || './probe-out';
fs.mkdirSync(OUT, { recursive: true });
const sleep = (ms) => new Promise(r => setTimeout(r, ms));

(async () => {
  const chrome = spawn('/usr/sbin/google-chrome', ['--headless', '--no-sandbox', '--disable-gpu',
    '--hide-scrollbars', '--remote-debugging-port=9341', '--user-data-dir=' + path.join(OUT, 'profile'),
    '--window-size=430,900', 'about:blank'], { stdio: ['ignore', 'ignore', 'pipe'] });
  let stderr = ''; chrome.stderr.on('data', d => { stderr += d.toString(); });
  let targets = null;
  for (let i = 0; i < 80; i++) {
    try { const r = await fetch('http://127.0.0.1:9341/json/list'); targets = await r.json(); if (targets && targets.length) break; } catch (e) {}
    await sleep(250);
  }
  if (!targets || !targets.length) { console.log('FAIL chrome did not start'); console.log(stderr.slice(0, 600)); process.exit(1); }
  const page = targets.find(t => t.type === 'page');
  const ws = new WebSocket(page.webSocketDebuggerUrl);
  let id = 0; const pending = new Map(); const listeners = [];
  ws.onmessage = (ev) => { const m = JSON.parse(ev.data);
    if (m.id && pending.has(m.id)) { const { res, rej } = pending.get(m.id); pending.delete(m.id); m.error ? rej(new Error(JSON.stringify(m.error))) : res(m.result); }
    else if (m.method) listeners.slice().forEach(f => f(m)); };
  await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
  const send = (method, params) => new Promise((res, rej) => { const i = ++id; pending.set(i, { res, rej }); ws.send(JSON.stringify({ id: i, method, params: params || {} })); });
  const once = (method, t = 15000) => new Promise((res, rej) => { const to = setTimeout(() => rej(new Error('timeout ' + method)), t);
    listeners.push(function f(m) { if (m.method === method) { clearTimeout(to); res(m.params); } }); });
  const ev5 = async (expr) => { const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, userGesture: true });
    if (r.exceptionDetails) throw new Error('page exception: ' + JSON.stringify(r.exceptionDetails).slice(0, 700)); return r.result.value; };

  await send('Page.enable'); await send('Runtime.enable');
  const loaded = once('Page.loadEventFired');
  await send('Page.navigate', { url: URL_ });
  await loaded; await sleep(400);
  console.log('page: ' + await ev5('document.title'));

  const probe = (layoutExpr, n) => `(() => {
    const counts = {}; const kinds = {};
    for (let i = 0; i < ${n}; i++) {
      const st = newState(${layoutExpr});
      let c = 0;
      for (const k in st.tiles) { if (st.tiles[k].treasure) { c++; const kk = st.tiles[k].treasure.kind; kinds[kk] = (kinds[kk]||0)+1; } }
      counts[c] = (counts[c]||0)+1;
    }
    return { counts: counts, kinds: kinds };
  })()`;

  const v11 = await ev5(probe('fixedLayout({cols:7,rows:7})', 400));
  const v10 = await ev5(probe('fixedLayout({cols:6,rows:5})', 400));
  console.log('v1.1 7x7 (400 games): ' + JSON.stringify(v11));
  console.log('v1.0 6x5 (400 games): ' + JSON.stringify(v10));
  ws.close(); chrome.kill();
  process.exit(0);
})().catch(e => { console.log('FAIL ' + e.message); process.exit(1); });
