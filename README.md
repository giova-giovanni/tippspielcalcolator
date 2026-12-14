# Tippspiel Essen – Tipp-Rechner

> **Kurz auf Deutsch.** Diese Seite rechnet jeden Arbeitstag den besten Tipp (Vorspeise / Hauptspeise /
> Beilage) für das Mittagsmenü-Tippspiel aus – für *Johannes Paul III*. Die Daten
> kommen aus der Excel-Tabelle, aus `data/*.csv` oder aus dem Formular „Eingabe“ der Website. Eine
> GitHub Action (Python) rechnet Statistik, Backtest und Empfehlung neu und schreibt `docs/data/*.json`;
> GitHub Pages zeigt die Website (`docs/`) an – optimiert fürs Handy, Sprache Deutsch (umschaltbar auf
> Italienisch). Die Empfehlung hält Regel 4 ein (gleiches Gericht max. 2× pro Woche, nie an
> aufeinanderfolgenden Tagen) und benutzt **nie** die Tipps der anderen Mitspieler (Regel 6; getestet:
> auch die Tipps der Vortage würden die Prognose nicht verbessern).
> Einrichtung: Branch in `main` mergen → Settings → Pages → *Deploy from a branch* → `main` / `/docs` →
> Settings → Actions → *Read and write permissions* → Actions → **on-data** → *Run workflow*.
> Der Rest dieser Anleitung ist auf Italienisch.

---

## Che cos'è

Un piccolo sistema che, ogni giorno lavorativo, consiglia la giocata migliore per il *Tippspiel*
(pronostico del menù del pranzo aziendale): **antipasto (Vorspeise),
piatto principale (Hauptspeise) e contorno (Beilage)**, da inviare entro le **12:00**.

- Il motore Python analizza lo storico dei menù (dal 25.10.2024 in poi), stima la probabilità di ogni
  piatto per il giorno target e sceglie la combinazione con il **massimo valore atteso di punti**,
  rispettando la regola 4 sulle mie giocate (`config.json → me = "Johannes Paul III"`).
- Il sito (GitHub Pages, cartella `docs/`) mostra il consiglio del giorno, la pianificazione della
  settimana, statistiche, classifica, backtest, il database dei menù e un modulo per inserire nuovi dati.
  Barra in basso: *Tipp · Woche · Rangliste · Eingabe · Mehr* (in *Mehr*: Statistik, Backtest, Daten).
  Il sito serve solo il Tippspiel (il vecchio «Piano» con peso, pasti e allenamento è stato tolto nel
  dicembre 2026; se sul telefono restano suoi dati, *Mehr* offre di cancellarli).
- Interfaccia in tedesco con pulsante per l'italiano; i nomi dei piatti restano sempre in tedesco.

## Architettura

```
 ┌──────────────────────────┐  ┌──────────────────────────┐  ┌─────────────────────────────┐
 │ Excel                    │  │ CSV modificati a mano     │  │ Sito → scheda "Eingabe"     │
 │ data/raw/                │  │ data/menus.csv            │  │ (commit via GitHub API con  │
 │  "Tippspiel Essen.xlsx"  │  │ data/tips.csv             │  │  token personale)           │
 └────────────┬─────────────┘  └────────────┬─────────────┘  └──────────────┬──────────────┘
              └──────────── push su main ───┴───────────────────────────────┘
                                            │            + cron lun–ven 05:17 UTC (daily.yml)
                                            ▼
              ┌──────────────────────────────────────────────────────────────┐
              │ GitHub Actions (on-data.yml / daily.yml), Python 3.11        │
              │  engine.pipeline:                                            │
              │   ingest (solo se l'hash dell'xlsx è cambiato)               │
              │   → refresh CSV (colonne *_norm, points)                     │
              │   → analyze → backtest → recommend → site                    │
              │  → commit di docs/data, data/*.csv, reports come             │
              │    github-actions[bot]                                       │
              └──────────────────────────────┬───────────────────────────────┘
                                             ▼
                          docs/data/*.json  (+ reports/*.md)
                                             ▼
              ┌──────────────────────────────────────────────────────────────┐
              │ GitHub Pages: docs/index.html + app.js legge docs/data/*.json│
              │ (opzionale: JSON cifrati AES-GCM, il browser chiede la frase)│
              └──────────────────────────────────────────────────────────────┘
```

Workflow in `.github/workflows/`:

| File | Quando | Cosa fa |
|---|---|---|
| `daily.yml` | cron lun–ven 05:17 UTC + run di riserva 07:47 UTC + manuale. **In pratica GitHub lo avvia con ore di ritardo** (ott.–dic. 2026: tra le 10 e le 17 UTC; dal 28.10 sempre dopo la chiusura delle 12:00) | `python -m engine.pipeline --daily` (salta il backtest se esiste già), commit + push; il run di riserva non fa niente se `today.json` è già stato aggiornato oggi. Serve da rete di sicurezza: il consiglio del giorno dopo arriva da `on-data` appena si inserisce il menù |
| `on-data.yml` | push su `main` che tocca `data/**`, `engine/**`, `requirements.txt` o il workflow stesso + manuale (opzioni *tune*, *force_ingest*) | pipeline completa, commit + push; `pytest` in un job separato, in parallelo |
| `tests.yml` | pull request e push su branch diversi da `main` | `pytest` e, in parallelo, i test JS (tipp del giorno, scheda Eingabe, testi; `node --test`) |

