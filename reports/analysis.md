# Analyse Tippspiel Essen Wies

_Automatisch erzeugt von `engine/analyze.py` am 2026-12-21 10:26 UTC (Stichtag 2026-12-21). Datenstand: 482 servierte Menüs (2024: 34, 2025: 221, 2026: 227), letztes Menü 2026-12-18._

## Riassunto (IT)

- **Dati**: 482 menù serviti (2024: 34, 2025: 221, 2026: 227); piatti distinti: primo 62, secondo 50, contorno 20.
- **Primo più frequenti**: Arrabbiata (33), Hirten (31), Nudel mit Käsesoße (31); i primi 5 coprono 32 % dei giorni.
- **Secondo più frequenti**: Hühnerbrust (34), Champignonschnitzel (31), Truthahngeschnetzeltes (30); i primi 5 coprono 31 % dei giorni.
- **Contorno più frequenti**: Reis (107), Pommes (63), Spatzlen (50); i primi 5 coprono 64 % dei giorni.
- **Ripetizioni**: la cucina evita le ripetizioni. Primo e secondo: mai due volte nella stessa settimana (0 e 0 coppie contro 41 e 41 attese per caso, p < 0,001); quasi nessuna ripetizione entro 5 (primo) / 5 (secondo) giorni lavorativi; intervallo mediano 17 / 19 giorni lavorativi. Il contorno si ripete molto di più (18 coppie nella stessa settimana, 107 attese per caso). → Non tippare primo/secondo serviti negli ultimi giorni o già serviti questa settimana.
- **Giorno della settimana**: Reis (contorno) il lunedì 48/107 (atteso 19 %, p < 0,001); Schweinskotelett (secondo) il mercoledì 13/17 (atteso 21 %, p < 0,001); Champignonschnitzel (secondo) il lunedì 18/31 (atteso 19 %, p < 0,001); Arrabbiata (primo) il lunedì 18/33 (atteso 19 %, p < 0,001). 4 effetti restano significativi anche con correzione di Bonferroni: il giorno della settimana conta.
- **Ipotesi confermate**: pesce (tutti) il venerdì 12/14; pesce fuori Quaresima il venerdì 4/4; Plent (polenta) il venerdì 10/22. Non confermate: Scombri, Leberkas.
- **Contorno ↔ secondo**: conoscendo il secondo, il contorno più tipico è giusto nel 51 % dei casi (leave-one-out) contro 22 % tippando sempre Reis (es. Champignonschnitzel → Reis 77 %, Wienerschnitzel → Kartoffelsalat 84 %, Hühnerhaxlen → Pommes 68 %, Chilli con carne → Reis 100 %). Primo e secondo invece sono quasi indipendenti (MI 1,64 bit vs 1,60 per caso, p = 0,136).
- **Quaresima / pesce**: pesce in Quaresima nel 16 % dei giorni contro 1 % fuori (10 vs 4 giorni). Nessuna differenza significativa estate/inverno.
- **Trend 2026**: nuovi primi 12, nuovi secondi 15; spariti primi 24, secondi 7 (quasi tutti piatti rari, ≤ 3 volte). Pesatura per recenza (emivita migliore in giorni, log-loss): primo 365, secondo 180, contorno 180.
- **Giocatori 2026**: miglior media Andreas con 0,28 punti/giorno. Tipp (tutti i giocatori e anni) su piatti serviti negli ultimi 5 giorni lavorativi: primo centrato nel 2,8 % (n=72) contro 8,9 % per gli altri tipp; il momento migliore per tippare un primo è 11–20 giorni lavorativi dopo l'ultima volta (11,6 %).

## Kernaussagen

- **Keine Wiederholung in derselben Woche**: Vorspeise nie zweimal in derselben Kalenderwoche (0 Paare, Zufall 41,2, p < 0,001), Hauptspeise nie zweimal in derselben Kalenderwoche (0 Paare, Zufall 40,8, p < 0,001). Beilage dagegen 18 Paare (Zufall 107,4), v. a. Reis.
- **Mindestabstand**: Vorspeise frühestens wieder nach 3 Arbeitstagen, Hauptspeise nach 2; innerhalb von 5 bzw. 5 AT praktisch nie (< 25 % der Zufallsrate). Median-Abstand 17,0 (V), 19,0 (H), 8,0 (B) Arbeitstage.
- **Wochenrhythmus**: Bei Abständen von 10, 15, … 30 AT (gleicher Wochentag) ist dieselbe Speise häufiger als bei anderen Abständen – V 5,0 % vs 4,1 % (p = 0,034), H 5,5 % vs 3,9 % (p < 0,001). Spitze Vorspeise L=30: 6,5 % vs 4,4 % (p = 0,039). Spitze Hauptspeise L=20: 8,6 % vs 4,3 % (p < 0,001).
- **Wochentag**: Reis (Beilage) am Montag 48/107 (45 %, erwartet 19 %, Lift 2,3, p < 0,001, Bonferroni-signifikant).
- **Wochentag**: Schweinskotelett (Hauptspeise) am Mittwoch 13/17 (76 %, erwartet 21 %, Lift 3,7, p < 0,001, Bonferroni-signifikant).
- **Wochentag**: Champignonschnitzel (Hauptspeise) am Montag 18/31 (58 %, erwartet 19 %, Lift 3,0, p < 0,001, Bonferroni-signifikant).
- **Wochentag**: Arrabbiata (Vorspeise) am Montag 18/33 (55 %, erwartet 19 %, Lift 2,8, p < 0,001, Bonferroni-signifikant).
- **Hypothese Fisch (alle Fischgerichte)**: häufigster Tag Freitag 12/14 (Mo–Fr: 0/0/2/0/12, p < 0,001) → bestätigt.
- **Hypothese Fisch außerhalb Fastenzeit**: häufigster Tag Freitag 4/4 (Mo–Fr: 0/0/0/0/4, p = 0,001) → bestätigt.
- **Hypothese Scombri**: häufigster Tag Freitag 2/3 (Mo–Fr: 0/0/1/0/2, p = 0,098) → nicht bestätigt.
- **Hypothese Plent**: häufigster Tag Freitag 10/22 (Mo–Fr: 0/0/5/7/10, p = 0,005) → bestätigt.
- **Hypothese Leberkas**: häufigster Tag Mittwoch 6/21 (Mo–Fr: 3/3/6/5/4, p = 0,254) → nicht bestätigt.
- **Hypothese Hauswurst**: häufigster Tag Freitag 7/16 (Mo–Fr: 0/0/4/5/7, p = 0,023) → Tendenz.
- **Beilage hängt an der Hauptspeise**: mit bekannter Hauptspeise trifft die typische Beilage in 51 % der Fälle (Leave-one-out), ohne nur 22 % (Reis); Entropie 3,54 → 1,45 bit. Feste Paare: Champignonschnitzel → Reis 77 % (24), Wienerschnitzel → Kartoffelsalat 84 % (21), Hühnerhaxlen → Pommes 68 % (13), Chilli con carne → Reis 100 % (18), Hauswurst → Plent 100 % (15), Cordon Bleu → Kartoffelsalat 100 % (13), Currywurst → Pommes 100 % (9), Sparerips → Pommes 67 % (6), Gekochtes Rindfleisch → Salzkartoffeln 100 % (6), Pizzaiolaschnitzel → Ofenkartoffeln 60 % (3).
- **Vorspeise ↔ Hauptspeise**: kaum Zusammenhang (MI 1,641 vs Zufall 1,604 bit, p = 0,136); einzelne Paare mit hohem Lift entstehen v. a. über den gemeinsamen Wochentag.
- **Fisch & Fastenzeit**: Fisch an 16 % der Fastentage (10) vs 1 % sonst (4; p < 0,001). Sommer/Winter: keine signifikanten Unterschiede.
- Aktualitätsgewichtung: beste Halbwertszeit (Log-Loss, Tage) – Vorspeise 365, Hauptspeise 180, Beilage 180.
- **Tipp-Timing (alle Spieler)**: Tipps auf Gerichte, die vor 1–5 AT serviert wurden, treffen bei V nur 2,8 % (sonst 8,9 %), bei H 3,8 % (sonst 9,8 %). Beste Abstandsklasse: Vorspeise 11–20 AT (11,6 %, n=613), Hauptspeise 11–20 AT (11,8 %, n=629), Beilage 3–5 AT (28,7 %, n=513).
- **Spieler 2026**: beste Quote Andreas mit 0,282 Punkten/Tag; alle Spieler liegen eng beieinander: Andreas 0,282 (216 T.), Johannes Paul III 0,282 (209 T.), Johannes 0,278 (209 T.), Lorenz 0,276 (29 T.), Noah 0,251 (219 T.).

## 1. Häufigkeiten

Gezählt wird die erste angesagte Option (bei „A / B“ zählt A). „zuletzt“ berücksichtigt alle Optionen.

| Kategorie | verschiedene Gerichte | 2024 | 2025 | 2026 | Top-5-Anteil | Entropie (bit) |
|---|---|---|---|---|---|---|
| Vorspeise | 62 | 24 | 44 | 41 | 32 % | 4,97 |
| Hauptspeise | 50 | 20 | 35 | 43 | 31 % | 4,92 |
| Beilage | 20 | 13 | 14 | 18 | 64 % | 3,53 |

### Vorspeise – Top 20

| # | Gericht | gesamt | Anteil | 2024 | 2025 | 2026 | zuletzt |
|---|---|---|---|---|---|---|---|
| 1 | Arrabbiata | 33 | 6,9 % | 2 | 16 | 15 | 2026-12-10 |
| 2 | Hirten | 31 | 6,5 % | 2 | 13 | 16 | 2026-12-17 |
| 3 | Nudel mit Käsesoße | 31 | 6,5 % | 1 | 15 | 15 | 2026-11-11 |
| 4 | Aglio olio | 29 | 6,0 % | 1 | 15 | 13 | 2026-11-16 |
| 5 | Nudel mit Ragu | 29 | 6,0 % | 3 | 14 | 12 | 2026-12-09 |
| 6 | Nudel mit Thunfischsoße | 27 | 5,6 % | 2 | 14 | 11 | 2026-12-01 |
| 7 | Nudel Mammarosa | 26 | 5,4 % | 2 | 11 | 13 | 2026-12-14 |
| 8 | Lasagne | 24 | 5,0 % | 2 | 9 | 13 | 2026-12-16 |
| 9 | Schlutzer | 24 | 5,0 % | 1 | 12 | 11 | 2026-10-20 |
| 10 | Tortellini mit Schinken-Rahm | 21 | 4,4 % | 0 | 8 | 13 | 2026-12-15 |
| 11 | Amatriciana | 20 | 4,2 % | 1 | 10 | 9 | 2026-12-18 |
| 12 | Nudel mit Pesto | 17 | 3,5 % | 1 | 7 | 9 | 2026-11-04 |
| 13 | Gnocchi mit Tomatensoße | 16 | 3,3 % | 0 | 6 | 10 | 2026-11-30 |
| 14 | Spinatspatzlen | 16 | 3,3 % | 1 | 10 | 5 | 2026-09-29 |
| 15 | Pizzastrudel | 12 | 2,5 % | 1 | 5 | 6 | 2026-12-02 |
| 16 | Käseknödel | 11 | 2,3 % | 2 | 4 | 5 | 2026-09-24 |
| 17 | Spinatcannelloni | 11 | 2,3 % | 1 | 4 | 6 | 2026-10-29 |
| 18 | Carbonara | 10 | 2,1 % | 1 | 4 | 5 | 2026-09-18 |
| 19 | Nudel mit Lachs | 10 | 2,1 % | 0 | 5 | 5 | 2026-11-27 |
| 20 | Nudel mit Salsiccia-Ragu | 5 | 1,0 % | 0 | 2 | 3 | 2026-09-03 |

