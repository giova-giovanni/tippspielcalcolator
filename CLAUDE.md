# CLAUDE.md

Sito statico su GitHub Pages (`docs/`) + motore Python che ogni giorno ricalcola il consiglio del
Tippspiel. Il sito contiene anche il **Piano** (routine, pranzo → cena, allenamento, peso): i suoi
dati personali restano solo nel browser.

## Architettura

- `engine/` (Python 3.11): `python -m engine.pipeline` = ingest → analyze → backtest → recommend →
  site; scrive `docs/data/*.json` (cifrati AES-GCM se c'è `SITE_PASSPHRASE`). `today.json` = giorno
  scelto dal motore; `today_alt.json` (`site.alt_tip`) = secondo tipp: prima delle 12:00 il prossimo
  giorno (provvisorio), dopo il tipp di oggi come il sito l'ha mostrato (dal `today.json` precedente).
- `docs/` (vanilla JS, niente framework/npm/build):
  - `app.js`: Tippspiel, router (`ROUTES` per il primo segmento dell'hash, `TABS` per la barra),
    helper (`h()`, `t()`, `store`), loader `load()` con decrittazione, `window.TSP` per il Piano;
    scheda Eingabe: `commitRows()` scrive più righe CSV con un solo commit (giocate dei colleghi,
    solo dopo le 12:00 del giorno – regola 6); funzioni pure testate in `tests/js/eingabe.test.js`;
    tipp del giorno: `pickTipDay()` sceglie per data tra `today.json` e `today_alt.json` (tipp di oggi
    fino alle 17:00, poi il prossimo; switch manuale), testato in `tests/js/tipp.test.js`; inserimenti
    non elaborati dopo 15 min → avviso + `ghDispatch()` (riavvia `on-data`);
  - `i18n.js`: testi DE/IT; `style.css`: variabili chiaro/scuro;
  - Piano: `piano-core.js` (logica pura senza DOM: `window.PianoCore` + `module.exports`),
    `piano.js` (viste `#/piano`, `#/piano/corpo`, `#/piano/training`, `#/piano/impostazioni`,
    registrate con `TSP.addRoute`), `piano.css`, contenuti statici `piano/*.json`. Pranzo = `primo`
    (solo primo) o `secondo` (secondo + contorno), mai tutti e tre; `all`/`noPrimo`/`halfPrimo`/`bis`
    sono vecchi valori ancora letti.
- `.github/workflows/`: `daily.yml` e `on-data.yml` (pipeline + commit del bot su `main`; checkout
  dello stato attuale del branch, non del commit che ha avviato il run), `tests.yml` (pytest + node per
  PR e branch). Il cron di `daily` parte con ore di ritardo (GitHub; da fine ottobre 2026 sempre dopo le 12:00): i consigli arrivano
  da `on-data` dopo gli inserimenti; il sito avvisa per menù mancanti (`missingMenus()` in `app.js`), mai
  per l'età dei dati.

## Comandi

```bash
python -m pip install -r requirements.txt
python -m pytest -q
node --test "tests/js/*.test.js"     # Node >= 22; "node --test tests/js" non accetta una cartella
python -m engine.pipeline --daily
python -m http.server -d docs 8000   # anteprima su http://localhost:8000
```

## Regole

- **Privacy (regola dura)**: repo e sito sono pubblici. Profilo, pesate, check e note del Piano
  stanno solo in `localStorage` con chiavi `tsp.piano.*` (via `TSP.pstore`): mai in file del repo,
  commit, URL/hash, log o test. Nei test solo profili fittizi. Export/import toccano solo
  `tsp.piano.*` (mai il token GitHub). Nei testi del repo niente nomi, misure, abitudini o luoghi
  personali. Prima di ogni commit controllare il diff.
- **CSP** (`docs/index.html`): script solo da `'self'` e `cdn.jsdelivr.net` (Chart.js 4.4.1 con SRI),
  `connect-src` solo `'self'` e `api.github.com`; niente script inline, nessun CDN o font nuovo.
- **i18n**: ogni testo nuovo in DE e IT in `docs/i18n.js` (Piano: chiavi `piano.*`); i nomi dei
  piatti restano in tedesco. `tests/js/content.test.js` controlla la parità delle chiavi.
- **Stile**: IIFE, `var`, `h()` (solo testo, mai `innerHTML` con dati), `t()`, `store`; CSS con le
  variabili esistenti; mobile-first a 360 px, tap target ≥ 44 px, niente scroll orizzontale.
- **Non toccare**: `engine/model.py`, `recommend.py`, `rules.py`, `race.py`, `backtest.py`,
  `analyze.py`, `ingest.py`; i file generati `docs/data/*.json`; `data/*.csv`; `index.html` nella
  root (solo rimando a `docs/`; Pages deve pubblicare da `main` + `/docs`). Workflow: solo aggiunte minime e motivate.
- `tests/test_dish_nutrition.py` non deve mai fallire per un piatto nuovo (regole di riserva +
  avviso): fallisce solo con file malformati o valori non plausibili.
- **Git**: lavorare su un branch (es. `feature/piano`) con PR verso `main`; mai push diretto su
  `main`, mai `--force`. Il bot committa ogni giorno su `main`: prima di aprire o aggiornare una PR,
  `git fetch` e merge di `main` nel branch.