I due workflow della pipeline condividono il gruppo di concorrenza `pipeline` (mai due esecuzioni
in parallelo) e ogni run parte dallo **stato attuale del branch**, non dal commit che l'ha avviato: un run
rimasto in coda (es. menù inserito pochi secondi dopo le giocate dei colleghi) riparte così dal commit del
bot del run precedente invece di andarci in conflitto ed essere scartato. In `on-data` i test girano in un job a parte: se un test fallisce il run diventa rosso
(e GitHub manda un'e-mail), ma i nuovi menù/tipp arrivano comunque sul sito. Prima `pytest` girava
prima del commit, e un test legato ai dati del 09.10.2026 bloccava ogni inserimento dal sito; ora i
test che usano i dati reali lavorano su uno snapshot fisso (`SNAPSHOT_DAY` / `SNAPSHOT_LAST_SERVED`).
I push fatti dal bot con il `GITHUB_TOKEN` **non** riattivano nessun workflow, quindi non ci sono cicli; i push fatti dal sito con il token personale invece sì (ed è voluto).

## Prima configurazione

1. **Merge del branch in `main`** (pull request → *Merge*), così workflow e sito finiscono su `main`.
2. **GitHub Pages**: *Settings → Pages → Build and deployment → Source: Deploy from a branch →
   Branch `main`, cartella `/docs` → Save*. Dopo 1–2 minuti il sito è su
   `https://<utente>.github.io/<repo>/` (qui: `https://giova-giovanni.github.io/tippspielcalcolator/`).
   - Alternativa: *Source: GitHub Actions* **e** variabile di repository `PAGES_MODE=actions`
     (*Settings → Secrets and variables → Actions → Variables → New repository variable*).
     Allora il job `deploy` di `daily.yml`/`on-data.yml` pubblica `docs/` dopo ogni esecuzione.
     Senza la variabile il job `deploy` viene saltato.
3. **Permessi delle Actions**: *Settings → Actions → General → Workflow permissions → Read and write
   permissions → Save* (serve per il commit del bot).
4. **Prima esecuzione**: scheda *Actions* → se richiesto *I understand my workflows, go ahead and enable
   them* → workflow **on-data** → *Run workflow* (branch `main`). Dura ~1–2 minuti; poi il sito ha dati
   freschi. Da lì in avanti `daily` gira da solo ogni mattina feriale.
5. (Opzionale) **Cifratura**: *Settings → Secrets and variables → Actions → New repository secret*
   `SITE_PASSPHRASE` = una frase lunga. Al prossimo run i `docs/data/*.json` vengono cifrati e il sito
   chiede la frase una volta (salvata solo nel browser). Vedi [Privacy](#privacy-e-limiti-di-github-free).
6. **`index.html` nella radice**: solo un rimando a `docs/` (il vecchio blog di viaggi è stato rimosso il
   30.11.2026). Serve se Pages per sbaglio pubblica dalla radice (`/ (root)`) invece che da `/docs`:
   il sito del Tippspiel si apre comunque (su `…/tippspielcalcolator/docs/`). La configurazione giusta
   resta `main` + `/docs`.

## Come aggiornare i dati

Tre modi, combinabili. Ogni push su `main` in `data/**` avvia `on-data`, che ricalcola tutto.

1. **Caricare un nuovo Excel**: su github.com → cartella `data/raw/` → *Add file → Upload files* →
   file chiamato esattamente **`Tippspiel Essen.xlsx`** (sostituisce quello vecchio; tenerne uno solo)
   → *Commit changes*.
   - L'ingest parte solo se l'hash del file è cambiato (`data/state.json`); per forzarlo:
     *Actions → on-data → Run workflow → force_ingest*.
   - Fogli `2024`, `2025`, `2026`, … e blocchi giocatore (4 colonne) vengono riconosciuti da soli;
     un nuovo anno o un nuovo giocatore non richiede modifiche al codice.
   - **L'Excel vince dove ha contenuto**; le righe inserite dal sito (o a mano) per date che nell'Excel
     sono vuote/future vengono mantenute. Una riga "pending" (vuota) dell'Excel non cancella un menù
     inserito dal sito.
2. **Modificare i CSV su github.com**: aprire `data/menus.csv` o `data/tips.csv` → icona matita →
   modificare → *Commit changes*. Basta toccare le colonne "grezze": `date`, `vorspeise`, `hauptspeise`,
   `beilage` (e `status` per i menù, `player` per i tips). Le colonne derivate (`*_norm`, `points`,
   `year`, `weekday`, e `status` se vuoto) vengono rigenerate dalla pipeline. Nota: se poi carichi un
   Excel che ha contenuto per la stessa data, vince l'Excel.
   - `status`: `served` (servito), `free` (nessun pasto, es. ferie/festivo), `unknown` (`Bo`/`NV`/`-`),
     `pending` (non ancora noto). Più opzioni in una cella: `Pommes / Kartoffelsalat`.
3. **Sito → scheda "Eingabe"**: inserire il menù del giorno e/o la propria giocata dal telefono. Il sito
   fa un commit su `data/menus.csv` / `data/tips.csv` tramite l'API di GitHub con un token personale;
   il push avvia `on-data` e dopo ~2 minuti il sito mostra i dati aggiornati.
   - **Tipps der Mitspieler / Giocate dei colleghi** (stessa scheda, sotto "Mein Tipp"): per un giorno,
     una riga per ogni altro giocatore (V / H / B + punti facoltativi) e **un solo salvataggio = un
     commit** per tutti; la classifica si aggiorna senza aspettare l'Excel.
     - "V / H / B" incollato nel primo campo (es. dalla chat, anche con "Nome:" davanti) viene diviso
       nei tre campi; anteprima dei punti (≈) calcolata dal menù di quel giorno.
     - Campo **Punkte** vuoto = punti calcolati dalla pipeline; un numero (0–3, passi di 0,5) finisce in
       `points_sheet` e vale come punteggio ufficiale, come quello dell'Excel. Se si cambia il tipp di
       una riga già salvata, i suoi vecchi punti ufficiali vengono tolti (tornano se si rimette il tipp).
     - Solo punti senza piatti = riga "punti senza tipp": conta in classifica, non nelle statistiche.
     - Regola 6: le giocate degli altri si possono salvare solo per giorni passati o per oggi dopo le
       12:00; righe vuote o invariate non vengono scritte (niente commit se non cambia nulla).
   - Ogni inserimento compare subito sul sito come «in elaborazione» e sparisce quando i dati ricalcolati
     lo contengono (di solito 2–5 minuti). Se dopo **15 minuti** non è ancora nei dati, il sito lo dice
     (avviso giallo) e offre **Ricalcola ora** (riavvia `on-data`; serve il token con *Actions: Read and
     write*) e il link a GitHub Actions (*on-data → Run workflow*).
     - Un giocatore nuovo si inserisce una volta con "Mein Tipp" (campo *Spieler*); da lì compare tra i
       colleghi. Il prossimo Excel caricato sovrascrive queste righe dove ha contenuto (vince l'Excel).

### Token personale (fine-grained PAT) per la scheda "Eingabe"

1. github.com → foto profilo → *Settings → Developer settings → Personal access tokens →
   Fine-grained tokens → Generate new token*.
2. Nome a piacere, **scadenza** (es. 90 giorni o 1 anno).
3. *Repository access → Only select repositories →* solo questo repository.
4. *Permissions → Repository permissions → Contents: Read and write* (nient'altro è necessario;
   opzionale *Actions: Read-only* perché il sito possa linkare l'esecuzione partita, oppure *Actions:
   Read and write* perché il pulsante **Ricalcola ora** possa riavviare `on-data` dal sito).
5. *Generate token*, copiarlo e incollarlo nel sito: *Einstellungen → GitHub-Token*.

Il token resta **solo nel localStorage di quel browser/telefono** e viene inviato solo a
`api.github.com`; non finisce mai nel repository. Per revocarlo: sul sito *Einstellungen → Löschen*
e su github.com *Settings → Developer settings → Personal access tokens → Fine-grained tokens →*
token → *Delete* (subito invalido ovunque). Su dispositivi altrui cancellarlo dopo l'uso.

## Come leggere il consiglio del giorno (scheda "Tipp", prima "Heute")

- **Il tipp grande** in alto: V / H / B consigliati, con pulsante *Tipp kopieren* (testo
  `V / H / B` pronto da incollare nella chat).
- **Probabilità** (*Wahrsch.*) per piatto: stima del modello che quel piatto venga servito.
- **Punti attesi (EV)**: `EV = 1·P(V) + 0,5·P(H) + 0,5·P(B) + 1·P(tutti e tre)`
  (il bonus del menù completo vale 3 − 2 = 1 punto in più). `P(tutti e tre)` ≈
  `P(V) · P(H) · P(B | H)`: il contorno dipende molto dal piatto principale
  (es. Champignonschnitzel → Reis).
- **Badge regola 4**: le alternative (top per categoria) mostrano se un piatto è *gesperrt*
  (già giocato 2 volte questa settimana o giocato il giorno lavorativo adiacente) e perché.
- **Fisch / Fastenzeit**: fuori dalla Quaresima tutti i piatti di pesce (tranne Scombri) sono raggruppati
  in "Fisch" (regola 9.6); in Quaresima (Mercoledì delle Ceneri → Pasqua) serve il nome esatto e il
  consiglio usa il nome esatto. La card del pesce compare solo in Quaresima o quando la probabilità di
  pesce è almeno del 5 %.
- **Wochenplan vs. gierig**: il consiglio principale viene dal *pianificatore settimanale*, che
  distribuisce i "jolly" della regola 4 sui giorni rimanenti della settimana (a volte conviene tenere un
  piatto per un giorno migliore). *Gierig* (greedy) è la migliore combinazione valida solo per oggi; la
  sua card compare solo quando è diversa dal consiglio.
- **Avvisi**: menù mancanti di giorni di gioco passati (anche quelli chiusi dopo l'ultimo calcolo), consiglio
  di un giorno già passato, inserimenti non ancora elaborati. L'età dei dati da sola non è un problema: di
  notte non cambia niente e il cron di GitHub parte comunque con ore di ritardo.
- **Countdown fino alle 12:00** (ora di Roma).
- **Fine stagione e pausa invernale**: dopo l'ultimo giorno di gioco il sito mostra *stagione finita* con la
  data prevista della nuova stagione; dal 1° gennaio il tipp per il primo giorno della nuova stagione con
  l'avviso *pausa invernale* (vedi [Pausa invernale e stagione 2027](#pausa-invernale-e-stagione-2027)).
- **Tipp di oggi / Tipp di domani** (switch in alto): fino alle **17:00** si vede
  il tipp di oggi – anche dopo la chiusura delle 12:00 e dopo l'inserimento del menù – con la card
  **Risultato di oggi** (menù contro il mio tipp, ✓/✗ e punti) e, se il mio tipp non è ancora registrato,
  il pulsante per inserirlo già precompilato. Dalle 17:00 si vede il tipp del prossimo giorno di gioco
  (venerdì → lunedì). Lo switch manuale vale per la giornata; torna automatico a mezzanotte o dopo 30
  minuti con la pagina in background. Prima delle 12:00 il tipp di domani è **provvisorio** (menù di oggi
  stimato, mio tipp di oggi = il consigliato) e viene ricalcolato appena si inserisce il menù di oggi.
  Nel weekend o in un giorno libero c'è solo il tipp del prossimo giorno di gioco. Il secondo tipp sta in
  `docs/data/today_alt.json` (`engine/site.py::alt_tip`, mai con i tipp degli altri): prima delle 12:00 il
  tipp provvisorio del prossimo giorno, dopo il tipp di oggi così come il sito l'ha mostrato.
- La scheda **Woche** mostra la settimana: menù noti, mie giocate, previsioni per i giorni ancora
  aperti e quante volte posso ancora giocare ogni piatto.

## Regole implementate e scelte di interpretazione

| Regola | Implementazione |
|---|---|
| R2 – pranzi aziendali esclusi | giorni `Frei` = `status: free`, non sono giorni di gioco (né per i punti né per la regola 4) |
| R3 – giocate entro le 12:00 | countdown sul sito; dopo le 12:00 il motore calcola il prossimo giorno lavorativo, il sito mostra il tipp di oggi fino alle 17:00 (switch *Tipp di oggi / Tipp di domani*) |
| R4 – stesso piatto max 2× per settimana lavorativa, mai giorni consecutivi | `engine/rules.py::R4`, per categoria, sulle **mie** giocate; consiglio e pianificatore sono sempre conformi |
| R5 – un solo piatto per categoria | il consiglio contiene esattamente un piatto per V, H, B |
| R6 – niente sbirciare / copiare | le giocate degli altri **non** vengono mai usate dal modello (nemmeno come feature; quelle dei giorni precedenti non aiuterebbero comunque, vedi [Esperimenti scartati](#esperimenti-scartati)); quelle degli altri per date future, e per oggi prima delle 12:00, non vengono pubblicate in `docs/data/tips.json` (dopo la chiusura sì: nessuno può più giocare); dal sito si possono inserire solo dopo la chiusura del giorno |
| R9.1–9.3 – punteggio | V = 1, H = 0,5, B = 0,5, menù completo = 3 (`rules.score_tip`, identico all'Excel) |
| R9.5 – seconde opzioni | **conta qualsiasi opzione annunciata** (così è tenuto l'Excel, es. righe `Pommes / Kartoffelsalat`); configurabile con `scoring.alt_options_count` |
| R9.6 – "Fisch" | fuori Quaresima "Fisch" vale per ogni piatto di pesce tranne Scombri; in Quaresima nome esatto |
| R9.8 – solo piatti finiti | componenti come `(und Blaukraut)` vengono tolti (`strip_patterns` in `aliases.json`) |
| R10 – fine stagione | ultimo giorno lavorativo dell'anno, al più tardi il 23.12 (`season_end_mmdd`) |
| Inizio stagione, pausa invernale, festivi | la stagione inizia il primo lunedì dall'8 gennaio (`season_start_mmdd`: 13.01.2025, 12.01.2026, 11.01.2027); prima di allora, i festivi (`public_holidays_free`) e le pause in `breaks` sono liberi **se in `menus.csv` non c'è una riga** (una riga vince sempre): niente tipp, niente «menù mancante» – vedi [Pausa invernale e stagione 2027](#pausa-invernale-e-stagione-2027) |
| Ponti (azienda chiusa, mensa aperta) | `config.json → bridge_days`: niente gioco, ma per il modello è un giorno di cucina e i piatti molto probabili contano come serviti – vedi [Ponti](#ponti-azienda-chiusa-mensa-aperta) |
| R16 – Lachsforelle = Forelle | alias in `aliases.json` |

Numerazione del *Regelwerk* dall'Excel di novembre 2026 (la vecchia regola 10 vuota è sparita: fine
stagione era R11, Lachsforelle R17; il contenuto non è cambiato).

Scelte di interpretazione:

- **"Consecutivi"** = giorni *lavorativi* adiacenti **nella stessa settimana** (`r4.consecutive_mode =
  "workday_adjacent_same_week"`): lun→mar vietato; ven→lun della settimana dopo permesso; se martedì è
  libero, lun e mer contano come consecutivi. Alternative: `"workday_adjacent_any"` (anche ven→lun),
  `"calendar_adjacent"` (solo date a un giorno di distanza).
- **Settimana** = settimana ISO (lun–ven).
- Confronto dei nomi **senza distinzione tra maiuscole/minuscole** (come l'Excel); le varianti di
  scrittura vengono unite solo tramite `aliases.json`.
- Verifica: ricalcolando tutte le ~1500 giocate storiche il motore dà gli stessi punti dell'Excel,
  tranne 3 righe corrette a mano nel foglio (2025-10-09 Andreas e Johannes, 2025-12-19 Johannes) e
  2026-10-14 Andreas (`Schweinsschopfbraten` contro il menù `Schweinsschopf`: per l'alias è lo stesso
  piatto, l'Excel dà 0). **La classifica (scheda Rangliste, `leaderboard.json`) usa i punti ufficiali
  dell'Excel** dove ci sono, il ricalcolo solo per le righe inserite dal sito; backtest e confronto
  modello/giocatori usano il ricalcolo (stesse regole per tutti).
- **Punti senza tipp** (blocco giocatore con punti ma V/H/B vuoti) = punti di partenza o correzione:
  es. Lorenz, entrato il 02.11.2026 con **48 punti di partenza** (scritti il 30.10). Contano nella
  classifica e nella simulazione, non come giorno giocato (né nei punti/giorno né nelle statistiche).
  Lo stesso vale per una riga dei colleghi salvata dal sito con i soli punti.
- **Nome del giocatore cambiato nell'Excel**: da novembre 2026 la colonna "Johannes Paul III" si chiama
  "Giovanni". `config.json → player_aliases` (`"Giovanni": "Johannes Paul III"`) li unisce; l'ingest
  confronta i nomi dopo l'alias, quindi le righe nuove sostituiscono quelle vecchie invece di duplicarle.

## Risultati del backtest

Walk-forward onesto: per ogni giorno il modello usa solo i menù **precedenti**, rispetta la regola 4 sui
**propri** tipp simulati della settimana e viene valutato con le stesse regole di punteggio dell'Excel.
Iperparametri, modello e strategia sono stati scelti solo su 2025 (tuning gen–ago, validazione set–dic);
il **2026 non è mai stato usato per nessuna scelta** → è un vero test fuori campione.

| Chi | 2025 (in parte nel campione) | 2026 (test, fuori campione, 215 giorni fino al 01.12) |
|---|---|---|
| **Modello ensemble** (quello usato) | **65,5** | **75,0** |
| Modello euristico | 64,5 | 76,0 |
| Modello ML (regressione logistica) | 55,5 | 77,0 |
| Baseline frequenze | 36,0 | 42,0 |
| Andreas | 47,5 | 59,5 (59 ufficiali) |
| Johannes | 39,0 | 57,0 |
| Noah | 51,5 | 52,5 |
| Johannes Paul III / Giovanni (io) | – | 56,5 |
| Lorenz (dal 02.11) | – | 7,0 (+ 48 di partenza) |

**Verdetto onesto:** nel 2026 il modello avrebbe fatto **+15,5 punti** rispetto al migliore (Andreas) e
**+18,5** rispetto a me, ma con ~200 giorni e punti giornalieri molto variabili l'intervallo bootstrap al
95 % contro Andreas è **[−2; +33,5]**: il vantaggio è probabile (≈ 96 %) ma **non statisticamente
garantito**. Nel 2026 il modello è ben calibrato (75,7 punti attesi, 75 reali). Il pianificatore
settimanale vale poco più della scelta giorno per giorno (+2 punti nel 2026). Nessun modello può essere
"perfetto": il primo più probabile secondo il modello è quello giusto solo in circa 1 giorno su 9.
Dettagli, calibrazione e intervalli: [`reports/backtest.md`](reports/backtest.md) e la scheda **Backtest** del sito.

### Quanto è sicuro il vantaggio per il 2027? (analisi dic. 2026)

Simulazione Monte Carlo di stagioni intere (~220 giorni di gioco): ogni giorno simulato è un giorno *vero*
(o una settimana vera) con i punti del modello e di tutti i colleghi nello stesso giorno, così resta la
correlazione. Scenario: gioco **ogni giorno** il tipp del modello e il menù viene inserito ogni giorno.

| Base della simulazione | Modello primo da solo a fine stagione |
|---|---|
| giorni del 2026 | 94 % |
| settimane intere del 2026 | 97 % |
| settimane del 2025 + 2026 | 94 % |
| settimane del 2025 (l'anno più difficile) | 89 % |

Vantaggio medio sul miglior collega ≈ **+12 punti**, nel 90 % delle stagioni tra −0,5 e +25.
Prove di stress (base 2026): miglior collega +5 punti a stagione → 88 %, +10 → 65 %; modello −10 % di
punti → 82 %, −20 % → 32 %, **−30 % → 0,3 %**. Un calo del 30 % è esattamente quello che è successo dal
10.10 al 16.11.2026, quando i menù non venivano inseriti (8,5 punti invece di 12,5).

Verdetto: il +16 del 2026 è un vantaggio vero (fuori campione), ma **non è una certezza**: circa 9 stagioni
su 10. Quasi tutto il rischio dipende da noi: **inserire il menù ogni giorno** e **giocare il tipp ogni
giorno**. Un inizio difficile è normale: nel 2025 il modello è stato dietro fino a −1,5 (sempre davanti
dal 17.02), nel 2026 fino a −2 (22.01; sempre davanti dal 19.03). Non è un motivo per abbandonarlo a
gennaio.

## Stato al 01.12.2026

- **Excel al 01.12** (`data/raw/`): classifica ufficiale Andreas 59, Johannes 57, **Johannes Paul III 56,5
  (−2,5)**, Lorenz 55, Noah 52,5; il ricalcolo del motore dà gli stessi totali. Unica correzione rispetto
  ai dati del sito: il 03.07 il mio terzo «Reis» della settimana (regola 4) non vale più (0,5 → 0).
  Il 07–08.12 e il 21–23.12 sono liberi → restano 11 giorni di gioco, l'ultimo il 18.12 (superato: dal
  14.12 si lavora fino al 23.12 compreso, vedi sotto).
- **Consigli pubblicati**: dal 17.11 (menù inseriti ogni giorno) sono identici al ricalcolo con i dati
  completi e hanno fatto 8 punti in 11 giorni. Dal 10.10 al 16.11, senza i menù nel repository, gli
  stessi consigli avevano fatto 8,5 punti in 26 giorni contro i 12,5 del backtest: **inserire il menù
  ogni giorno resta la cosa più utile** (il sito avvisa quando ne manca uno).

## Pausa invernale e stagione 2027

L'ultimo giorno di gioco del 2026 è mercoledì 23.12 (si lavora fino al 23 compreso: nell'Excel del 14.12
i 21–23.12 non sono più `Frei`); la mensa riapre lunedì 11.01.2027
(primo lunedì dall'8 gennaio, `season_start_mmdd`). I giorni senza pranzo non sono giorni di gioco:
nessun tipp, nessun avviso di menù mancante, nessun errore per «troppi dati mancanti».

| Quando | Cosa mostra il sito |
|---|---|
| 23.12 dalle 12:00 – 31.12 | *stagione finita* + data prevista della prossima stagione |
| 01.01 – 10.01 | tipp per lunedì 11.01 con l'avviso *pausa invernale*; la scheda Woche mostra la settimana dell'11.01 |
| dall'11.01 | tutto normale |

- Sono liberi, **solo se in `menus.csv` non c'è una riga**: i giorni fuori stagione, i festivi
  (`public_holidays_free`: 1.1, 6.1, lunedì di Pasqua, 25.4, 1.5, lunedì di Pentecoste, 2.6, 15.8, 1.11,
  8.12, 25–26.12) e le pause di `config.json → breaks`. Se la mensa apre prima o lavora in un festivo,
  basta inserire il menù: la riga vince sempre.
- Tra i menù mancanti ora ci sono anche i giorni di gioco **senza riga** (es. Excel del nuovo anno non
  ancora caricato), non solo le righe `pending`.
- **Da fare a gennaio 2027:** caricare l'Excel 2027 **con tutte le date dell'anno** (come quello del
  2026, dove i giorni futuri sono righe ancora vuote) entro metà febbraio: la simulazione della corsa al
  titolo (`engine/race.py`, scheda Rangliste, compare dopo 20 giorni di gioco) conta come giorni rimasti
  solo le righe ancora aperte. Le chiusure aziendali già note (es. ferie estive) vanno nel foglio come
  `Frei` o in `config.json → breaks`.
- Il modello **non** va ritarato: i parametri scelti sul 2025 hanno funzionato fuori campione nel 2026 e
  la ritaratura con il 2026 era peggiore (vedi [Esperimenti scartati](#esperimenti-scartati)). La
  statistica dei piatti *nuovi / spariti* usa sempre l'anno in corso; la lista dei piatti spariti compare
  solo dopo 40 giorni giocati nell'anno.
- Se nell'Excel si **toglie** un `Frei` (come per i 21–23.12), la riga vuota riapre il giorno. Un `Frei` o
  un menù inseriti dal sito restano invece anche se l'Excel ha ancora la riga vuota.

## Ponti: azienda chiusa, mensa aperta

Lunedì 07.12.2026 (ponte prima del festivo dell'8) l'azienda era chiusa, la mensa no. Nel foglio c'era
`Frei`, quindi per il modello quel giorno non esisteva: il Reis, servito il 62 % dei lunedì 2026, sembrava
«in ritardo» e il sito ha consigliato Nudel mit Käsesoße / Chilli con carne / Reis mercoledì 09 e venerdì 11
(p del Reis 0,25 e 0,33; giovedì il Reis era escluso dalla regola 4). Da mercoledì a venerdì il Reis non è
uscito (Kartoffelsalat, Püree, Pommes): probabilmente era già uscito lunedì.

Ora i ponti si dichiarano in `data/config.json`:

```json
"bridge_days": ["2026-12-07"],
"bridge_min_p": 0.5
```

(anche intervalli `{"from": "…", "to": "…"}`). Valgono solo per giorni con riga `Frei` o senza riga
(una riga con menù, o ancora aperta, vince). Per il **gioco** il ponte resta un giorno libero: niente
tipp, niente menù mancante, libero per la regola 4. Per il **modello** è un giorno di cucina: la rotazione
va avanti di un giorno e ogni piatto con probabilità ≥ `bridge_min_p` per quel giorno conta come servito
(07.12: Beilage Reis, p 0,54; Vorspeise e Hauptspeise restano ignote, p 0,24 e 0,20). Le probabilità
vengono dalla parte euristica del modello (stessi parametri, veloce), solo con i menù precedenti al ponte.
Il sito lo dice nella scheda Tipp (nei 7 giorni dopo il ponte) e nella Datenbank (chip *Brückentag*).
Punti, classifica, giorni valutati dal backtest e simulazione contano solo i giorni veri; i piatti assunti
entrano nella storia del modello (consiglio e backtest) e, come un menù in più, nelle statistiche dei
piatti (1 Reis su ~480 menù). Il CSV non cambia.

Con il ponte il Reis scende a p 0,07 / 0,09 / 0,13 per mer–ven (prima 0,25 / 0,28 / 0,33). Quella
settimana non avrebbe dato punti comunque (menù poco prevedibili). Prova sui dati veri: ogni lunedì e
venerdì servito del 2025–2026 trattato come un finto ponte (menù nascosto), misurando i 3 giorni seguenti
(punti del piatto più probabile per categoria, senza bonus né regola 4; euristica):

| Il finto ponte è… | punti/giorno 2026 (249) | 2025 (258) | 2025–2026 (507) | log-loss Beilage |
|---|---|---|---|---|
| `Frei` (prima) | 0,299 | 0,324 | 0,312 | 2,433 |
| giorno di cucina | 0,323 | 0,304 | 0,314 | 2,418 |
| + piatti con p ≥ 0,5 assunti | 0,325 | 0,304 | 0,315 | 2,411 |

In punti l'effetto è nel rumore (aiuta nel 2026, non nel 2025); migliora invece la stima delle
probabilità del contorno (log-loss più bassa) e sparisce il caso di dicembre, cioè un piatto che sembra
«in ritardo» mentre quasi certamente è già uscito. Soglie più basse cambiano poco (0,35–0,45: ±0,003 punti
al giorno; con 0,3 si assumono anche Vorspeise sbagliate): resta 0,5, cioè «più probabile che no».

Da fare per un nuovo ponte: segnare il giorno `Frei` (Excel o sito) **e** aggiungerlo a `bridge_days`. Se
la mensa era chiusa anche lei (es. ferie), basta `Frei`. Il ponte del 01.06.2026 non è dichiarato: non
sappiamo se la mensa fosse aperta.

## Rimonta

`engine/race.py` (scheda Rangliste, `leaderboard.json → race`, `reports/backtest.md`): Monte Carlo sui
giorni di gioco rimasti fino al 23.12. Ogni giorno simulato è un giorno *vero* della stagione estratto a
caso, con i punti di tutti i giocatori e del modello nello stesso giorno: così resta la correlazione
(spesso tutti indovinano la stessa cosa e il distacco non cambia). Due scenari per me: "seguo il modello"
(punti del backtest) e "gioco come finora". I giocatori con meno di 30 giorni (Lorenz) sono simulati
come un giocatore medio. Solo punti, mai i piatti giocati dagli altri. Al 01.12 (11 giorni, −2,5 da
Andreas): **seguendo il modello ≈ 15 % di finire primo da solo (≈ 22 % primo o a pari merito)**;
servirebbero ≈ 0,56 punti/giorno, il modello ne fa 0,35 nel backtest. `python -m engine.race` stampa la
simulazione aggiornata.

## Esperimenti scartati

Idee verificate con lo stesso backtest walk-forward e non adottate perché non migliorano i punti:

- **Giocate dei colleghi dei giorni precedenti** (dic. 2026). Idea: se tutti i colleghi giocano un piatto
  che non arriva (es. Cordon Bleu il 26.11 e l'01.12), arriva il giorno dopo? Test 2025–2026 con le
  giocate dei 4 colleghi (o di tutti e 5) come correzione delle probabilità del modello
  (`p · exp(β · segnale)`, β stimato solo sui giorni precedenti), 10 varianti (mancati di ieri, mancati e
  giocate degli ultimi 5 giorni): **tutte fanno meno punti** del modello da solo (2026: 71–73,5 invece di
  75; 2025: 62,5–65 invece di 65,5) e la log-loss non migliora nel 2026. Un secondo giocato da tutti i
  colleghi e non servito è arrivato il giorno dopo 3 volte su 29. Perfino la maggioranza dei colleghi
  *dello stesso giorno* (solo come confronto: vietata dalla regola 6) indovina meno del piatto più
  probabile del modello (primo 10,6 % contro 11,3 %, secondo 8,5 % contro 11,5 %, contorno 26,2 % contro
  33,3 %): i colleghi guardano la stessa storia dei menù, senza informazioni in più.
- **Ciclo fisso dei menù / menù esatto** (dic. 2026). Non c'è una rotazione fissa: menù interi e coppie
  primo + secondo si ripetono solo per caso; dopo un piatto c'è una pausa di ~6 giorni lavorativi (il
  modello la usa già: pericolo di ripetizione relativo all'intervallo tipico di ogni piatto). Il picco a
  4 settimane dei secondi (20 giorni lavorativi) c'era nel 2025 (10,9 % contro 4,6 % atteso) ma quasi
  non nel 2026 (5,7 % contro 3,8 %). Un pericolo per intervallo assoluto (`hazard_mode: "abs"`, vede il
  picco) è peggiore sulla validazione 2025 (log-loss secondi 3,224 contro 3,139) e appena migliore sul
  2026 (3,227 contro 3,238): sceglierlo vorrebbe dire usare l'anno di test → non adottato. Il menù
  completo esatto è riuscito 3 volte su ~220 giorni sia nel 2025 sia nel 2026: i punti si fanno con il
  primo (1 punto), non con il bonus.
- **Parametri ritarati con i dati 2026** (nov. 2026): peggiori sul periodo 01.09–16.11, mai visto in
  tuning/validazione (ensemble: log-loss pesata 2,946 contro 2,926; 21 contro 24,5 punti) → restano
  quelli del 2025.
- **Più peso ai giorni recenti nel modello ML** (half-life 60/120/250/500 giorni serviti): nessun guadagno
  né sulla validazione 2025 né sul 2026.
- **Strategia "anti-leader"**: il modello sceglie già la stessa Vorspeise di Andreas solo nel 18 % dei
  giorni (Johannes/Noah 15 %); non porterebbe quasi niente.

## Privacy e limiti di GitHub Free

- **GitHub Pages con un account Free funziona solo con repository pubblici.** Un repository privato con
  Pages richiede GitHub Pro/Team/Enterprise, e anche in quel caso il *sito* resta pubblico su internet
  (solo GitHub Enterprise Cloud offre Pages private con controllo d'accesso). Quindi: **i dati nel
  repository (Excel, CSV con i nomi dei giocatori e le giocate, report) sono pubblici.**
- Mitigazioni presenti:
  - `noindex, nofollow` nelle pagine + `docs/robots.txt` (i motori di ricerca seri non indicizzano);
  - secret opzionale `SITE_PASSPHRASE`: i `docs/data/*.json` vengono cifrati con AES-256-GCM
    (chiave PBKDF2-SHA256) e il browser chiede la frase. **Attenzione:** cifra solo i dati del sito;
    `data/*.csv`, l'Excel e `reports/*.md` restano leggibili nel repository pubblico;
  - non condividere l'URL; usare nomi/abbreviazioni se serve più riservatezza.
- **Minuti di Actions**: illimitati per repository pubblici; 2.000 min/mese per repository privati
  (account Free). Un run completo dura ~1–2 minuti.
- **Workflow pianificati**: nei repository pubblici GitHub li **disattiva dopo 60 giorni senza attività**
  nel repository (i commit giornalieri del bot di solito bastano; se il sito smette di aggiornarsi:
  *Actions → daily → Enable workflow*). Il cron può partire con ritardo (anche decine di minuti) o
  saltare del tutto nei momenti di carico (soprattutto allo scoccare dell'ora): per questo gira alle
  05:17 UTC, molto prima delle 12:00, con un run di riserva alle 07:47 UTC. Se serve subito:
  *Actions → daily → Run workflow*.
- Limiti di Pages (soft): sito ≤ 1 GB, 100 GB/mese di traffico, ~10 build/ora – ampiamente sufficienti.

## Uso in locale

```bash
python -m pip install -r requirements.txt       # Python ≥ 3.11
python -m engine.pipeline                        # tutto: ingest → analisi → backtest → consiglio → JSON
python -m engine.pipeline --today 2026-10-09     # simula un altro giorno
python -m engine.pipeline --daily                # veloce: salta il backtest se backtest.json esiste
python -m engine.pipeline --tune                 # ri-ottimizza i parametri del modello (lento)
python -m engine.pipeline --force-ingest         # rilegge l'Excel anche se non è cambiato
python -m engine.backtest [--tune]               # solo backtest walk-forward (report in reports/backtest.md)
python -m engine.analyze                         # solo statistiche (reports/analysis.md)
python -m engine.race                            # simulazione della corsa al titolo (fine stagione)
python -m engine.ingest --xlsx percorso.xlsx     # solo import Excel → CSV
python -m pytest -q                              # test (nessuna rete, non modificano data/)
node --test "tests/js/*.test.js"                 # test JS del sito (Node >= 22, nessuna dipendenza)
python -m http.server -d docs 8000               # anteprima del sito su http://localhost:8000
```

`SITE_PASSPHRASE=… python -m engine.pipeline` produce i JSON cifrati come in GitHub Actions.

## Configurazione

### `data/config.json`

| Chiave | Significato |
|---|---|
| `me` | giocatore per cui si calcola il consiglio e la regola 4 (`"Johannes Paul III"`) |
| `player_aliases` | nomi alternativi dei giocatori (es. `"Hannes": "Johannes"`, `"Giovanni": "Johannes Paul III"`); valgono anche nell'ingest |
| `timezone`, `deadline` | `Europe/Rome`, `12:00` |
| `season_start_mmdd` | inizio stagione = primo lunedì da questa data (`01-08` → 11.01.2027, 10.01.2028) |
| `season_end_mmdd` | fine stagione (`12-23`) |
| `public_holidays_free` | `true` = i festivi senza riga in `menus.csv` sono liberi |
| `breaks` | altre pause senza pranzo non ancora nel foglio, es. `[{"from": "2027-08-09", "to": "2027-08-20"}]` (estremi inclusi) |
| `bridge_days`, `bridge_min_p` | ponti: azienda chiusa (niente gioco) ma mensa aperta, es. `["2026-12-07"]`; il modello conta il giorno e assume come serviti i piatti con p ≥ `bridge_min_p` (0,5) – vedi [Ponti](#ponti-azienda-chiusa-mensa-aperta) |
| `scoring` | punti per categoria, `full_menu_total`, `alt_options_count` (true = conta ogni opzione annunciata) |
| `r4.max_per_week`, `r4.consecutive_mode` | regola 4 (vedi sopra) |

Modello e parametri stanno in `data/model_params.json` (scritto da `--tune`, scelto sul periodo di
validazione). Le chiavi `_…_doc` sono solo commenti.

### `data/aliases.json`

Normalizzazione dei nomi dei piatti, per categoria: chiave = scrittura come nell'Excel (maiuscole
indifferenti), valore = nome canonico (o lista = più opzioni). Inoltre: `missing_tokens` (`-`, `Bo`,
`NV`…), `free_tokens` (`Frei`), separatori delle opzioni (`" / "`, `" oder "`, `" + "`…),
`strip_patterns` (regola 9.8), `fish` (piatti/parole chiave di pesce, `Scombri` sempre esatto),
`keep_separate` (coppie da **non** unire, es. `Kartoffelstampf` ≠ `Püree`, decisione di Johannes Paul III).
Nuovi candidati alias vengono solo *proposti* in `reports/alias_candidates.md`, mai uniti in automatico.
Dopo una modifica basta il commit: `on-data` ricalcola tutto.

**Decisione aperta – Champignonschnitzel**: oggi `Truthahnschnitzel mit Champignonsauce`,
`Schnitzel mit Champignonsauce` e `Schweinsschnitzel mit Champignonsauce` (scritture 2024/inizio 2025)
sono unite in `Champignonschnitzel`. Per separarle: in `data/aliases.json`, sezione `"hauptspeise"`,
cancellare quelle tre righe (e aggiornare la voce corrispondente in `"review"`), poi commit.

## Struttura del repository

```
.github/workflows/   daily.yml, on-data.yml, tests.yml
data/
  raw/Tippspiel Essen.xlsx   Excel originale (sorgente principale)
  menus.csv, tips.csv        dati normalizzati (colonne grezze + derivate)
  config.json, aliases.json  configurazione e normalizzazione (da modificare a mano)
  model_params.json          parametri del modello (da --tune)
  state.json                 hash dell'ultimo Excel importato
docs/                        sito GitHub Pages (index.html, app.js, i18n.js, style.css, …)
  data/*.json                generati dalla pipeline: meta, menus, tips, dishes, today, today_alt,
                             week, stats, leaderboard, backtest
engine/                      motore Python: ingest, normalize, rules, dates, data, analyze,
                             model, backtest, race, recommend, site, output, pipeline
reports/                     report Markdown generati (ingest, analisi, alias, backtest)
tests/                       pytest; tests/js/ = test node (tipp del giorno, scheda Eingabe, testi)
CLAUDE.md                    note per Claude Code (architettura, comandi, regole)
requirements.txt, pytest.ini
index.html                   solo rimando a docs/ (se Pages pubblica dalla radice)
```