**Selten (n ≤ 2, 32 Gerichte):** Gerstsuppe, Gnocchi mit Gorgonzolasoße, Omelett mit Schinken und Käse, Plentauflauf, Ravioli, Spinatknödel mit Käsesoße, Spinatravioli, Gemüselasagne, Gnocchi, Gnocchi mit Kräutersauce, Gnocchi mit Lachs, Gnocchi mit Ragu, Gulaschsuppe, Käse-Sofficini mit Tomantensoße, Kürbisrisotto, Nudel mit Lachs und Tomantensoße, Nudel mit Schinken-Rahm, Nudel mit Tomatensoße, Nudel mit Tomatensoße und Schinken, Pilzrisotto, Putanesca, Ravioli mit Käsesoße, Ravioli mit Tomantensoße, Schlutzer Schinken-Rahm, Schupfnudel mit Lachs, Schüttelbrot-Risotto mit Speckstreifen, Spargelrisotto, Speck-Zwiebel-Kuchen, Spinatknödel mit Gorgonzolasoße, Spinatravioli mit Schinken-Rahm, Tomatenrisotto, Truthahn-Gemüse-Risotto

**Nur als Alternative angesagt:** Fleischsuppe, Nudelsalat, Reissalat

### Hauptspeise – Top 20

| # | Gericht | gesamt | Anteil | 2024 | 2025 | 2026 | zuletzt |
|---|---|---|---|---|---|---|---|
| 1 | Hühnerbrust | 34 | 7,1 % | 2 | 16 | 16 | 2026-12-04 |
| 2 | Champignonschnitzel | 31 | 6,5 % | 2 | 16 | 13 | 2026-12-14 |
| 3 | Truthahngeschnetzeltes | 30 | 6,2 % | 2 | 13 | 15 | 2026-12-15 |
| 4 | Truthahnbraten | 27 | 5,6 % | 4 | 11 | 12 | 2026-12-10 |
| 5 | Truthahnschnitzel | 26 | 5,4 % | 2 | 16 | 8 | 2026-09-14 |
| 6 | Schweinsschopf | 25 | 5,2 % | 3 | 11 | 11 | 2026-11-18 |
| 7 | Wienerschnitzel | 25 | 5,2 % | 1 | 12 | 12 | 2026-12-09 |
| 8 | Schweinsfilet | 24 | 5,0 % | 2 | 12 | 10 | 2026-12-16 |
| 9 | Schweinsschnitzel | 23 | 4,8 % | 1 | 13 | 9 | 2026-12-02 |
| 10 | Leberkas | 21 | 4,4 % | 2 | 10 | 9 | 2026-11-24 |
| 11 | Hühnerhaxlen | 19 | 4,0 % | 2 | 7 | 10 | 2026-12-11 |
| 12 | Chilli con carne | 18 | 3,8 % | 0 | 10 | 8 | 2026-11-02 |
| 13 | Schweinskotelett | 17 | 3,5 % | 2 | 12 | 3 | 2026-06-10 |
| 14 | Hauswurst | 15 | 3,1 % | 1 | 7 | 7 | 2026-12-03 |
| 15 | Cordon Bleu | 13 | 2,7 % | 0 | 5 | 8 | 2026-11-05 |
| 16 | Zwiebelrostbraten | 13 | 2,7 % | 1 | 5 | 7 | 2026-11-13 |
| 17 | Schweinsgulasch | 11 | 2,3 % | 0 | 5 | 6 | 2026-10-09 |
| 18 | Zigeunerschnitzel | 11 | 2,3 % | 0 | 5 | 6 | 2026-11-03 |
| 19 | Currywurst | 9 | 1,9 % | 0 | 3 | 6 | 2026-11-10 |
| 20 | Sparerips | 9 | 1,9 % | 1 | 1 | 7 | 2026-12-17 |

**Selten (n ≤ 2, 18 Gerichte):** Forelle, Frittiertes Pangasiusfilet, Hamburger, Kalbsgulasch, Rotbarschfilet, Schweinsfilet mit Pfeffersoße, 1/2 Brathuhn, Frittiertes Schollenfilet, Hirschgulasch, Lachsfilet, Lammbraten, Pangasiusfilet, Pangasiusfilet mit Kräuterrahmsoße, Panierter Pangasius, Paprika-Schweinegulasch, Saures Rindfleisch, Spiegelei, Surfleisch

**Nur als Alternative angesagt:** Fleischkrapfln

### Beilage – Top 20

| # | Gericht | gesamt | Anteil | 2024 | 2025 | 2026 | zuletzt |
|---|---|---|---|---|---|---|---|
| 1 | Reis | 107 | 22,2 % | 7 | 54 | 46 | 2026-12-14 |
| 2 | Pommes | 63 | 13,1 % | 3 | 28 | 32 | 2026-12-17 |
| 3 | Spatzlen | 50 | 10,4 % | 6 | 18 | 26 | 2026-12-15 |
| 4 | Püree | 48 | 10,0 % | 2 | 22 | 24 | 2026-12-10 |
| 5 | Ofenkartoffeln | 39 | 8,1 % | 4 | 23 | 12 | 2026-11-26 |
| 6 | Kartoffelsalat | 38 | 7,9 % | 1 | 15 | 22 | 2026-12-09 |
| 7 | Kroketten | 29 | 6,0 % | 2 | 14 | 13 | 2026-12-16 |
| 8 | Kartoffelgratin | 25 | 5,2 % | 1 | 16 | 8 | 2026-12-02 |
| 9 | Plent | 22 | 4,6 % | 1 | 12 | 9 | 2026-12-03 |
| 10 | Röstkartoffeln | 14 | 2,9 % | 2 | 7 | 5 | 2026-06-25 |
| 11 | Salzkartoffeln | 12 | 2,5 % | 1 | 5 | 6 | 2026-12-18 |
| 12 | Kartoffelstampf | 9 | 1,9 % | 2 | 3 | 4 | 2026-09-30 |
| 13 | Wedges | 8 | 1,7 % | 0 | 0 | 8 | 2026-11-18 |
| 14 | Bratkartoffeln | 6 | 1,2 % | 0 | 1 | 5 | 2026-08-06 |
| 15 | Röstinchen | 4 | 0,8 % | 0 | 0 | 4 | 2026-11-20 |
| 16 | Gulasch | 3 | 0,6 % | 0 | 3 | 0 | 2025-12-16 |
| 17 | Kartoffel-Käse-Kroketten | 1 | 0,2 % | 0 | 0 | 1 | 2026-02-11 |
| 18 | Knödel | 1 | 0,2 % | 0 | 0 | 1 | 2026-10-22 |
| 19 | Kraut | 1 | 0,2 % | 0 | 0 | 1 | 2026-11-06 |
| 20 | Safranreis | 1 | 0,2 % | 1 | 0 | 0 | 2024-11-22 |

**Selten (n ≤ 2, 4 Gerichte):** Kartoffel-Käse-Kroketten, Knödel, Kraut, Safranreis

**Nur als Alternative angesagt:** Peperonata, Zucchini

## 2. Wiederholungen und Refraktärzeit

Abstände in **Arbeitstagen** (Position im Spielkalender; freie Tage und Saisonpausen zählen nicht). Abstände über eine Saisongrenze hinweg werden ignoriert. „Zufall“ = Erwartung, wenn die Küche jeden Tag unabhängig nach den Jahreshäufigkeiten wählen würde.

| Kategorie | kleinster Abstand | Median | ≤ 2 AT | ≤ 5 AT | ≤ 10 AT | ≤ 20 AT | gleiche Woche (Paare) | Zufall | p (weniger als Zufall) | keine Wdh. innerhalb |
|---|---|---|---|---|---|---|---|---|---|---|
| Vorspeise | 3 | 17,0 | 0 % | 2 % | 17 % | 61 % | 0 | 41,2 | < 0,001 | 5 AT |
| Hauptspeise | 2 | 19,0 | 1 % | 4 % | 19 % | 58 % | 0 | 40,8 | < 0,001 | 5 AT |
| Beilage | 1 | 8,0 | 6 % | 31 % | 63 % | 87 % | 18 | 107,4 | < 0,001 | 1 AT |

- **Vorspeise**: Die Küche **vermeidet** Wiederholungen innerhalb von 5 Arbeitstagen (7 gleiche Paare, Zufall 103,3); innerhalb von 10 Arbeitstagen 63 vs 203,4. Erste Wiederholung frühestens nach 3 AT.
- **Hauptspeise**: Die Küche **vermeidet** Wiederholungen innerhalb von 5 Arbeitstagen (15 gleiche Paare, Zufall 102,2); innerhalb von 10 Arbeitstagen 75 vs 200,9. Erste Wiederholung frühestens nach 2 AT.
- **Beilage**: Die Küche wiederholt **seltener** als Zufall innerhalb von 5 Arbeitstagen (145 gleiche Paare, Zufall 269,2); innerhalb von 10 Arbeitstagen 395 vs 529,7. Erste Wiederholung frühestens nach 1 AT.

### Refraktärkurve P(gleiches Gericht im Abstand L)

Basis = Σ p² (globale Anteile, wie in `stats.json`); Saison-Basis = Erwartung für zwei Tage derselben Saison.

