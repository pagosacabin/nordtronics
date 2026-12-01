// 0296 harness: drive the v1.1 page in headless Chrome over CDP (no npm deps).
// Proves the three states the task names:
//   A. turn start      -> research buttons clickable, gold cost on each, tapping researches
//   B. after research  -> owned tech is a non-button marker; tapping it does nothing
//   C. after a move    -> research buttons disabled with the reason text visible
// Usage: node harness.js <page-url> <out-dir>
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

const URL_ = process.argv[2] || 'http://127.0.0.1:8971/index.html';
const OUT = process.argv[3] || './out';
fs.mkdirSync(OUT, { recursive: true });
const LOG = [];
function log(...a) { const s = a.join(' '); LOG.push(s); console.log(s); }
function assert(cond, msg) { if (!cond) { log('FAIL ' + msg); throw new Error('assertion failed: ' + msg); } log('PASS ' + msg); }
const sleep = (ms) => new Promise(r => setTimeout(r, ms));

(async () => {
  const chrome = spawn('/usr/sbin/google-chrome', [
    '--headless', '--no-sandbox', '--disable-gpu', '--hide-scrollbars',
    '--remote-debugging-port=9333',
    '--user-data-dir=' + path.join(OUT, 'profile'),
    '--window-size=430,1700', 'about:blank'
  ], { stdio: ['ignore', 'ignore', 'pipe'] });
  let stderr = '';
  chrome.stderr.on('data', d => { stderr += d.toString(); });

  let targets = null;
  for (let i = 0; i < 80; i++) {
    try {
      const r = await fetch('http://127.0.0.1:9333/json/list');
      targets = await r.json();
      if (targets && targets.length) break;
    } catch (e) { /* not up yet */ }
    await sleep(250);
  }
  if (!targets || !targets.length) { log('FAIL chrome did not start'); log(stderr.slice(0, 800)); process.exit(1); }
  const page = targets.find(t => t.type === 'page');
  const ws = new WebSocket(page.webSocketDebuggerUrl);
  let id = 0; const pending = new Map(); const listeners = [];
  ws.onmessage = (ev) => {
    const m = JSON.parse(ev.data);
    if (m.id && pending.has(m.id)) { const { res, rej } = pending.get(m.id); pending.delete(m.id); m.error ? rej(new Error(JSON.stringify(m.error))) : res(m.result); }
    else if (m.method) listeners.slice().forEach(f => f(m));
  };
  await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
  const send = (method, params) => new Promise((res, rej) => { const i = ++id; pending.set(i, { res, rej }); ws.send(JSON.stringify({ id: i, method, params: params || {} })); });
  const once = (method, timeout = 15000) => new Promise((res, rej) => {
    const t = setTimeout(() => rej(new Error('timeout waiting ' + method)), timeout);
    listeners.push(function f(m) { if (m.method === method) { clearTimeout(t); listeners.splice(listeners.indexOf(f), 1); res(m.params); } });
  });
  const ev5 = async (expr, awaitPromise = false) => {
    const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise, userGesture: true });
    if (r.exceptionDetails) throw new Error('page exception: ' + JSON.stringify(r.exceptionDetails).slice(0, 800));
    return r.result.value;
  };

  await send('Page.enable'); await send('Runtime.enable');
  await send('Emulation.setDeviceMetricsOverride', { width: 412, height: 915, deviceScaleFactor: 2, mobile: true });
  const loaded = once('Page.loadEventFired');
  await send('Page.navigate', { url: URL_ });
  await loaded;
  await sleep(500);
  log('== harness start ' + new Date().toISOString() + ' :: ' + URL_);
  log('page title: ' + await ev5('document.title'));

  const SNAP = `(() => {
    const bar = document.getElementById('techBar');
    const label = bar.querySelector('.tresearch .tlabel');
    const btns = Array.from(bar.querySelectorAll('button.techbtn'));
    const owns = Array.from(bar.querySelectorAll('.techown'));
    return {
      gold: S.gold.nord, emberGold: S.gold.ember, techs: S.techs.nord.slice(), ply: S.ply, turn: S.turn,
      logCount: document.querySelectorAll('.log div').length,
      researchLabel: label ? label.textContent.trim().replace(/\\s+/g, ' ') : null,
      why: (bar.querySelector('.tresearch .why') || {}).textContent || null,
      buttons: btns.map(b => ({
        tech: b.getAttribute('data-tech'), text: b.textContent.trim().replace(/\\s+/g, ' '),
        cost: (b.querySelector('.cost') || {}).textContent || null,
        disabled: b.disabled, cursor: getComputedStyle(b).cursor,
        borderBottom: getComputedStyle(b).borderBottomWidth,
        bg: getComputedStyle(b).backgroundColor,
        borderStyle: getComputedStyle(b).borderTopStyle,
        radius: getComputedStyle(b).borderTopLeftRadius,
        boxShadow: getComputedStyle(b).boxShadow,
        h: Math.round(b.getBoundingClientRect().height)
      })),
      owned: owns.map(o => ({
        tag: o.tagName, text: o.textContent.trim().replace(/\\s+/g, ' '),
        cursor: getComputedStyle(o).cursor, pointerEvents: getComputedStyle(o).pointerEvents,
        tabIndex: o.tabIndex, role: o.getAttribute('role'), title: o.title,
        borderStyle: getComputedStyle(o).borderTopStyle, radius: getComputedStyle(o).borderTopLeftRadius,
        textTransform: getComputedStyle(o).textTransform, letterSpacing: getComputedStyle(o).letterSpacing,
        hasTick: !!o.querySelector('.tick')
      })),
      techBarBg: getComputedStyle(bar).backgroundColor
    };
  })()`;

  const rectOf = (sel) => ev5(`(() => { const e = document.querySelector(${JSON.stringify(sel)}); if (!e) return null;
      e.scrollIntoView({block:'center'}); const r = e.getBoundingClientRect();
      return {x: Math.round(r.x + r.width/2), y: Math.round(r.y + r.height/2), w: Math.round(r.width), h: Math.round(r.height)}; })()`);

  const tap = async (sel) => {
    const p = await rectOf(sel);
    if (!p) throw new Error('tap: no element ' + sel);
    await send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: p.x, y: p.y }] });
    await sleep(40);
    await send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] });
    await sleep(250);
    return p;
  };

  const shot = async (name, sel) => {
    let clip;
    if (sel) {
      const p = await rectOf(sel);
      clip = { x: Math.max(0, p.x - p.w / 2 - 12), y: Math.max(0, p.y - p.h / 2 - 12), width: p.w + 24, height: p.h + 24, scale: 3 };
    } else {
      const m = await send('Page.getLayoutMetrics');
      const cs = m.cssContentSize || m.contentSize;
      clip = { x: 0, y: 0, width: Math.ceil(cs.width), height: Math.ceil(cs.height), scale: 1 };
    }
    const r = await send('Page.captureScreenshot', { format: 'png', clip, captureBeyondViewport: !!sel ? false : true });
    fs.writeFileSync(path.join(OUT, name), Buffer.from(r.data, 'base64'));
    log('shot ' + name + ' ' + JSON.stringify(clip));
  };

  /* ---------------- State A: turn start ---------------- */
  let a = await ev5(SNAP);
  log('A snapshot: ' + JSON.stringify(a));
  assert(a.researchLabel && /Research Nordhold/.test(a.researchLabel), 'A: research row labelled "Research Nordhold" (' + a.researchLabel + ')');
  assert(a.buttons.length === 4, 'A: four research buttons offered at turn start (got ' + a.buttons.length + ')');
  assert(a.buttons.every(b => b.cost && /\d+g/.test(b.cost)), 'A: every research button shows its gold cost (' + a.buttons.map(b => b.tech + '=' + b.cost).join(', ') + ')');
  const enabledA = a.buttons.filter(b => !b.disabled).map(b => b.tech);
  assert(enabledA.length === 2 && enabledA.indexOf('smithing') >= 0 && enabledA.indexOf('fortification') >= 0,
    'A: the 10g techs are clickable with 10 gold, the 15g ones disabled (' + enabledA.join(',') + ')');
  assert(a.buttons.every(b => b.cursor === 'pointer' || b.disabled), 'A: enabled buttons show the pointer cursor');
  assert(a.buttons.every(b => b.borderStyle === 'solid' && b.radius === '9px'), 'A: research buttons are solid, rounded 9px buttons: ' + a.buttons.map(b => b.tech + ' ' + b.borderStyle + '/' + b.radius + '/' + b.h + 'px').join(', '));
  assert(a.buttons.filter(b => !b.disabled).every(b => b.boxShadow !== 'none') && a.buttons.filter(b => b.disabled).every(b => b.boxShadow === 'none'),
    'A: raised shadow on the actionable buttons only (disabled ones lie flat)');
  assert(a.owned.length === 2 && a.owned.every(o => o.text === 'none'), 'A: both sides start with the "none" marker, no owned techs (' + a.owned.map(o => o.text).join('/') + ')');
  assert(a.gold === 10 && a.turn === 'nord', 'A: fresh game, Nordhold to move, 10 gold');
  await shot('A1-turn-start-full.png');
  await shot('A2-turn-start-techbar.png', '#techBar');

  /* ---------------- State B: research fires, owned display is inert ---------------- */
  await tap('button.techbtn[data-tech="smithing"]');
  let b = await ev5(SNAP);
  log('B snapshot: ' + JSON.stringify(b));
  assert(b.gold === 0 && b.techs.indexOf('smithing') >= 0, 'B: tapping Smithing researched it (-10 gold, tech owned)');
  assert(b.buttons.every(x => x.tech !== 'smithing'), 'B: the researched tech is no longer offered as a button');
  assert(/smithing/i.test(b.owned[0].text) && b.owned[0].hasTick, 'B: owned tech renders in the owned list with a tick (' + b.owned[0].text + ')');
  assert(b.owned[0].textTransform === 'uppercase', 'B: owned tech renders in the small-caps marker register, not button text');
  assert(b.owned[0].tag === 'SPAN', 'B: owned tech is a SPAN, not a button');
  assert(b.owned[0].cursor === 'default', 'B: owned tech cursor is default (not pointer)');
  assert(b.owned[0].pointerEvents === 'none', 'B: owned tech ignores pointer events');
  assert(b.owned[0].tabIndex === -1 && b.owned[0].role !== 'button', 'B: owned tech is not focusable as a button');
  assert(b.owned[0].radius === '3px' && !/999px/.test(b.owned[0].radius), 'B: owned tech is squared (3px radius), not the old 999px pill that matched the buttons');
  log('B shape contrast: owned ' + b.owned[0].radius + ' ' + b.owned[0].borderStyle + ' vs button ' + b.buttons[0].radius + ' ' + b.buttons[0].borderStyle + ' (btn height ' + b.buttons[0].h + 'px)');
  assert(/dashed/.test(b.owned[0].borderStyle), 'B: owned tech uses the dashed marker styling, not the button/pill look');
  assert(b.why && /one tech per turn/.test(b.why), 'B: reason text visible after researching (' + b.why + ')');
  assert(b.buttons.every(x => x.disabled), 'B: with 0 gold and one tech already taken, every remaining button is disabled');
  assert(b.buttons.every(x => x.cost && /\d+g/.test(x.cost)), 'B: costs stay shown on the disabled buttons');
  await shot('B1-after-research-full.png');
  await shot('B2-after-research-techbar.png', '#techBar');

  // tapping the owned display must do nothing at all
  const before = await ev5(SNAP);
  const ownerSel = '.tside.nord .techown';
  const pt = await tap(ownerSel);
  const after = await ev5(SNAP);
  assert(JSON.stringify(before) === JSON.stringify(after), 'B: touch-tapping the owned tech changed nothing (tap at ' + pt.x + ',' + pt.y + ')');

  /* ---------------- State C: after a move ---------------- */
  // Fresh game, then move a ready Nordhold stack one tile through the real UI.
  await ev5(`(() => { const b = document.getElementById('newGameBtn'); b.click(); b.click(); })()`);
  await sleep(300);
  const mv = await ev5(`(() => {
    const ids = Object.keys(S.tiles).filter(id => S.tiles[id].owner === 'nord' && movable(S.tiles[id]) > 0 && isRevealed('nord', id));
    for (const id of ids) {
      const dest = Object.keys(moveDestinations(id, 'nord'));
      if (dest.length) return { from: id, to: dest[0] };
    }
    return null;
  })()`);
  log('C move chosen: ' + JSON.stringify(mv));
  assert(!!mv, 'C: found a ready Nordhold stack with a legal move');
  await tap(`button.tile[data-tile="${mv.from}"]`);
  const sel = await ev5('ui.sel');
  log('C selected after first tap: ' + sel);
  assert(sel === mv.from, 'C: first tap selected the stack ' + mv.from);
  // after the first tap the reachable neighbours are marked; second tap moves
  const reachable = await ev5(`Array.from(document.querySelectorAll('button.tile.reachable')).map(e => e.getAttribute('data-tile'))`);
  log('C reachable tiles marked: ' + JSON.stringify(reachable));
  assert(reachable.indexOf(mv.to) >= 0, 'C: destination ' + mv.to + ' is marked reachable');
  await tap(`button.tile[data-tile="${mv.to}"]`);
  const c = await ev5(SNAP);
  log('C snapshot: ' + JSON.stringify(c));
  const acted = await ev5('actedThisTurn("nord")');
  log('C actedThisTurn(nord) = ' + acted + ', ui.sel = ' + JSON.stringify(await ev5('ui.sel')));
  assert(acted === true, 'C: the move counted as this turn\'s action');
  assert(c.buttons.length > 0 && c.buttons.every(x => x.disabled), 'C: every research button is disabled after moving');
  assert(c.why && /research comes first, before moving or building/.test(c.why), 'C: the reason text is visible (' + c.why + ')');
  await shot('C1-after-move-full.png');
  await shot('C2-after-move-techbar.png', '#techBar');

  /* ---------------- dark theme, same states ---------------- */
  await send('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-color-scheme', value: 'dark' }] });
  await sleep(250);
  await shot('D1-dark-techbar-after-move.png', '#techBar');
  log('D: dark-theme techbar captured (recomputed styles follow the media query without a reload)');

  const summary = LOG.slice();
  fs.writeFileSync(path.join(OUT, 'harness.log'), summary.join('\n') + '\n');
  log('== ALL ASSERTIONS PASSED');
  ws.close(); chrome.kill('SIGTERM');
  process.exit(0);
})().catch(async (err) => {
  log('HARNESS ERROR: ' + err.message);
  try { fs.writeFileSync(path.join(OUT, 'harness.log'), LOG.join('\n') + '\n'); } catch (e) {}
  process.exit(2);
});
