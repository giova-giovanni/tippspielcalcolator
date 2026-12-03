/* UI texts (docs/i18n.js) – run with: node --test "tests/js/*.test.js" */
'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const path = require('node:path');
const fs = require('node:fs');
const vm = require('node:vm');

const DOCS = path.join(__dirname, '../../docs');
const nonEmpty = (s) => typeof s === 'string' && s.trim().length > 0;

function loadI18n() {
  const ctx = {
    window: {},
    localStorage: { getItem: () => null },
    document: { documentElement: { setAttribute() {}, lang: '' } }
  };
  vm.createContext(ctx);
  vm.runInContext(fs.readFileSync(path.join(DOCS, 'i18n.js'), 'utf8'), ctx);
  return ctx.window.I18N;
}

test('i18n: same keys in DE and IT, same placeholders, no empty text', () => {
  const { de, it } = loadI18n();
  const a = Object.keys(de), b = Object.keys(it);
  assert.deepEqual(a.filter((k) => !(k in it)), [], 'chiavi solo in DE');
  assert.deepEqual(b.filter((k) => !(k in de)), [], 'chiavi solo in IT');
  for (const k of a) assert.ok(nonEmpty(de[k]) && nonEmpty(it[k]), `testo vuoto: ${k}`);
  const ph = (s) => (s.match(/\{\w+\}/g) || []).sort().join(',');
  for (const k of a) assert.equal(ph(de[k]), ph(it[k]), `segnaposto diversi in ${k}`);
});

test('i18n: every key used by app.js exists (literal keys and run-time families)', () => {
  const { de } = loadI18n();
  const src = fs.readFileSync(path.join(DOCS, 'app.js'), 'utf8');
  // keys built at run time, e.g. t('week.state.' + st): every member must exist
  const DYNAMIC = {
    'cat.': ['vorspeise', 'hauptspeise', 'beilage'],
    'catS.': ['vorspeise', 'hauptspeise', 'beilage'],
    'tab.': ['heute', 'woche', 'statistik', 'rangliste', 'backtest', 'datenbank', 'eingabe', 'mehr'],
    'theme.': ['auto', 'light', 'dark'],
    'today.next.': ['break', 'weekend', 'free', 'deadline', 'menu'],
    'wd.': ['0', '1', '2', '3', '4', '5', '6'],
    'wdl.': ['0', '1', '2', '3', '4', '5', '6'],
    'week.state.': ['used', 'blocked', 'past', 'free'],
    'bt.split.': ['tune', 'validation', 'test'],
    'model.': ['heuristic', 'frequency', 'ml', 'ensemble'],
    'status.': ['served', 'free', 'unknown', 'pending'],
    'strategy.': ['week_planner', 'greedy']
  };
  for (const [pre, members] of Object.entries(DYNAMIC)) {
    for (const m of members) assert.ok(pre + m in de, `chiave mancante: ${pre + m}`);
  }
  const families = new Set([...src.matchAll(/\b(?:t|tOr)\('([\w.]+\.)'\s*\+/g)].map((m) => m[1]));
  for (const f of families) assert.ok(f in DYNAMIC, `famiglia di chiavi dinamica non controllata: ${f}`);
  // literal keys: t('x.y') and label: 'x.y' in the navigation lists (table labels such as 'n' are plain text)
  const literal = new Set([
    ...[...src.matchAll(/\b(?:t|tOr)\('([\w.]+)'\s*[,)]/g)].map((m) => m[1]),
    ...[...src.matchAll(/\blabel: '(\w+\.[\w.]+)'/g)].map((m) => m[1])
  ]);
  const missing = [...literal].filter((k) => !(k in de));
  assert.deepEqual(missing, [], 'chiavi usate in app.js ma non definite');
  assert.ok(literal.size > 100, 'troppo poche chiavi trovate: regex rotta?');
});