| L (AT) | Vorspeise | Hauptspeise | Beilage |
|---|---|---|---|
| 1 | 0,0 % (0/470) | 0,0 % (0/473) | 1,9 % (9/475) |
| 2 | 0,0 % (0/467) | 0,4 % (2/470) | 3,4 % (16/472) |
| 3 | 0,4 % (2/464) | 0,6 % (3/467) | 6,6 % (31/469) |
| 4 | 0,4 % (2/461) | 1,1 % (5/464) | 8,8 % (41/466) |
| 5 | 0,7 % (3/459) | 1,1 % (5/461) | 10,4 % (48/463) |
| 6 | 1,3 % (6/456) | 1,7 % (8/458) | 8,7 % (40/460) |
| 7 | 3,1 % (14/453) | 1,1 % (5/455) | 11,8 % (54/457) |
| 8 | 2,2 % (10/450) | 2,2 % (10/452) | 10,4 % (47/454) |
| 9 | 3,1 % (14/448) | 2,7 % (12/450) | 11,1 % (50/451) |
| 10 | 2,7 % (12/445) | 5,6 % (25/447) | 13,2 % (59/448) |
| 11 | 2,9 % (13/443) | 3,1 % (14/445) | 10,8 % (48/446) |
| 12 | 5,9 % (26/439) | 4,1 % (18/441) | 9,7 % (43/442) |
| 13 | 5,7 % (25/436) | 3,4 % (15/438) | 8,0 % (35/439) |
| 14 | 5,1 % (22/433) | 4,4 % (19/435) | 11,9 % (52/436) |
| 15 | 4,7 % (20/430) | 5,6 % (24/432) | 13,4 % (58/433) |
| 16 | 3,7 % (16/427) | 2,3 % (10/429) | 11,4 % (49/430) |
| 17 | 3,8 % (16/424) | 3,3 % (14/426) | 13,3 % (57/427) |
| 18 | 5,0 % (21/421) | 4,7 % (20/423) | 8,3 % (35/424) |
| 19 | 2,6 % (11/418) | 4,3 % (18/420) | 10,5 % (44/421) |
| 20 | 5,8 % (24/415) | 8,6 % (36/417) | 13,4 % (56/418) |
| 21 | 2,7 % (11/412) | 3,1 % (13/414) | 13,0 % (54/415) |
| 22 | 3,9 % (16/409) | 5,4 % (22/411) | 12,1 % (50/412) |
| 23 | 3,2 % (13/406) | 3,2 % (13/408) | 11,5 % (47/409) |
| 24 | 2,7 % (11/403) | 4,7 % (19/405) | 11,8 % (48/406) |
| 25 | 5,5 % (22/400) | 4,0 % (16/402) | 13,4 % (54/403) |
| 26 | 4,3 % (17/397) | 3,0 % (12/399) | 10,0 % (40/400) |
| 27 | 3,3 % (13/394) | 2,8 % (11/396) | 10,8 % (43/397) |
| 28 | 6,1 % (24/391) | 5,1 % (20/393) | 10,7 % (42/394) |
| 29 | 4,9 % (19/388) | 5,4 % (21/390) | 12,5 % (49/391) |
| 30 | 6,5 % (25/386) | 3,6 % (14/387) | 14,4 % (56/388) |
| Basis Σp² | 4,2 % | 4,1 % | 11,1 % |
| Saison-Basis | 4,4 % | 4,3 % | 11,5 % |

**Auffällige Spitzen (Rate > 1,3 × Saison-Basis, p < 0,05; L=5 ≈ 1 Woche, L=20 ≈ 4 Wochen):**

- Vorspeise: L=30 → 6,5 % vs 4,4 % (25/386, p = 0,039)
- Hauptspeise: L=20 → 8,6 % vs 4,3 % (36/417, p < 0,001)

**Wochenrhythmus** – gleiche Speise bei Abständen L = 10, 15, 20, 25, 30 AT (meist gleicher Wochentag) vs. allen anderen Abständen 10–30 AT:

| Kategorie | L = 5·k | andere L | p |
|---|---|---|---|
| Vorspeise | 5,0 % (103/2076) | 4,1 % (274/6641) | 0,034 |
| Hauptspeise | 5,5 % (115/2085) | 3,9 % (259/6673) | < 0,001 |
| Beilage | 13,5 % (283/2090) | 11,0 % (736/6689) | < 0,001 |

→ Der Wochentag-Effekt (Abschnitt 3) erzeugt einen schwachen Wochenrhythmus; die Refraktärzeit dominiert aber die ersten 1–2 Wochen.

### Abstände je Gericht – Vorspeise (n ≥ 8)

| Gericht | n | Mittel | Median | min | max | Wdh. gleiche Woche |
|---|---|---|---|---|---|---|
| Arrabbiata | 33 | 14,7 | 13,0 | 7 | 25 | 0 |
| Hirten | 31 | 15,0 | 13,0 | 4 | 45 | 0 |
| Nudel mit Käsesoße | 31 | 14,3 | 14,0 | 5 | 30 | 0 |
| Aglio olio | 29 | 16,0 | 14,0 | 6 | 41 | 0 |
| Nudel mit Ragu | 29 | 16,9 | 18,0 | 3 | 48 | 0 |
| Nudel mit Thunfischsoße | 27 | 17,1 | 14,0 | 6 | 41 | 0 |
| Nudel Mammarosa | 26 | 18,4 | 17,0 | 4 | 45 | 0 |
| Lasagne | 24 | 19,1 | 17,0 | 8 | 48 | 0 |
| Schlutzer | 24 | 17,8 | 14,0 | 3 | 41 | 0 |
| Tortellini mit Schinken-Rahm | 21 | 18,7 | 16,0 | 7 | 30 | 0 |
| Amatriciana | 20 | 23,2 | 20,0 | 12 | 71 | 0 |
| Nudel mit Pesto | 17 | 23,9 | 21,5 | 6 | 49 | 0 |
| Gnocchi mit Tomatensoße | 16 | 25,4 | 21,5 | 7 | 78 | 0 |
| Spinatspatzlen | 16 | 27,7 | 25,0 | 8 | 71 | 0 |
| Pizzastrudel | 12 | 41,0 | 40,0 | 30 | 61 | 0 |
| Käseknödel | 11 | 44,8 | 22,0 | 11 | 146 | 0 |
| Spinatcannelloni | 11 | 42,6 | 39,5 | 23 | 67 | 0 |
| Carbonara | 10 | 33,9 | 33,0 | 18 | 63 | 0 |
| Nudel mit Lachs | 10 | 40,8 | 44,0 | 9 | 63 | 0 |

### Abstände je Gericht – Hauptspeise (n ≥ 8)

| Gericht | n | Mittel | Median | min | max | Wdh. gleiche Woche |
|---|---|---|---|---|---|---|
| Hühnerbrust | 34 | 13,8 | 12,0 | 4 | 31 | 0 |
| Champignonschnitzel | 31 | 14,9 | 14,5 | 3 | 34 | 0 |
| Truthahngeschnetzeltes | 30 | 16,3 | 15,0 | 8 | 34 | 0 |
| Truthahnbraten | 27 | 16,5 | 11,0 | 4 | 66 | 0 |
| Truthahnschnitzel | 26 | 17,0 | 13,0 | 2 | 85 | 0 |
| Schweinsschopf | 25 | 19,3 | 16,0 | 4 | 73 | 0 |
| Wienerschnitzel | 25 | 18,1 | 16,0 | 7 | 41 | 0 |
| Schweinsfilet | 24 | 18,2 | 15,0 | 4 | 44 | 0 |
| Schweinsschnitzel | 23 | 19,8 | 15,5 | 2 | 59 | 0 |
| Leberkas | 21 | 23,8 | 21,0 | 13 | 61 | 0 |
| Hühnerhaxlen | 19 | 27,6 | 24,5 | 7 | 76 | 0 |
| Chilli con carne | 18 | 24,0 | 21,5 | 12 | 44 | 0 |
| Schweinskotelett | 17 | 18,7 | 17,5 | 9 | 60 | 0 |
| Hauswurst | 15 | 34,6 | 28,0 | 17 | 87 | 0 |
| Cordon Bleu | 13 | 29,6 | 23,0 | 15 | 62 | 0 |
| Zwiebelrostbraten | 13 | 35,1 | 36,0 | 6 | 61 | 0 |
| Schweinsgulasch | 11 | 40,1 | 31,0 | 17 | 78 | 0 |
| Zigeunerschnitzel | 11 | 42,7 | 35,0 | 14 | 92 | 0 |
| Currywurst | 9 | 43,4 | 39,0 | 20 | 77 | 0 |
| Sparerips | 9 | 25,2 | 21,5 | 16 | 45 | 0 |

### Abstände je Gericht – Beilage

| Gericht | n | Mittel | Median | min | max | Wdh. gleiche Woche |
|---|---|---|---|---|---|---|
| Reis | 107 | 4,5 | 4,0 | 1 | 11 | 14 |
| Pommes | 63 | 7,6 | 6,0 | 1 | 25 | 3 |
| Spatzlen | 50 | 9,7 | 8,0 | 3 | 26 | 0 |
| Püree | 48 | 9,6 | 9,0 | 3 | 20 | 0 |
| Ofenkartoffeln | 39 | 11,6 | 9,0 | 2 | 45 | 1 |
| Kartoffelsalat | 38 | 11,8 | 10,0 | 4 | 32 | 0 |
| Kroketten | 29 | 15,8 | 12,0 | 5 | 31 | 0 |
| Kartoffelgratin | 25 | 17,2 | 12,0 | 3 | 95 | 0 |
| Plent | 22 | 21,8 | 20,0 | 4 | 60 | 0 |
| Röstkartoffeln | 14 | 25,3 | 23,0 | 2 | 47 | 0 |
| Salzkartoffeln | 12 | 46,1 | 24,0 | 5 | 151 | 0 |
| Kartoffelstampf | 9 | 61,5 | 47,0 | 10 | 134 | 0 |
| Wedges | 8 | 28,0 | 25,0 | 7 | 65 | 0 |
| Bratkartoffeln | 6 | 27,0 | 21,5 | 5 | 60 | 0 |

## 3. Wochentage

Servierte Tage je Wochentag (Hauptspeise): Mo 92, Di 97, Mi 99, Do 99, Fr 93. Getestet wurden 310 Kombinationen (Gericht mit n ≥ 5 × Wochentag) mit einem einseitigen Binomialtest; bei so vielen Tests sind einzelne p < 0,05 auch zufällig zu erwarten (Bonferroni-Schwelle ≈ 0,0002).

### Gezielte Hypothesen

| Merkmal | n Tage | Mo | Di | Mi | Do | Fr | häufigster Tag | Anteil (erwartet) | p |
|---|---|---|---|---|---|---|---|---|---|
| Fisch (alle Fischgerichte) | 14 | 0 | 0 | 2 | 0 | 12 | Fr | 86 % (19 %) | < 0,001 |
| Fisch außerhalb Fastenzeit | 4 | 0 | 0 | 0 | 0 | 4 | Fr | 100 % (19 %) | 0,001 |
| Scombri | 3 | 0 | 0 | 1 | 0 | 2 | Fr | 67 % (19 %) | 0,098 |
| Plent | 22 | 0 | 0 | 5 | 7 | 10 | Fr | 45 % (19 %) | 0,005 |
| Leberkas | 21 | 3 | 3 | 6 | 5 | 4 | Mi | 29 % (21 %) | 0,254 |
| Hauswurst | 16 | 0 | 0 | 4 | 5 | 7 | Fr | 44 % (19 %) | 0,023 |

### Auffällige Wochentag-Vorlieben (Lift ≥ 1,5, mind. 3×, p < 0,05)

