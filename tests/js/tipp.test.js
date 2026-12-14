/* Tip of the day (docs/app.js): today's tip until 17:00, then the next game day's, manual switch;
 * restarting a lost recalculation. Run with: node --test "tests/js/*.test.js". No network (fetch is mocked). */
'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const path = require('node:path');
const fs = require('node:fs');
const vm = require('node:vm');

const DOCS = path.join(__dirname, '../../docs');

function memStorage() {
  const m = new Map();
  return { getItem: (k) => (m.has(k) ? m.get(k) : null), setItem: (k, v) => m.set(k, String(v)), removeItem: (k) => m.delete(k) };
}

/** docs/i18n.js + docs/app.js in a sandbox without DOM (boot() waits for DOMContentLoaded, which never comes). */
function loadApp(fetchImpl) {
  const ctx = {
    console, setTimeout, clearTimeout, TextEncoder, TextDecoder, atob, btoa,
    fetch: (...a) => fetchImpl(...a),
    window: {},
    document: { readyState: 'loading', addEventListener() {}, documentElement: { setAttribute() {}, getAttribute() { return null; }, lang: '' } },
    localStorage: memStorage(),
    sessionStorage: memStorage(),
    location: { hostname: 'localhost', pathname: '/', hash: '' }
  };
  vm.createContext(ctx);
  vm.runInContext(fs.readFileSync(path.join(DOCS, 'i18n.js'), 'utf8'), ctx);
  vm.runInContext(fs.readFileSync(path.join(DOCS, 'app.js'), 'utf8'), ctx);
  return ctx.window.TSP;
}

const tip = (date, extra) => Object.assign({ date, recommendation: { vorspeise: { dish: 'V' }, hauptspeise: { dish: 'H' }, beilage: { dish: 'B' } } }, extra || {});
const WED = '2030-01-09';
const THU = '2030-01-10';
const MON = '2030-01-14';
const at = (hh, mm) => hh * 60 + (mm || 0);

test('pickTipDay: today\'s tip until 17:00, then the next one', () => {
  const TSP = loadApp();
  // morning: today.json = today, today_alt.json = provisional tip for tomorrow
  const main = tip(WED), alt = tip(THU, { provisional: true });
  let r = TSP.pickTipDay(main, alt, WED, at(9), null);
  assert.equal(r.which, 'today');
  assert.equal(r.d.date, WED);
  assert.equal(r.next.date, THU);
  // after lunch the engine has moved on: today.json = tomorrow, today_alt.json = today's tip
  const main2 = tip(THU), alt2 = tip(WED, { role: 'today' });
  r = TSP.pickTipDay(main2, alt2, WED, at(13, 30), null);
  assert.deepEqual([r.which, r.d.date, r.manual], ['today', WED, false]);
  r = TSP.pickTipDay(main2, alt2, WED, at(16, 59), null);
  assert.equal(r.d.date, WED);
  r = TSP.pickTipDay(main2, alt2, WED, at(17), null);
  assert.deepEqual([r.which, r.d.date], ['next', THU]);
});

test('pickTipDay: manual switch for the day it was set, ignored otherwise', () => {
  const TSP = loadApp();
  const main = tip(THU), alt = tip(WED);
  let r = TSP.pickTipDay(main, alt, WED, at(13), { day: WED, which: 'next' });
  assert.deepEqual([r.which, r.d.date, r.manual], ['next', THU, true]);
  r = TSP.pickTipDay(main, alt, WED, at(20), { day: WED, which: 'today' });
  assert.deepEqual([r.which, r.d.date, r.manual], ['today', WED, true]);
  r = TSP.pickTipDay(main, alt, WED, at(13), { day: '2030-01-08', which: 'next' }); // yesterday's choice
  assert.deepEqual([r.which, r.manual], ['today', false]);
  r = TSP.pickTipDay(tip(MON), null, '2030-01-12', at(10), { day: '2030-01-12', which: 'today' }); // no tip for today
  assert.deepEqual([r.which, r.d.date], ['next', MON]);
});

