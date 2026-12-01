// 0296 negative control: class-agnostic measurement of the owned-tech display.
// It does not know or care what the marker's class is named -- it looks at the
// children of the "… techs" strip and reports tag, cursor, radius, pointer-events,
// tick and text, so the same probe can run against the base page and the fix.
// Usage: node control.js <page-url> <chrome-port> <label>
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

const URL_ = process.argv[2];
const PORT = process.argv[3] || '9335';
const LABEL = process.argv[4] || '?';
const sleep = (ms) => new Promise(r => setTimeout(r, ms));

(async () => {
  const tmpProfile = path.join('/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0296', 'ctl-' + PORT);
  const chrome = spawn('/usr/sbin/google-chrome', ['--headless', '--no-sandbox', '--disable-gpu',
    '--remote-debugging-port=' + PORT, '--user-data-dir=' + tmpProfile, '--window-size=430,1700', 'about:blank'],
    { stdio: ['ignore', 'ignore', 'ignore'] });
  let targets = null;
  for (let i = 0; i < 80; i++) {
    try { const r = await fetch('http://127.0.0.1:' + PORT + '/json/list'); targets = await r.json(); if (targets && targets.length) break; } catch (e) {}
    await sleep(250);
  }
  const page = targets.find(t => t.type === 'page');
  const ws = new WebSocket(page.webSocketDebuggerUrl);
  let id = 0; const pending = new Map(); const listeners = [];
  ws.onmessage = (ev) => { const m = JSON.parse(ev.data);
    if (m.id && pending.has(m.id)) { const { res, rej } = pending.get(m.id); pending.delete(m.id); m.error ? rej(new Error(JSON.stringify(m.error))) : res(m.result); }
    else if (m.method) listeners.slice().forEach(f => f(m)); };
  await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
  const send = (method, params) => new Promise((res, rej) => { const i = ++id; pending.set(i, { res, rej }); ws.send(JSON.stringify({ id: i, method, params: params || {} })); });
  const once = (method, t = 15000) => new Promise((res, rej) => { const to = setTimeout(() => rej(new Error('timeout ' + method)), t);
    listeners.push(function f(m) { if (m.method === method) { clearTimeout(to); listeners.splice(listeners.indexOf(f), 1); res(m.params); } }); });
  const ev5 = async (expr) => { const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, userGesture: true });
    if (r.exceptionDetails) throw new Error(JSON.stringify(r.exceptionDetails).slice(0, 500)); return r.result.value; };

  await send('Page.enable'); await send('Runtime.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: 412, height: 915, deviceScaleFactor: 2, mobile: true });
  const loaded = once('Page.loadEventFired');
  await send('Page.navigate', { url: URL_ });
  await loaded; await sleep(400);

  // research the first affordable tech through the real button, so both pages
  // arrive at the same state: one owned tech on the board.
  const clicked = await ev5(`(() => { const b = document.querySelector('button.techbtn:not([disabled])'); if (!b) return null; b.click(); return b.getAttribute('data-tech'); })()`);
  await sleep(300);

  const m = await ev5(`(() => {
    const strip = document.querySelector('.tside.nord');
    const kids = Array.from(strip.children).filter(e => !e.classList.contains('tname'));
    return {
      page: document.title,
      researchedViaButton: ${JSON.stringify(clicked)},
      gold: S.gold.nord, techs: S.techs.nord.slice(),
      markers: kids.map(e => {
        const cs = getComputedStyle(e);
        return { tag: e.tagName, cls: e.className, text: e.textContent.trim(),
          cursor: cs.cursor, pointerEvents: cs.pointerEvents, radius: cs.borderTopLeftRadius,
          borderStyle: cs.borderTopStyle, textTransform: cs.textTransform,
          tick: !!e.querySelector('*') && /\\u2713|✓/.test(e.textContent) };
      })
    };
  })()`);

  console.log('== CONTROL ' + LABEL + ' :: ' + URL_);
  console.log(JSON.stringify(m, null, 1));

  // The playtest's defect, expressed without any class names:
  // an owned tech that is (or looks like) a clickable pill.
  const bad = m.markers.filter(k => k.tag === 'BUTTON' || k.cursor === 'pointer' || /999px/.test(k.radius) || k.pointerEvents !== 'none');
  console.log(bad.length
    ? 'CONTROL ' + LABEL + ': DEFECT PRESENT — ' + bad.length + ' owned marker(s) are/behave like a clickable pill: ' + JSON.stringify(bad)
    : 'CONTROL ' + LABEL + ': defect absent — owned marker is not a button, not pointer-cursored, not a 999px pill, and pointer-events:none');
  ws.close(); chrome.kill('SIGTERM');
  process.exit(bad.length ? 1 : 0);
})().catch(e => { console.log('CONTROL ERROR: ' + e.message); process.exit(2); });