| Kategorie | Gericht | Tag | an diesem Tag | Anteil | erwartet | Lift | p | Bonferroni |
|---|---|---|---|---|---|---|---|---|
| Beilage | Reis | Mo | 48/107 | 45 % | 19 % | 2,32 | < 0,001 | ✔ |
| Hauptspeise | Schweinskotelett | Mi | 13/17 | 76 % | 21 % | 3,71 | < 0,001 | ✔ |
| Hauptspeise | Champignonschnitzel | Mo | 18/31 | 58 % | 19 % | 3,03 | < 0,001 | ✔ |
| Vorspeise | Arrabbiata | Mo | 18/33 | 55 % | 19 % | 2,84 | < 0,001 | ✔ |
| Vorspeise | Spinatspatzlen | Di | 10/16 | 62 % | 20 % | 3,09 | < 0,001 |  |
| Vorspeise | Amatriciana | Mo | 11/20 | 55 % | 19 % | 2,86 | < 0,001 |  |
| Hauptspeise | Schweinsschnitzel | Mo | 12/23 | 52 % | 19 % | 2,72 | < 0,001 |  |
| Beilage | Salzkartoffeln | Fr | 8/12 | 67 % | 19 % | 3,45 | < 0,001 |  |
| Vorspeise | Nudel mit Lachs | Fr | 7/10 | 70 % | 20 % | 3,57 | < 0,001 |  |
| Vorspeise | Tortellini mit Schinken-Rahm | Di | 11/21 | 52 % | 20 % | 2,59 | 0,001 |  |
| Beilage | Wedges | Mi | 6/8 | 75 % | 21 % | 3,64 | 0,001 |  |
| Hauptspeise | Truthahngeschnetzeltes | Di | 13/30 | 43 % | 20 % | 2,14 | 0,003 |  |
| Hauptspeise | Truthahnbraten | Di | 12/27 | 44 % | 20 % | 2,20 | 0,004 |  |
| Beilage | Plent | Fr | 10/22 | 45 % | 19 % | 2,35 | 0,005 |  |
| Hauptspeise | Ossobuchi | Do | 5/7 | 71 % | 21 % | 3,46 | 0,005 |  |
| Hauptspeise | Schweinsschnitzel mit Kräuterrahmsoße | Mo | 4/5 | 80 % | 19 % | 4,17 | 0,006 |  |
| Vorspeise | Nudel Mammarosa | Mo | 11/26 | 42 % | 19 % | 2,20 | 0,006 |  |
| Vorspeise | Nudel mit Ragu | Do | 12/29 | 41 % | 20 % | 2,04 | 0,008 |  |
| Beilage | Spatzlen | Do | 18/50 | 36 % | 21 % | 1,75 | 0,009 |  |
| Hauptspeise | Hühnerbrust | Di | 13/34 | 38 % | 20 % | 1,89 | 0,012 |  |
| Vorspeise | Lasagne | Di | 10/24 | 42 % | 20 % | 2,06 | 0,014 |  |
| Beilage | Kroketten | Fr | 11/29 | 38 % | 19 % | 1,96 | 0,015 |  |
| Hauptspeise | Sparerips | Fr | 5/9 | 56 % | 19 % | 2,87 | 0,017 |  |
| Hauptspeise | Currywurst | Di | 5/9 | 56 % | 20 % | 2,75 | 0,020 |  |
| Hauptspeise | Schweinsschopf | Mi | 10/25 | 40 % | 21 % | 1,94 | 0,021 |  |

### Gerichte, die an einem Wochentag (fast) nie kommen (n ≥ 10, p < 0,05)

| Kategorie | Gericht | Tag | an diesem Tag | erwartet | p |
|---|---|---|---|---|---|
| Hauptspeise | Champignonschnitzel | Mi | 1/31 | 6,4 | 0,007 |
| Beilage | Plent | Di | 0/22 | 4,4 | 0,007 |
| Beilage | Plent | Mo | 0/22 | 4,3 | 0,009 |
| Vorspeise | Amatriciana | Mi | 0/20 | 4,1 | 0,010 |
| Hauptspeise | Champignonschnitzel | Fr | 1/31 | 6,0 | 0,011 |
| Vorspeise | Tortellini mit Schinken-Rahm | Mo | 0/21 | 4,0 | 0,011 |
| Beilage | Kroketten | Mo | 1/29 | 5,6 | 0,016 |
| Hauptspeise | Schweinskotelett | Di | 0/17 | 3,4 | 0,022 |
| Vorspeise | Arrabbiata | Mi | 2/33 | 6,8 | 0,022 |
| Hauptspeise | Truthahnbraten | Fr | 1/27 | 5,2 | 0,022 |
| Vorspeise | Nudel Mammarosa | Fr | 1/26 | 5,1 | 0,025 |
| Hauptspeise | Schweinskotelett | Fr | 0/17 | 3,3 | 0,026 |
| Vorspeise | Nudel mit Pesto | Mo | 0/17 | 3,3 | 0,027 |
| Hauptspeise | Schweinskotelett | Mo | 0/17 | 3,3 | 0,027 |
| Vorspeise | Spinatspatzlen | Mo | 0/16 | 3,1 | 0,033 |

### Vorspeise: Anzahl je Wochentag (Top 12)

| Gericht | Mo | Di | Mi | Do | Fr | max. Lift |
|---|---|---|---|---|---|---|
| Arrabbiata | 18 | 4 | 2 | 6 | 3 | 2,84 |
| Hirten | 6 | 7 | 10 | 6 | 2 | 1,56 |
| Nudel mit Käsesoße | 8 | 4 | 9 | 2 | 8 | 1,41 |
| Aglio olio | 8 | 3 | 5 | 7 | 6 | 1,44 |
| Nudel mit Ragu | 5 | 4 | 5 | 12 | 3 | 2,04 |
| Nudel mit Thunfischsoße | 7 | 4 | 5 | 4 | 7 | 1,35 |
| Nudel Mammarosa | 11 | 3 | 2 | 9 | 1 | 2,20 |
| Lasagne | 2 | 10 | 4 | 7 | 1 | 2,06 |
| Schlutzer | 3 | 7 | 6 | 5 | 3 | 1,44 |
| Tortellini mit Schinken-Rahm | 0 | 11 | 1 | 3 | 6 | 2,59 |
| Amatriciana | 11 | 1 | 0 | 6 | 2 | 2,86 |
| Nudel mit Pesto | 0 | 3 | 7 | 3 | 4 | 1,99 |

### Hauptspeise: Anzahl je Wochentag (Top 12)

| Gericht | Mo | Di | Mi | Do | Fr | max. Lift |
|---|---|---|---|---|---|---|
| Hühnerbrust | 3 | 13 | 4 | 10 | 4 | 1,89 |
| Champignonschnitzel | 18 | 8 | 1 | 3 | 1 | 3,03 |
| Truthahngeschnetzeltes | 5 | 13 | 4 | 5 | 3 | 2,14 |
| Truthahnbraten | 5 | 12 | 5 | 4 | 1 | 2,20 |
| Truthahnschnitzel | 8 | 3 | 2 | 6 | 7 | 1,60 |
| Schweinsschopf | 4 | 5 | 10 | 3 | 3 | 1,94 |
| Wienerschnitzel | 5 | 3 | 8 | 7 | 2 | 1,55 |
| Schweinsfilet | 5 | 2 | 4 | 6 | 7 | 1,50 |
| Schweinsschnitzel | 12 | 4 | 3 | 1 | 3 | 2,72 |
| Leberkas | 3 | 3 | 6 | 5 | 4 | 1,39 |
| Hühnerhaxlen | 1 | 5 | 2 | 6 | 5 | 1,53 |
| Chilli con carne | 3 | 3 | 5 | 4 | 3 | 1,35 |

### Beilage: Anzahl je Wochentag (Top 12)

| Gericht | Mo | Di | Mi | Do | Fr | max. Lift |
|---|---|---|---|---|---|---|
| Reis | 48 | 21 | 14 | 10 | 14 | 2,32 |
| Pommes | 7 | 17 | 13 | 12 | 14 | 1,34 |
| Spatzlen | 7 | 10 | 9 | 18 | 6 | 1,75 |
| Püree | 5 | 16 | 13 | 9 | 5 | 1,65 |
| Ofenkartoffeln | 13 | 8 | 4 | 9 | 5 | 1,72 |
| Kartoffelsalat | 5 | 4 | 13 | 9 | 7 | 1,66 |
| Kroketten | 1 | 7 | 5 | 5 | 11 | 1,96 |
| Kartoffelgratin | 2 | 5 | 8 | 8 | 2 | 1,55 |
| Plent | 0 | 0 | 5 | 7 | 10 | 2,35 |
| Röstkartoffeln | 2 | 0 | 3 | 5 | 4 | 1,74 |
| Salzkartoffeln | 0 | 1 | 0 | 3 | 8 | 3,45 |
| Kartoffelstampf | 2 | 4 | 3 | 0 | 0 | 2,20 |

## 4. Kombinationen

### Beilage | Hauptspeise (Hauptspeisen mit n ≥ 3)

Wer die Hauptspeise kennt (bzw. richtig schätzt), sollte die dazu typische Beilage tippen: Treffer 51 % (Leave-one-out) statt 22 % mit der global häufigsten Beilage (Reis).

| Hauptspeise | n | Beilage 1 | Beilage 2 | Beilage 3 |
|---|---|---|---|---|
| Hühnerbrust | 34 | Kroketten 35 % (12) | Spatzlen 24 % (8) | Kartoffelgratin 12 % (4) |
| Champignonschnitzel | 31 | Reis 77 % (24) | Kartoffelgratin 16 % (5) | Püree 3 % (1) |
| Truthahngeschnetzeltes | 30 | Püree 43 % (13) | Reis 30 % (9) | Spatzlen 23 % (7) |
| Truthahnbraten | 27 | Püree 33 % (9) | Reis 19 % (5) | Spatzlen 19 % (5) |
| Truthahnschnitzel | 26 | Ofenkartoffeln 42 % (11) | Pommes 38 % (10) | Kroketten 8 % (2) |
| Schweinsschopf | 25 | Pommes 24 % (6) | Reis 16 % (4) | Wedges 16 % (4) |
| Wienerschnitzel | 25 | Kartoffelsalat 84 % (21) | Pommes 16 % (4) |  |
| Schweinsfilet | 24 | Kroketten 33 % (8) | Spatzlen 29 % (7) | Reis 21 % (5) |
| Schweinsschnitzel | 23 | Ofenkartoffeln 35 % (8) | Reis 26 % (6) | Pommes 9 % (2) |
| Leberkas | 21 | Röstkartoffeln 57 % (12) | Pommes 43 % (9) |  |
| Hühnerhaxlen | 19 | Pommes 68 % (13) | Ofenkartoffeln 26 % (5) | Wedges 5 % (1) |
| Chilli con carne | 18 | Reis 100 % (18) |  |  |
| Schweinskotelett | 17 | Kartoffelgratin 35 % (6) | Spatzlen 24 % (4) | Ofenkartoffeln 18 % (3) |
| Hauswurst | 15 | Plent 100 % (15) |  |  |
| Cordon Bleu | 13 | Kartoffelsalat 100 % (13) |  |  |
| Zwiebelrostbraten | 13 | Reis 54 % (7) | Püree 38 % (5) | Kroketten 8 % (1) |
| Schweinsgulasch | 11 | Püree 36 % (4) | Reis 36 % (4) | Spatzlen 18 % (2) |
| Zigeunerschnitzel | 11 | Reis 45 % (5) | Spatzlen 36 % (4) | Kartoffelstampf 9 % (1) |
| Currywurst | 9 | Pommes 100 % (9) |  |  |
| Sparerips | 9 | Pommes 67 % (6) | Röstinchen 22 % (2) | Wedges 11 % (1) |
| Ossobuchi | 7 | Spatzlen 57 % (4) | Reis 29 % (2) | Safranreis 14 % (1) |
| Gekochtes Rindfleisch | 6 | Salzkartoffeln 100 % (6) |  |  |
| Hackbraten | 6 | Püree 50 % (3) | Reis 33 % (2) | Kartoffelgratin 17 % (1) |
| Gulasch | 5 | Plent 40 % (2) | Reis 40 % (2) | Knödel 20 % (1) |
| Pizzaiolaschnitzel | 5 | Ofenkartoffeln 60 % (3) | Pommes 40 % (2) |  |
| Rindsschnitzel | 5 | Ofenkartoffeln 20 % (1) | Pommes 20 % (1) | Reis 20 % (1) |
| Schweinsschnitzel mit Kräuterrahmsoße | 5 | Reis 40 % (2) | Spatzlen 40 % (2) | Kroketten 20 % (1) |
| Schweinshaxe | 4 | Plent 50 % (2) | Ofenkartoffeln 25 % (1) | Reis 25 % (1) |
| Knödel | 3 | Gulasch 100 % (3) |  |  |
| Rindsbraten | 3 | Reis 67 % (2) | Püree 33 % (1) |  |
| Scombri | 3 | Plent 100 % (3) |  |  |
| Vitello tonnato | 3 | Bratkartoffeln 100 % (3) |  |  |