test('pickTipDay: weekend, stale or missing files never show a wrong day', () => {
  const TSP = loadApp();
  // Saturday: only Monday's tip
  let r = TSP.pickTipDay(tip(MON), { role: null, date: null }, '2030-01-12', at(10), null);
  assert.deepEqual([r.today, r.which, r.d.date], [null, 'next', MON]);
  // today_alt.json from yesterday (older run): ignored
  r = TSP.pickTipDay(tip(THU), tip('2030-01-08'), WED, at(13), null);
  assert.deepEqual([r.today, r.which, r.d.date], [null, 'next', THU]);
  // only today's tip (no next one yet): today, even in the evening
  r = TSP.pickTipDay(tip(WED), null, WED, at(21), null);
  assert.deepEqual([r.which, r.d.date], ['today', WED]);
  // stale today.json (yesterday) and no alt: shown as is (the page warns), no switch
  const stale = tip('2030-01-08');
  r = TSP.pickTipDay(stale, null, WED, at(9), null);
  assert.deepEqual([r.today, r.next, r.which], [null, null, null]);
  assert.equal(r.d, stale);
  // season over: no recommendation at all
  const over = { date: null, season_over: true, recommendation: null };
  r = TSP.pickTipDay(over, null, WED, at(9), null);
  assert.equal(r.d, over);
});

test('ghDispatch: restarts on-data on the configured branch', async () => {
  const calls = [];
  const TSP = loadApp((url, opts) => {
    calls.push({ url, opts });
    return Promise.resolve({ status: 204, ok: true, text: () => Promise.resolve('') });
  });
  await TSP.ghDispatch({ owner: 'someone', repo: 'tipps', branch: 'main', token: 'x' }, 'on-data.yml');
  assert.equal(calls.length, 1);
  assert.equal(calls[0].url, 'https://api.github.com/repos/someone/tipps/actions/workflows/on-data.yml/dispatches');
  assert.equal(calls[0].opts.method, 'POST');
  assert.deepEqual(JSON.parse(calls[0].opts.body), { ref: 'main' });
  const TSP2 = loadApp(() => Promise.resolve({ status: 403, ok: false, text: () => Promise.resolve('{"message":"Resource not accessible"}') }));
  await assert.rejects(TSP2.ghDispatch({ owner: 'someone', repo: 'tipps', branch: 'main', token: 'x' }, 'on-data.yml'), (e) => e.status === 403);
});

test('missingMenus: only menus that are really missing, never the age of the data', () => {
  const TSP = loadApp();
  // results come from the sandbox realm: compare as plain arrays
  const miss = (...a) => Array.from(TSP.missingMenus(...a));
  // menus.json: Tue served, Wed/Thu/Fri pending; the data was generated on Tue afternoon
  const status = { '2030-01-08': 'served', '2030-01-09': 'pending', '2030-01-10': 'pending', '2030-01-11': 'pending' };
  const statusOf = (x) => status[x] || null;
  const deadlineOf = (x) => TSP.deadlineFor(x, '12:00');
  const pending = ['2030-01-09', '2030-01-10', '2030-01-11'];
  const rome = (iso, hh) => TSP.romeToUtc(iso, hh, 0);
  // Wed 09:30, tip for Wed (computed Tue evening): nothing is missing, however old the data
  assert.deepEqual(miss([], pending, WED, rome(WED, 9), statusOf, deadlineOf, null), []);
  // Thu 09:30, tip for Thu still from Tue (Wed menu never entered): Wed is missing
  assert.deepEqual(miss([], pending, THU, rome(THU, 9), statusOf, deadlineOf, null), [WED]);
  // ...unless it was entered on this device (pending submission: status served)
  const withEntry = (x) => (x === WED ? 'served' : statusOf(x));
  assert.deepEqual(miss([], pending, THU, rome(THU, 9), withEntry, deadlineOf, null), []);
  // Wed 13:00, next day's tip: today's menu counts after the deadline – but not for a provisional tip
  assert.deepEqual(miss([], pending, THU, rome(WED, 13), statusOf, deadlineOf, null), [WED]);
  assert.deepEqual(miss([], pending, THU, rome(WED, 13), statusOf, deadlineOf, WED), []);
  assert.deepEqual(miss([], pending, THU, rome(WED, 11), statusOf, deadlineOf, null), []);
  // the engine's list is kept (deduplicated), served/unknown/free days and days outside 28 days are dropped
  const srv = ['2030-01-08', '2029-12-01', 'x', WED];
  assert.deepEqual(miss(srv, pending, THU, rome(THU, 9), statusOf, deadlineOf, null), [WED]);
});