### Vorspeise ↔ Hauptspeise (n ≥ 3)

Mutual Information zwischen den Kategorien vs. Erwartung bei zufälliger Zuordnung (300 Permutationen):

| Paar | MI (bit) | Zufall (bit) | p |
|---|---|---|---|
| V–H | 1,641 | 1,604 | 0,136 |
| H–B | 2,090 | 0,807 | 0,003 |
| V–B | 0,909 | 0,871 | 0,100 |

| Vorspeise | Hauptspeise | zusammen | n(V) | n(H) | Lift | p |
|---|---|---|---|---|---|---|
| Gnocchi mit Tomatensoße | Zwiebelrostbraten | 3 | 16 | 13 | 6,89 | 0,009 |
| Carbonara | Schweinsfilet | 3 | 10 | 24 | 5,97 | 0,012 |
| Lasagne | Truthahngeschnetzeltes | 5 | 23 | 30 | 3,46 | 0,013 |
| Nudel mit Thunfischsoße | Sparerips | 3 | 27 | 9 | 5,90 | 0,014 |
| Nudel mit Lachs | Truthahnschnitzel | 3 | 10 | 26 | 5,52 | 0,014 |
| Nudel mit Thunfischsoße | Chilli con carne | 4 | 27 | 18 | 3,93 | 0,018 |
| Arrabbiata | Champignonschnitzel | 6 | 33 | 31 | 2,80 | 0,018 |
| Spinatspatzlen | Chilli con carne | 3 | 16 | 18 | 4,98 | 0,021 |
| Tortellini mit Schinken-Rahm | Schweinsschopf | 4 | 21 | 25 | 3,64 | 0,022 |
| Spinatspatzlen | Hühnerhaxlen | 3 | 16 | 19 | 4,72 | 0,024 |
| Nudel mit Ragu | Wienerschnitzel | 4 | 29 | 24 | 2,75 | 0,055 |
| Tortellini mit Schinken-Rahm | Hühnerbrust | 4 | 21 | 34 | 2,68 | 0,058 |
| Hirten | Hühnerbrust | 5 | 31 | 34 | 2,27 | 0,066 |
| Nudel mit Käsesoße | Wienerschnitzel | 4 | 31 | 24 | 2,57 | 0,068 |
| Amatriciana | Schweinsschnitzel | 3 | 20 | 23 | 3,12 | 0,069 |
| Nudel mit Ragu | Truthahnbraten | 4 | 29 | 27 | 2,44 | 0,078 |
| Arrabbiata | Schweinsfilet | 4 | 33 | 24 | 2,41 | 0,082 |
| Hirten | Schweinskotelett | 3 | 31 | 17 | 2,72 | 0,097 |
| Aglio olio | Champignonschnitzel | 4 | 29 | 31 | 2,13 | 0,116 |
| Lasagne | Truthahnschnitzel | 3 | 23 | 26 | 2,40 | 0,127 |
| Nudel mit Thunfischsoße | Schweinsschnitzel | 3 | 27 | 23 | 2,31 | 0,139 |
| Arrabbiata | Leberkas | 3 | 33 | 20 | 2,17 | 0,159 |
| Nudel mit Käsesoße | Schweinsschnitzel | 3 | 31 | 23 | 2,01 | 0,186 |
| Nudel Mammarosa | Champignonschnitzel | 3 | 26 | 31 | 1,78 | 0,236 |
| Hirten | Truthahnschnitzel | 3 | 31 | 26 | 1,78 | 0,237 |

## 5. Saisonalität

### Fastenzeit (Aschermittwoch – Ostersonntag)

Fastenzeiten in den Daten: 2025: 05.03.–20.04., 2026: 18.02.–05.04.. Fisch = jede Hauptspeise, die als Fisch gilt (inkl. Scombri).

**Hauptspeise** (Fastentage n=64, sonst n=416; Gerichte mit ≥ 2 Fastentagen):

| Gericht | Fastenzeit | sonst | Lift | p |
|---|---|---|---|---|
| Scombri | 4,7 % (3) | 0,0 % (0) | nur Fastenzeit | 0,002 |
| Fisch | 15,6 % (10) | 1,0 % (4) | 16,25 | < 0,001 |
| Truthahnbraten | 9,4 % (6) | 5,0 % (21) | 1,86 | 0,141 |
| Currywurst | 3,1 % (2) | 1,7 % (7) | 1,86 | 0,342 |
| Zigeunerschnitzel | 3,1 % (2) | 2,2 % (9) | 1,44 | 0,442 |
| Schweinskotelett | 4,7 % (3) | 3,4 % (14) | 1,39 | 0,400 |
| Chilli con carne | 4,7 % (3) | 3,6 % (15) | 1,30 | 0,438 |
| Schweinsfilet | 6,2 % (4) | 4,8 % (20) | 1,30 | 0,400 |
| Zwiebelrostbraten | 3,1 % (2) | 2,6 % (11) | 1,18 | 0,533 |
| Champignonschnitzel | 6,2 % (4) | 6,5 % (27) | 0,96 | 0,608 |
| Wienerschnitzel | 4,7 % (3) | 5,3 % (22) | 0,89 | 0,666 |
| Truthahnschnitzel | 4,7 % (3) | 5,5 % (23) | 0,85 | 0,693 |

**Vorspeise** (Fastentage n=64, sonst n=415; Gerichte mit ≥ 2 Fastentagen):

| Gericht | Fastenzeit | sonst | Lift | p |
|---|---|---|---|---|
| Amatriciana | 6,2 % (4) | 3,9 % (16) | 1,62 | 0,274 |
| Nudel mit Lachs | 3,1 % (2) | 1,9 % (8) | 1,62 | 0,394 |
| Spinatspatzlen | 4,7 % (3) | 3,1 % (13) | 1,50 | 0,363 |
| Spinatcannelloni | 3,1 % (2) | 2,2 % (9) | 1,44 | 0,443 |
| Nudel mit Ragu | 7,8 % (5) | 5,8 % (24) | 1,35 | 0,345 |
| Schlutzer | 6,2 % (4) | 4,8 % (20) | 1,30 | 0,402 |
| Pizzastrudel | 3,1 % (2) | 2,4 % (10) | 1,30 | 0,490 |
| Nudel mit Käsesoße | 7,8 % (5) | 6,3 % (26) | 1,25 | 0,401 |
| Aglio olio | 6,2 % (4) | 6,0 % (25) | 1,04 | 0,554 |
| Lasagne | 4,7 % (3) | 5,1 % (21) | 0,93 | 0,640 |
| Gnocchi mit Tomatensoße | 3,1 % (2) | 3,4 % (14) | 0,93 | 0,651 |
| Arrabbiata | 6,2 % (4) | 7,0 % (29) | 0,89 | 0,660 |

**Beilage** (Fastentage n=64, sonst n=417; Gerichte mit ≥ 2 Fastentagen):

| Gericht | Fastenzeit | sonst | Lift | p |
|---|---|---|---|---|
| Salzkartoffeln | 4,7 % (3) | 2,2 % (9) | 2,17 | 0,208 |
| Kartoffelgratin | 9,4 % (6) | 4,6 % (19) | 2,06 | 0,105 |
| Plent | 7,8 % (5) | 4,1 % (17) | 1,92 | 0,159 |
| Röstkartoffeln | 4,7 % (3) | 2,6 % (11) | 1,78 | 0,283 |
| Kartoffelsalat | 10,9 % (7) | 7,4 % (31) | 1,47 | 0,235 |
| Püree | 12,5 % (8) | 9,6 % (40) | 1,30 | 0,304 |
| Kroketten | 6,2 % (4) | 6,0 % (25) | 1,04 | 0,551 |
| Reis | 20,3 % (13) | 22,5 % (94) | 0,90 | 0,680 |
| Spatzlen | 9,4 % (6) | 10,6 % (44) | 0,89 | 0,669 |
| Pommes | 7,8 % (5) | 13,9 % (58) | 0,56 | 0,934 |
| Ofenkartoffeln | 3,1 % (2) | 8,9 % (37) | 0,35 | 0,973 |

### Sommer (Jun–Aug) vs Winter (Dez–Feb)

**Vorspeise** (Sommertage n=106, Wintertage n=110):

| Gericht | Sommer | Winter | p (zweiseitig) |
|---|---|---|---|
| Nudel mit Pesto | 5,7 % (6) | 1,8 % (2) | 0,265 |
| Hirten | 8,5 % (9) | 5,5 % (6) | 0,557 |
| Aglio olio | 6,6 % (7) | 4,5 % (5) | 0,725 |
| Lasagne | 4,7 % (5) | 2,7 % (3) | 0,686 |
| Tortellini mit Schinken-Rahm | 4,7 % (5) | 2,7 % (3) | 0,686 |
| Gnocchi mit Tomatensoße | 3,8 % (4) | 1,8 % (2) | 0,653 |
| Nudel mit Thunfischsoße | 5,7 % (6) | 7,3 % (8) | 0,845 |
| Spinatspatzlen | 2,8 % (3) | 4,5 % (5) | 0,767 |
| Pizzastrudel | 1,9 % (2) | 3,6 % (4) | 0,723 |
| Fleischcannelloni | 0,0 % (0) | 1,8 % (2) | 0,519 |
| Nudel mit Ragu | 4,7 % (5) | 7,3 % (8) | 0,628 |
| Käseknödel | 0,9 % (1) | 3,6 % (4) | 0,399 |

Signifikant (p < 0,05): _keine_

**Hauptspeise** (Sommertage n=106, Wintertage n=110):

| Gericht | Sommer | Winter | p (zweiseitig) |
|---|---|---|---|
| Truthahnschnitzel | 10,4 % (11) | 4,5 % (5) | 0,184 |
| Schweinsschnitzel | 8,5 % (9) | 4,5 % (5) | 0,384 |
| Rindsschnitzel | 2,8 % (3) | 0,0 % (0) | 0,236 |
| Leberkas | 4,7 % (5) | 2,7 % (3) | 0,686 |
| Cordon Bleu | 3,8 % (4) | 1,8 % (2) | 0,653 |
| Schweinsschnitzel mit Kräuterrahmsoße | 1,9 % (2) | 0,0 % (0) | 0,482 |
| Hauswurst | 2,8 % (3) | 4,5 % (5) | 0,767 |
| Schweinsfilet | 2,8 % (3) | 4,5 % (5) | 0,767 |
| Zigeunerschnitzel | 1,9 % (2) | 3,6 % (4) | 0,723 |
| Gekochtes Rindfleisch | 0,0 % (0) | 1,8 % (2) | 0,519 |
| Hackbraten | 0,0 % (0) | 1,8 % (2) | 0,519 |
| Truthahngeschnetzeltes | 4,7 % (5) | 9,1 % (10) | 0,337 |

Signifikant (p < 0,05): _keine_

**Beilage** (Sommertage n=106, Wintertage n=111):

| Gericht | Sommer | Winter | p (zweiseitig) |
|---|---|---|---|
| Ofenkartoffeln | 12,3 % (13) | 5,4 % (6) | 0,138 |
| Pommes | 17,0 % (18) | 13,5 % (15) | 0,631 |
| Kartoffelsalat | 9,4 % (10) | 7,2 % (8) | 0,739 |
| Bratkartoffeln | 2,8 % (3) | 0,9 % (1) | 0,591 |
| Röstkartoffeln | 3,8 % (4) | 2,7 % (3) | 0,950 |
| Röstinchen | 0,9 % (1) | 0,0 % (0) | 0,977 |
| Kroketten | 4,7 % (5) | 6,3 % (7) | 0,837 |
| Kartoffelgratin | 3,8 % (4) | 5,4 % (6) | 0,811 |
| Spatzlen | 8,5 % (9) | 10,8 % (12) | 0,743 |
| Plent | 2,8 % (3) | 5,4 % (6) | 0,554 |
| Kartoffelstampf | 0,9 % (1) | 3,6 % (4) | 0,404 |
| Salzkartoffeln | 0,0 % (0) | 3,6 % (4) | 0,137 |

Signifikant (p < 0,05): _keine_

### Monate (Anteil der servierten Tage, Top 10)

**Vorspeise** (Tage je Monat: Jan 30, Feb 40, Mär 42, Apr 34, Mai 39, Jun 39, Jul 45, Aug 22, Sep 43, Okt 49, Nov 56, Dez 40)

| Gericht | Jan | Feb | Mär | Apr | Mai | Jun | Jul | Aug | Sep | Okt | Nov | Dez |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Arrabbiata | 10 | 8 | 5 | 6 | 5 | 8 | 7 | 9 | 7 | 4 | 7 | 10 |
| Hirten | · | 8 | 7 | 3 | 8 | 8 | 7 | 14 | 9 | 6 | 4 | 8 |
| Nudel mit Käsesoße | 7 | 8 | 7 | 3 | 10 | 10 | 4 | 5 | 7 | 10 | 4 | 2 |
| Aglio olio | 10 | · | 7 | 6 | 5 | 5 | 4 | 14 | 5 | 8 | 7 | 5 |
| Nudel mit Ragu | 7 | 8 | 5 | 9 | 5 | 3 | 9 | · | 7 | 6 | 5 | 8 |
| Nudel mit Thunfischsoße | 7 | 10 | 2 | 6 | 5 | 5 | 4 | 9 | 2 | 8 | 5 | 5 |
| Nudel Mammarosa | 3 | 5 | 5 | 3 | 3 | 8 | 4 | 5 | 7 | 4 | 7 | 10 |
| Lasagne | 3 | · | 5 | 6 | 8 | 5 | 7 | · | 5 | 8 | 5 | 5 |
| Schlutzer | 7 | 2 | 7 | 3 | 8 | 3 | 9 | 5 | 5 | 6 | 2 | 5 |
| Tortellini mit Schinken-Rahm | 3 | 2 | 2 | 6 | 10 | 5 | 4 | 5 | 2 | 6 | 4 | 2 |

**Hauptspeise** (Tage je Monat: Jan 30, Feb 40, Mär 42, Apr 34, Mai 39, Jun 39, Jul 45, Aug 22, Sep 44, Okt 49, Nov 56, Dez 40)

| Gericht | Jan | Feb | Mär | Apr | Mai | Jun | Jul | Aug | Sep | Okt | Nov | Dez |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hühnerbrust | 10 | 5 | 10 | 3 | 10 | 8 | 7 | · | 9 | 6 | 7 | 8 |
| Champignonschnitzel | 3 | 8 | 5 | 9 | 8 | 5 | 4 | 9 | 7 | 8 | 4 | 10 |
| Truthahngeschnetzeltes | 7 | 8 | 5 | 3 | 10 | 5 | 4 | 5 | 5 | 6 | 5 | 12 |
| Truthahnbraten | · | 5 | 10 | 9 | · | · | 4 | 14 | 7 | 6 | 9 | 5 |
| Truthahnschnitzel | 7 | 2 | 5 | 3 | 8 | 18 | 7 | 5 | 5 | 2 | 2 | 5 |
| Schweinsschopf | 7 | 8 | 2 | 6 | 3 | · | 9 | 9 | 5 | 6 | 5 | 5 |
| Wienerschnitzel | · | 10 | 2 | 3 | 5 | 3 | 9 | 5 | 9 | 6 | 4 | 5 |
| Schweinsfilet | 3 | 5 | 5 | 9 | 8 | 3 | 4 | · | 5 | 4 | 7 | 5 |
| Schweinsschnitzel | 3 | 5 | 2 | 3 | 3 | 8 | 9 | 9 | 2 | 4 | 5 | 5 |
| Leberkas | 7 | · | 2 | 6 | 5 | 5 | 4 | 5 | 5 | 6 | 5 | 2 |

**Beilage** (Tage je Monat: Jan 30, Feb 40, Mär 42, Apr 34, Mai 39, Jun 39, Jul 45, Aug 22, Sep 44, Okt 49, Nov 56, Dez 41)

| Gericht | Jan | Feb | Mär | Apr | Mai | Jun | Jul | Aug | Sep | Okt | Nov | Dez |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reis | 23 | 22 | 24 | 21 | 18 | 18 | 24 | 27 | 20 | 27 | 21 | 22 |
| Pommes | 13 | 12 | 10 | 12 | 13 | 15 | 18 | 18 | 11 | 16 | 7 | 15 |
| Spatzlen | 10 | 8 | 10 | 12 | 13 | 5 | 9 | 14 | 11 | 10 | 11 | 15 |
| Püree | 10 | 12 | 12 | 12 | 18 | 8 | 7 | 14 | 7 | 8 | 11 | 5 |
| Ofenkartoffeln | 3 | 8 | 2 | 6 | 5 | 13 | 13 | 9 | 14 | 8 | 9 | 5 |
| Kartoffelsalat | 3 | 10 | 5 | 9 | 8 | 13 | 9 | 5 | 9 | 8 | 7 | 7 |
| Kroketten | 7 | 8 | 7 | 6 | 3 | 8 | 2 | 5 | 7 | 6 | 9 | 5 |
| Kartoffelgratin | 3 | 8 | 10 | 6 | 8 | 5 | 4 | · | 2 | 4 | 5 | 5 |
| Plent | 7 | 2 | 7 | 6 | 3 | 3 | 4 | · | 5 | 4 | 5 | 7 |
| Röstkartoffeln | 3 | 2 | 2 | 6 | 3 | 8 | 2 | · | 2 | 2 | 2 | 2 |

### Weihnachtszeit (1.–23. Dezember)

- **Vorspeise** (Dezembertage n=40): Fleischcannelloni 2× (5 % vs 0 % sonst, p = 0,020); Pizzastrudel 2× (5 % vs 2 % sonst, p = 0,265); Nudel Mammarosa 4× (10 % vs 5 % sonst, p = 0,168); Arrabbiata 4× (10 % vs 7 % sonst, p = 0,296)
- **Hauptspeise** (Dezembertage n=40): Sparerips 2× (5 % vs 2 % sonst, p = 0,169); Hauswurst 3× (8 % vs 3 % sonst, p = 0,124); Truthahngeschnetzeltes 5× (12 % vs 6 % sonst, p = 0,100); Hühnerhaxlen 3× (8 % vs 4 % sonst, p = 0,207); Zwiebelrostbraten 2× (5 % vs 2 % sonst, p = 0,296); Champignonschnitzel 4× (10 % vs 6 % sonst, p = 0,256)
- **Beilage** (Dezembertage n=41): Kartoffelstampf 2× (5 % vs 2 % sonst, p = 0,175); Salzkartoffeln 2× (5 % vs 2 % sonst, p = 0,273); Plent 3× (7 % vs 4 % sonst, p = 0,288)
- Letztes Menü vor Weihnachten 2024 (19.12.): Lasagne / Truthahngeschnetzeltes / Spatzlen
- Letztes Menü vor Weihnachten 2025 (19.12.): Nudel Mammarosa / Cordon Bleu / Kartoffelsalat
- Letztes Menü vor Weihnachten 2026 (18.12.): Amatriciana / Lachsfilet / Salzkartoffeln

## 6. Trends (2026 vs. 2024, 2025)

- **Vorspeise neu 2026** (12): Gnocchi mit Gorgonzolasoße (2×), Spinatknödel mit Käsesoße (2×), Gnocchi mit Kräutersauce (1×), Gnocchi mit Lachs (1×), Käse-Sofficini mit Tomantensoße (1×), Nudel mit Schinken-Rahm (1×), Pilzrisotto (1×), Spargelrisotto (1×), Speck-Zwiebel-Kuchen (1×), Spinatravioli mit Schinken-Rahm (1×), Tomatenrisotto (1×), Truthahn-Gemüse-Risotto (1×)
- **Vorspeise verschwunden 2026** (24): Fleischcannelloni (3×), Ravioli mit Parmesan-Butter (3×), Tomatenrisotto mit Mozzarella (3×), Gulaschsuppe (2×), Nudelsalat (2×), Omelett mit Schinken und Käse (2×), Plentauflauf (2×), Ravioli (2×), Fleischsuppe (1×), Gemüselasagne (1×), Gnocchi (1×), Gnocchi mit Ragu (1×), Kürbisrisotto (1×), Nudel mit Lachs und Tomantensoße (1×), Nudel mit Tomatensoße (1×), Nudel mit Tomatensoße und Schinken (1×), Putanesca (1×), Ravioli mit Käsesoße (1×), Ravioli mit Tomantensoße (1×), Reissalat (1×), Schlutzer Schinken-Rahm (1×), Schupfnudel mit Lachs (1×), Schüttelbrot-Risotto mit Speckstreifen (1×), Spinatknödel mit Gorgonzolasoße (1×)
- **Hauptspeise neu 2026** (15): Vitello tonnato (3×), Forelle (2×), Frittiertes Pangasiusfilet (2×), Hamburger (2×), Kalbsgulasch (2×), Schweinsfilet mit Pfeffersoße (2×), 1/2 Brathuhn (1×), Fleischkrapfln (1×), Hirschgulasch (1×), Lachsfilet (1×), Lammbraten (1×), Pangasiusfilet mit Kräuterrahmsoße (1×), Panierter Pangasius (1×), Spiegelei (1×), Surfleisch (1×)
- **Hauptspeise verschwunden 2026** (7): Pizzaiolaschnitzel (5×), Knödel (3×), Rotbarschfilet (2×), Frittiertes Schollenfilet (1×), Pangasiusfilet (1×), Paprika-Schweinegulasch (1×), Saures Rindfleisch (1×)
- **Beilage neu 2026** (4): Wedges (8×), Röstinchen (4×), Kartoffel-Käse-Kroketten (1×), Knödel (1×)
- **Beilage verschwunden 2026** (3): Gulasch (3×), Safranreis (1×), Zucchini (1×)