test('recentBridges / bridgeText: bridge days of the last week before the tip, with the assumed dishes', () => {
  const TSP = loadApp();
  const bridge = (date, dishes, minP) => ({ date, status: 'free', bridge: { min_p: minP || 0.5, dishes } });
  const rows = [
    { date: '2030-01-04', status: 'served' },
    bridge('2030-01-07', [{ cat: 'vorspeise', dish: 'Arrabbiata', p: 0.24, assumed: false },
      { cat: 'beilage', dish: 'Reis', p: 0.54, assumed: true }]),
    { date: '2030-01-08', status: 'free' },
    bridge('2029-12-27', [{ cat: 'beilage', dish: 'Reis', p: 0.3, assumed: false }])
  ];
  const dates = (a) => Array.from(a, (r) => r.date);
  // Wednesday after the bridge Monday: shown; the old one (13 days before) and the target itself are not
  assert.deepEqual(dates(TSP.recentBridges(rows, WED, 7)), ['2030-01-07']);
  assert.deepEqual(dates(TSP.recentBridges(rows, '2030-01-07', 7)), []);
  assert.deepEqual(dates(TSP.recentBridges(rows, '2030-01-15', 7)), []);
  assert.deepEqual(dates(TSP.recentBridges(null, WED, 7)), []);
  // German by default: date, category, dish and probability; only the assumed dishes
  const txt = TSP.bridgeText(rows[1]);
  assert.match(txt, /^Brückentag 07\.01\./);
  assert.match(txt, /Beilage: Reis \(54\s?%\)/);
  assert.doesNotMatch(txt, /Arrabbiata/);
  // nothing assumed: says so, with the threshold
  assert.match(TSP.bridgeText(rows[3]), /≥ 50\s?%/);
});

test('tipMessages: 3 different messages a day, stable all day, other messages, oggi/domani/weekday', () => {
  const TSP = loadApp();
  const dishes = { v: 'Minestrone', h: 'Gulasch', b: 'Pommes $&' };
  const msgs = (date, today, page, n) => Array.from(TSP.tipMessages(dishes, date, today, page, n));
  const day = msgs(WED, WED, 0);
  assert.equal(day.length, 3);
  assert.equal(new Set(day).size, 3);
  for (const m of day) {
    // every dish in order, the replacement taken literally, no placeholder left
    assert.match(m, /Minestrone.*Gulasch.*Pommes \$&/);
    assert.doesNotMatch(m, /[{}]/);
    assert.doesNotMatch(m, /domani|lunedì|mercoledì/i);
  }
  assert.deepEqual(msgs(WED, WED, 0), day, 'the same all day long');
  // all pages together: the whole list once, without repeats, then it starts again
  const all = msgs(WED, WED, 0, 999);
  assert.ok(all.length >= 15, 'enough messages to choose from');
  assert.equal(new Set(all).size, all.length);
  const walk = [];
  for (let p = 0; p * 3 < all.length; p++) walk.push(...msgs(WED, WED, p));
  assert.deepEqual(walk.slice(0, all.length).sort(), all.slice().sort());
  assert.deepEqual(msgs(WED, WED, 1), all.slice(3, 6));
  // other days: another order
  const order = (d) => msgs(d, d, 0, 999).map((m) => m.replace(/\b(?:o|O)ggi\b/g, '')).join('|');
  assert.notEqual(order(WED), order(THU));
  // tip for tomorrow / for Monday: no "oggi"
  for (const m of msgs(THU, WED, 0, 999)) assert.doesNotMatch(m, /\boggi\b/i);
  assert.ok(msgs(THU, WED, 0, 999).some((m) => /\b[Dd]omani\b/.test(m)));
  assert.ok(msgs(MON, '2030-01-11', 0, 999).some((m) => /\b[Ll]unedì(?=[ :,])/.test(m)));
  // missing dish: a dash, never "undefined"
  assert.match(TSP.tipMessages({ v: 'A', h: 'B' }, WED, WED, 0, 1)[0], /A, B e –/);
});