**Aufsteiger / Absteiger** (Anteil 2025 → 2026, Gerichte mit n ≥ 5):

| Kategorie | Gericht |  | 2025 | 2026 |
|---|---|---|---|---|
| Vorspeise | Tortellini mit Schinken-Rahm | ↑ | 3,6 % | 5,8 % |
| Vorspeise | Gnocchi mit Tomatensoße | ↑ | 2,7 % | 4,4 % |
| Vorspeise | Lasagne | ↑ | 4,1 % | 5,8 % |
| Vorspeise | Hirten | ↑ | 5,9 % | 7,1 % |
| Vorspeise | Spinatcannelloni | ↑ | 1,8 % | 2,7 % |
| Vorspeise | Spinatspatzlen | ↓ | 4,5 % | 2,2 % |
| Vorspeise | Nudel mit Thunfischsoße | ↓ | 6,4 % | 4,9 % |
| Vorspeise | Aglio olio | ↓ | 6,8 % | 5,8 % |
| Vorspeise | Nudel mit Ragu | ↓ | 6,4 % | 5,3 % |
| Vorspeise | Arrabbiata | ↓ | 7,3 % | 6,6 % |
| Hauptspeise | Sparerips | ↑ | 0,5 % | 3,1 % |
| Hauptspeise | Rindsschnitzel | ↑ | 0,5 % | 1,8 % |
| Hauptspeise | Currywurst | ↑ | 1,4 % | 2,7 % |
| Hauptspeise | Cordon Bleu | ↑ | 2,3 % | 3,5 % |
| Hauptspeise | Hühnerhaxlen | ↑ | 3,2 % | 4,4 % |
| Hauptspeise | Schweinskotelett | ↓ | 5,4 % | 1,3 % |
| Hauptspeise | Truthahnschnitzel | ↓ | 7,2 % | 3,5 % |
| Hauptspeise | Schweinsschnitzel | ↓ | 5,9 % | 4,0 % |
| Hauptspeise | Pizzaiolaschnitzel | ↓ | 1,8 % | 0,0 % |
| Hauptspeise | Champignonschnitzel | ↓ | 7,2 % | 5,8 % |
| Beilage | Wedges | ↑ | 0,0 % | 3,5 % |
| Beilage | Spatzlen | ↑ | 8,1 % | 11,5 % |
| Beilage | Kartoffelsalat | ↑ | 6,8 % | 9,7 % |
| Beilage | Bratkartoffeln | ↑ | 0,5 % | 2,2 % |
| Beilage | Pommes | ↑ | 12,7 % | 14,1 % |
| Beilage | Ofenkartoffeln | ↓ | 10,4 % | 5,3 % |
| Beilage | Reis | ↓ | 24,4 % | 20,3 % |
| Beilage | Kartoffelgratin | ↓ | 7,2 % | 3,5 % |
| Beilage | Plent | ↓ | 5,4 % | 4,0 % |
| Beilage | Röstkartoffeln | ↓ | 3,2 % | 2,2 % |

### Gewichtung nach Aktualität

Mittlerer Log-Loss einer reinen Häufigkeitsprognose für jeden Tag 2026 (nur Vergangenheit, Gewicht 0,5^(Alter/Halbwertszeit), Glättung 0,5; kleiner = besser). Zeigt, ob jüngere Menüs mehr zählen sollten (Refraktärzeit und Wochentag sind hier bewusst nicht enthalten).

| Kategorie | 30 T | 60 T | 90 T | 180 T | 365 T | ∞ (ungewichtet) |
|---|---|---|---|---|---|---|
| Vorspeise | 3,771 | 3,624 | 3,567 | 3,522 | 3,517 | 3,534 |
| Hauptspeise | 3,747 | 3,658 | 3,626 | 3,608 | 3,614 | 3,637 |
| Beilage | 2,643 | 2,580 | 2,563 | 2,557 | 2,565 | 2,583 |

Aktualitätsgewichtung: beste Halbwertszeit (Log-Loss, Tage) – Vorspeise 365, Hauptspeise 180, Beilage 180.

### Anteile je Jahr (Top-Gerichte)

**Vorspeise**

| Gericht | 2024 | 2025 | 2026 |
|---|---|---|---|
| Arrabbiata | 6,1 % | 7,3 % | 6,6 % |
| Hirten | 6,1 % | 5,9 % | 7,1 % |
| Nudel mit Käsesoße | 3,0 % | 6,8 % | 6,6 % |
| Aglio olio | 3,0 % | 6,8 % | 5,8 % |
| Nudel mit Ragu | 9,1 % | 6,4 % | 5,3 % |
| Nudel mit Thunfischsoße | 6,1 % | 6,4 % | 4,9 % |
| Nudel Mammarosa | 6,1 % | 5,0 % | 5,8 % |
| Lasagne | 6,1 % | 4,1 % | 5,8 % |
| Schlutzer | 3,0 % | 5,5 % | 4,9 % |
| Tortellini mit Schinken-Rahm | 0,0 % | 3,6 % | 5,8 % |
| Amatriciana | 3,0 % | 4,5 % | 4,0 % |
| Nudel mit Pesto | 3,0 % | 3,2 % | 4,0 % |
| Gnocchi mit Tomatensoße | 0,0 % | 2,7 % | 4,4 % |
| Spinatspatzlen | 3,0 % | 4,5 % | 2,2 % |
| Pizzastrudel | 3,0 % | 2,3 % | 2,6 % |

**Hauptspeise**

| Gericht | 2024 | 2025 | 2026 |
|---|---|---|---|
| Hühnerbrust | 6,1 % | 7,2 % | 7,1 % |
| Champignonschnitzel | 6,1 % | 7,2 % | 5,8 % |
| Truthahngeschnetzeltes | 6,1 % | 5,9 % | 6,6 % |
| Truthahnbraten | 12,1 % | 5,0 % | 5,3 % |
| Truthahnschnitzel | 6,1 % | 7,2 % | 3,5 % |
| Schweinsschopf | 9,1 % | 5,0 % | 4,9 % |
| Wienerschnitzel | 3,0 % | 5,4 % | 5,3 % |
| Schweinsfilet | 6,1 % | 5,4 % | 4,4 % |
| Schweinsschnitzel | 3,0 % | 5,9 % | 4,0 % |
| Leberkas | 6,1 % | 4,5 % | 4,0 % |
| Hühnerhaxlen | 6,1 % | 3,2 % | 4,4 % |
| Chilli con carne | 0,0 % | 4,5 % | 3,5 % |
| Schweinskotelett | 6,1 % | 5,4 % | 1,3 % |
| Hauswurst | 3,0 % | 3,2 % | 3,1 % |
| Cordon Bleu | 0,0 % | 2,3 % | 3,5 % |

**Beilage**

| Gericht | 2024 | 2025 | 2026 |
|---|---|---|---|
| Reis | 21,2 % | 24,4 % | 20,3 % |
| Pommes | 9,1 % | 12,7 % | 14,1 % |
| Spatzlen | 18,2 % | 8,1 % | 11,5 % |
| Püree | 6,1 % | 10,0 % | 10,6 % |
| Ofenkartoffeln | 12,1 % | 10,4 % | 5,3 % |
| Kartoffelsalat | 3,0 % | 6,8 % | 9,7 % |
| Kroketten | 6,1 % | 6,3 % | 5,7 % |
| Kartoffelgratin | 3,0 % | 7,2 % | 3,5 % |
| Plent | 3,0 % | 5,4 % | 4,0 % |
| Röstkartoffeln | 6,1 % | 3,2 % | 2,2 % |
| Salzkartoffeln | 3,0 % | 2,3 % | 2,6 % |
| Kartoffelstampf | 6,1 % | 1,4 % | 1,8 % |
| Wedges | 0,0 % | 0,0 % | 3,5 % |
| Bratkartoffeln | 0,0 % | 0,4 % | 2,2 % |
| Röstinchen | 0,0 % | 0,0 % | 1,8 % |

## 7. Spieler

Punkte = Neuberechnung der Engine (`tips.points`; identisch mit dem Excel bis auf dokumentierte manuelle Korrekturen). Nur servierte Tage vor dem Stichtag. „Alles falsch“ = 0 Punkte, „Alles richtig“ = 3 Punkte.

| Jahr | Spieler | Tage | Punkte | P./Tag | Alles falsch | Alles richtig | V | H | B | R4-Verstöße | Abw. Excel |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026 | Andreas | 216 | 61,0 | 0,282 | 137 (63 %) | 0 | 10 % | 12 % | 25 % | 2 | 1 |
| 2026 | Johannes Paul III | 209 | 59,0 | 0,282 | 139 (67 %) | 3 | 9 % | 12 % | 24 % | 1 | 0 |
| 2026 | Johannes | 209 | 58,0 | 0,278 | 132 (63 %) | 1 | 8 % | 11 % | 28 % | 5 | 0 |
| 2026 | Lorenz | 29 | 8,0 | 0,276 | 16 (55 %) | 0 | 3 % | 10 % | 38 % | 0 | 0 |
| 2026 | Noah | 219 | 55,0 | 0,251 | 150 (68 %) | 1 | 7 % | 10 % | 25 % | 3 | 0 |
| 2025 | Noah | 213 | 51,5 | 0,242 | 151 (71 %) | 1 | 11 % | 8 % | 17 % | 0 | 0 |
| 2025 | Andreas | 214 | 47,5 | 0,222 | 153 (72 %) | 1 | 8 % | 8 % | 20 % | 3 | 1 |
| 2025 | Johannes | 209 | 39,0 | 0,187 | 158 (76 %) | 1 | 8 % | 4 % | 16 % | 0 | 2 |
| 2024 | Johannes | 27 | 6,0 | 0,222 | 20 (74 %) | 0 | 15 % | 8 % | 8 % | 0 | 0 |
| 2024 | Andreas | 34 | 6,5 | 0,191 | 29 (85 %) | 1 | 9 % | 6 % | 9 % | 0 | 0 |
| 2024 | Noah | 29 | 3,0 | 0,103 | 24 (83 %) | 0 | 0 % | 7 % | 14 % | 0 | 0 |

### Lieblingstipps

| Jahr | Spieler | Vorspeise | Hauptspeise | Beilage |
|---|---|---|---|---|
| 2026 | Andreas | Nudel mit Käsesoße 23, Spinatspatzlen 20, Lasagne 18 | Wienerschnitzel 31, Champignonschnitzel 25, Currywurst 21 | Pommes 59, Reis 43, Kartoffelsalat 29 |
| 2026 | Johannes Paul III | Hirten 21, Nudel mit Käsesoße 20, Amatriciana 18 | Champignonschnitzel 21, Wienerschnitzel 20, Hühnerbrust 19 | Reis 53, Pommes 31, Kartoffelsalat 26 |
| 2026 | Johannes | Carbonara 28, Amatriciana 26, Hirten 21 | Wienerschnitzel 33, Champignonschnitzel 29, Hühnerhaxlen 20 | Pommes 53, Reis 50, Kartoffelsalat 23 |
| 2026 | Lorenz | Amatriciana 4, Carbonara 4, Nudel mit Thunfischsoße 4 | Truthahngeschnetzeltes 6, Cordon Bleu 5, Wienerschnitzel 4 | Reis 9, Kartoffelsalat 5, Püree 5 |
| 2026 | Noah | Amatriciana 39, Carbonara 27, Aglio olio 23 | Truthahngeschnetzeltes 42, Champignonschnitzel 40, Wienerschnitzel 19 | Reis 53, Püree 45, Kartoffelgratin 26 |
| 2025 | Noah | Hirten 39, Lasagne 34, Aglio olio 23 | Truthahnschnitzel 24, Champignonschnitzel 22, Schweinsfilet 22 | Reis 51, Püree 27, Kartoffelgratin 23 |
| 2025 | Andreas | Tortellini mit Schinken-Rahm 24, Hirten 21, Nudel mit Käsesoße 21 | Leberkas 23, Wienerschnitzel 21, Champignonschnitzel 18 | Pommes 47, Reis 32, Püree 25 |
| 2025 | Johannes | Hirten 36, Carbonara 32, Lasagne 17 | Wienerschnitzel 23, Hühnerhaxlen 21, Truthahnschnitzel 19 | Pommes 53, Reis 35, Ofenkartoffeln 32 |
| 2024 | Johannes | Carbonara 5, Hirten 5, Käseknödel 3 | Wienerschnitzel 6, Knödel 4, Schweinsbraten 3 | Kartoffelsalat 5, Gulasch 4, Ofenkartoffeln 4 |
| 2024 | Andreas | Lasagne 6, Spinatspatzlen 5, Nudel mit Käsesoße 4 | Leberkas 6, Hauswurst 3, Pizzaiolaschnitzel 3 | Ofenkartoffeln 6, Reis 6, Röstkartoffeln 6 |
| 2024 | Noah | Lasagne 7, Carbonara 6, Tortellini mit Ragu 4 | Champignonschnitzel 6, Hauswurst 5, Leberkas 3 | Reis 6, Kartoffelsalat 5, Ofenkartoffeln 4 |

### Was funktioniert? (alle Spieler, Ebene Einzeltipp)

Trefferquote je Kategorie, je nachdem ob der getippte Name zu den 5 bis dahin häufigsten gehörte, und je nach Arbeitstagen seit dem letzten Servieren des getippten Gerichts (Fisch außerhalb der Fastenzeit als Gruppe „Fisch“). Die ersten 20 servierten Tage sind ausgenommen (noch keine Historie).

| Kategorie | Tipp in Top-5 | Tipp außerhalb Top-5 |
|---|---|---|
| Vorspeise | 13,1 % (n=404) | 7,0 % (n=1146) |
| Hauptspeise | 11,9 % (n=513) | 8,1 % (n=1037) |
| Beilage | 29,3 % (n=939) | 11,0 % (n=609) |

| Kategorie | 1–2 AT | 3–5 AT | 6–10 AT | 11–20 AT | 21–40 AT | > 40 AT | nie serviert |
|---|---|---|---|---|---|---|---|
| Vorspeise | 0,0 % (12) | 3,3 % (60) | 6,6 % (317) | 11,6 % (613) | 9,8 % (317) | 3,9 % (180) | 2,0 % (51) |
| Hauptspeise | 0,0 % (9) | 4,1 % (97) | 4,6 % (325) | 11,8 % (629) | 11,4 % (316) | 8,7 % (104) | 10,0 % (70) |
| Beilage | 25,0 % (92) | 28,7 % (513) | 22,0 % (418) | 18,0 % (334) | 14,5 % (117) | 4,8 % (63) | 0,0 % (11) |

- Vorspeise: Top-5-Tipps treffen 13,1 % vs 7,0 % (besser, Faktor 1,88).
- Hauptspeise: Top-5-Tipps treffen 11,9 % vs 8,1 % (besser, Faktor 1,47).
- Beilage: Top-5-Tipps treffen 29,3 % vs 11,0 % (besser, Faktor 2,66).

→ Tipps auf Gerichte, die erst vor 1–5 Arbeitstagen serviert wurden, treffen bei der Vorspeise nur 2,8 % (n=72) gegenüber 8,9 % sonst; Hauptspeise 3,8 % vs 9,8 %; Beilage 28,1 % vs 18,2 %.

### Strategie-Kennzahlen je Spieler und Jahr

Top-5-Anteil = Anteil der Tipps auf die 5 bis dahin häufigsten Gerichte; Vielfalt = mittlere Entropie der eigenen Tipps (bit); kürzlich = Anteil der Tipps auf Gerichte der letzten 5 Arbeitstage.

| Jahr | Spieler | P./Tag | Rang | Top-5-Anteil | Vielfalt | kürzlich |
|---|---|---|---|---|---|---|
| 2026 | Andreas | 0,282 | 1 | 40 % | 3,71 | 16 % |
| 2026 | Johannes Paul III | 0,282 | 2 | 45 % | 3,89 | 19 % |
| 2026 | Johannes | 0,278 | 3 | 39 % | 3,83 | 15 % |
| 2026 | Lorenz | 0,276 | 4 | 44 % | 3,13 | 21 % |
| 2026 | Noah | 0,251 | 5 | 50 % | 3,51 | 18 % |
| 2025 | Noah | 0,242 | 1 | 36 % | 3,80 | 16 % |
| 2025 | Andreas | 0,222 | 2 | 35 % | 3,91 | 15 % |
| 2025 | Johannes | 0,187 | 3 | 36 % | 3,89 | 19 % |
| 2024 | Johannes | 0,222 | 1 | 25 % | 3,19 | 11 % |
| 2024 | Andreas | 0,191 | 2 | 26 % | 3,46 | 7 % |
| 2024 | Noah | 0,103 | 3 | 30 % | 3,25 | 10 % |

Korrelation mit Punkten/Tag über 7 Spieler-Jahre mit ≥ 100 Tagen (sehr kleine Stichprobe, nur Hinweis): Top-5-Anteil r=0,49, Vielfalt r=-0,27, kürzlich r=-0,16, V-Trefferquote r=0,24. Die Vorspeise zählt doppelt so viel wie H oder B (1 vs 0,5 Punkte); über die Spieler-Jahre erklärt die V-Trefferquote die Rangfolge aber nur schwach.

### Notizen je Spieler

- **Andreas 2026**: 0,28 Punkte/Tag (Rang 1/5 in 2026). Top-5-Anteil der Tipps 40 %, Vielfalt 3,7 bit, 16 % Tipps auf Gerichte, die in den letzten 5 Arbeitstagen serviert wurden. Stärkste Kategorie: Beilage (25 % Treffer). Regel-4-Verstöße: 2.
- **Johannes Paul III 2026**: 0,28 Punkte/Tag (Rang 2/5 in 2026). Top-5-Anteil der Tipps 45 %, Vielfalt 3,9 bit, 19 % Tipps auf Gerichte, die in den letzten 5 Arbeitstagen serviert wurden. Stärkste Kategorie: Beilage (24 % Treffer). Regel-4-Verstöße: 1.
- **Johannes 2026**: 0,28 Punkte/Tag (Rang 3/5 in 2026). Top-5-Anteil der Tipps 39 %, Vielfalt 3,8 bit, 15 % Tipps auf Gerichte, die in den letzten 5 Arbeitstagen serviert wurden. Stärkste Kategorie: Beilage (28 % Treffer). Regel-4-Verstöße: 5.
- **Lorenz 2026**: 0,28 Punkte/Tag (Rang 4/5 in 2026). Top-5-Anteil der Tipps 44 %, Vielfalt 3,1 bit, 21 % Tipps auf Gerichte, die in den letzten 5 Arbeitstagen serviert wurden. Stärkste Kategorie: Beilage (38 % Treffer).
- **Noah 2026**: 0,25 Punkte/Tag (Rang 5/5 in 2026). Top-5-Anteil der Tipps 50 %, Vielfalt 3,5 bit, 18 % Tipps auf Gerichte, die in den letzten 5 Arbeitstagen serviert wurden. Stärkste Kategorie: Beilage (25 % Treffer). Regel-4-Verstöße: 3.
- **Noah 2025**: 0,24 Punkte/Tag (Rang 1/3 in 2025). Top-5-Anteil der Tipps 36 %, Vielfalt 3,8 bit, 16 % Tipps auf Gerichte, die in den letzten 5 Arbeitstagen serviert wurden. Stärkste Kategorie: Beilage (17 % Treffer).
- **Andreas 2025**: 0,22 Punkte/Tag (Rang 2/3 in 2025). Top-5-Anteil der Tipps 35 %, Vielfalt 3,9 bit, 15 % Tipps auf Gerichte, die in den letzten 5 Arbeitstagen serviert wurden. Stärkste Kategorie: Beilage (20 % Treffer). Regel-4-Verstöße: 3.
- **Johannes 2025**: 0,19 Punkte/Tag (Rang 3/3 in 2025). Top-5-Anteil der Tipps 36 %, Vielfalt 3,9 bit, 19 % Tipps auf Gerichte, die in den letzten 5 Arbeitstagen serviert wurden. Stärkste Kategorie: Beilage (16 % Treffer).
- **Johannes 2024**: 0,22 Punkte/Tag (Rang 1/3 in 2024). Top-5-Anteil der Tipps 25 %, Vielfalt 3,2 bit, 11 % Tipps auf Gerichte, die in den letzten 5 Arbeitstagen serviert wurden. Stärkste Kategorie: Vorspeise (15 % Treffer).
- **Andreas 2024**: 0,19 Punkte/Tag (Rang 2/3 in 2024). Top-5-Anteil der Tipps 26 %, Vielfalt 3,5 bit, 7 % Tipps auf Gerichte, die in den letzten 5 Arbeitstagen serviert wurden. Stärkste Kategorie: Vorspeise (9 % Treffer).
- **Noah 2024**: 0,10 Punkte/Tag (Rang 3/3 in 2024). Top-5-Anteil der Tipps 30 %, Vielfalt 3,2 bit, 10 % Tipps auf Gerichte, die in den letzten 5 Arbeitstagen serviert wurden. Stärkste Kategorie: Beilage (14 % Treffer).

## Methodik

- Datenbasis: `data/menus.csv` (Status `served`), `data/tips.csv`; Namen kanonisch nach `data/aliases.json` (siehe `reports/alias_candidates.md`).
- Häufigkeiten, Abstände, Wochentage, Paare, Saison: erste angesagte Option. Neu/verschwunden: alle Optionen.
- Arbeitstage = alle Spieltage (serviert/unbekannt/offen) ohne freie Tage; Saisonpausen zählen nicht.
- p-Werte: exakter Binomialtest (einseitig, außer Sommer/Winter), ohne Korrektur für Mehrfachtests – kleine p-Werte bei vielen Tests sind Hinweise, keine Beweise.
- Spieler: nur Tipps vor dem Stichtag (Regel 6), Punkte aus der Engine-Neuberechnung.

