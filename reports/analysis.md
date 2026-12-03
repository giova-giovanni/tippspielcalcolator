# Analyse Tippspiel Essen Wies

_Automatisch erzeugt von `engine/analyze.py` am 2026-12-03 09:34 UTC (Stichtag 2026-12-03). Datenstand: 471 servierte Menüs (2024: 34, 2025: 221, 2026: 216), letztes Menü 2026-12-02._

## Riassunto (IT)

- **Dati**: 471 menù serviti (2024: 34, 2025: 221, 2026: 216); piatti distinti: primo 62, secondo 49, contorno 20.
- **Primo più frequenti**: Arrabbiata (32), Nudel mit Käsesoße (31), Hirten (30); i primi 5 coprono 32 % dei giorni.
- **Secondo più frequenti**: Hühnerbrust (33), Champignonschnitzel (30), Truthahngeschnetzeltes (29); i primi 5 coprono 31 % dei giorni.
- **Contorno più frequenti**: Reis (105), Pommes (61), Spatzlen (49); i primi 5 coprono 64 % dei giorni.
- **Ripetizioni**: la cucina evita le ripetizioni. Primo e secondo: mai due volte nella stessa settimana (0 e 0 coppie contro 40 e 40 attese per caso, p < 0,001); quasi nessuna ripetizione entro 5 (primo) / 3 (secondo) giorni lavorativi; intervallo mediano 17 / 19 giorni lavorativi. Il contorno si ripete molto di più (18 coppie nella stessa settimana, 105 attese per caso). → Non tippare primo/secondo serviti negli ultimi giorni o già serviti questa settimana.
- **Giorno della settimana**: Reis (contorno) il lunedì 46/105 (atteso 19 %, p < 0,001); Schweinskotelett (secondo) il mercoledì 13/17 (atteso 21 %, p < 0,001); Arrabbiata (primo) il lunedì 18/32 (atteso 19 %, p < 0,001); Champignonschnitzel (secondo) il lunedì 17/30 (atteso 19 %, p < 0,001). 4 effetti restano significativi anche con correzione di Bonferroni: il giorno della settimana conta.
- **Ipotesi confermate**: pesce (tutti) il venerdì 11/13; pesce fuori Quaresima il venerdì 3/3; Plent (polenta) il venerdì 10/21. Non confermate: Scombri, Leberkas.
- **Contorno ↔ secondo**: conoscendo il secondo, il contorno più tipico è giusto nel 49 % dei casi (leave-one-out) contro 22 % tippando sempre Reis (es. Champignonschnitzel → Reis 77 %, Wienerschnitzel → Kartoffelsalat 83 %, Chilli con carne → Reis 100 %, Hühnerhaxlen → Pommes 67 %). Primo e secondo invece sono quasi indipendenti (MI 1,66 bit vs 1,62 per caso, p = 0,159).
- **Quaresima / pesce**: pesce in Quaresima nel 16 % dei giorni contro 1 % fuori (10 vs 3 giorni). Nessuna differenza significativa estate/inverno.
- **Trend 2026**: nuovi primi 12, nuovi secondi 14; spariti primi 24, secondi 7 (quasi tutti piatti rari, ≤ 3 volte). Pesatura per recenza (emivita migliore in giorni, log-loss): primo 365, secondo 180, contorno 180.
- **Giocatori 2026**: miglior media Lorenz con 0,32 punti/giorno. Tipp (tutti i giocatori e anni) su piatti serviti negli ultimi 5 giorni lavorativi: primo centrato nel 2,8 % (n=71) contro 9,0 % per gli altri tipp; il momento migliore per tippare un primo è 11–20 giorni lavorativi dopo l'ultima volta (11,6 %).

## Kernaussagen

- **Keine Wiederholung in derselben Woche**: Vorspeise nie zweimal in derselben Kalenderwoche (0 Paare, Zufall 40,2, p < 0,001), Hauptspeise nie zweimal in derselben Kalenderwoche (0 Paare, Zufall 39,8, p < 0,001). Beilage dagegen 18 Paare (Zufall 104,9), v. a. Reis.
- **Mindestabstand**: Vorspeise frühestens wieder nach 3 Arbeitstagen, Hauptspeise nach 2; innerhalb von 5 bzw. 3 AT praktisch nie (< 25 % der Zufallsrate). Median-Abstand 17,0 (V), 19,0 (H), 8,0 (B) Arbeitstage.
- **Wochenrhythmus**: Bei Abständen von 10, 15, … 30 AT (gleicher Wochentag) ist dieselbe Speise häufiger als bei anderen Abständen – V 5,0 % vs 4,0 % (p = 0,016), H 5,4 % vs 3,9 % (p < 0,001). Spitze Vorspeise L=30: 6,6 % vs 4,4 % (p = 0,029). Spitze Hauptspeise L=20: 8,4 % vs 4,3 % (p < 0,001).
- **Wochentag**: Reis (Beilage) am Montag 46/105 (44 %, erwartet 19 %, Lift 2,3, p < 0,001, Bonferroni-signifikant).
- **Wochentag**: Schweinskotelett (Hauptspeise) am Mittwoch 13/17 (76 %, erwartet 21 %, Lift 3,7, p < 0,001, Bonferroni-signifikant).
- **Wochentag**: Arrabbiata (Vorspeise) am Montag 18/32 (56 %, erwartet 19 %, Lift 2,9, p < 0,001, Bonferroni-signifikant).
- **Wochentag**: Champignonschnitzel (Hauptspeise) am Montag 17/30 (57 %, erwartet 19 %, Lift 2,9, p < 0,001, Bonferroni-signifikant).
- **Hypothese Fisch (alle Fischgerichte)**: häufigster Tag Freitag 11/13 (Mo–Fr: 0/0/2/0/11, p < 0,001) → bestätigt.
- **Hypothese Fisch außerhalb Fastenzeit**: häufigster Tag Freitag 3/3 (Mo–Fr: 0/0/0/0/3, p = 0,007) → bestätigt.
- **Hypothese Scombri**: häufigster Tag Freitag 2/3 (Mo–Fr: 0/0/1/0/2, p = 0,096) → nicht bestätigt.
- **Hypothese Plent**: häufigster Tag Freitag 10/21 (Mo–Fr: 0/0/5/6/10, p = 0,003) → bestätigt.
- **Hypothese Leberkas**: häufigster Tag Mittwoch 6/21 (Mo–Fr: 3/3/6/5/4, p = 0,255) → nicht bestätigt.
- **Hypothese Hauswurst**: häufigster Tag Freitag 7/15 (Mo–Fr: 0/0/4/4/7, p = 0,014) → Tendenz.
- **Beilage hängt an der Hauptspeise**: mit bekannter Hauptspeise trifft die typische Beilage in 49 % der Fälle (Leave-one-out), ohne nur 22 % (Reis); Entropie 3,53 → 1,46 bit. Feste Paare: Champignonschnitzel → Reis 77 % (23), Wienerschnitzel → Kartoffelsalat 83 % (20), Chilli con carne → Reis 100 % (18), Hühnerhaxlen → Pommes 67 % (12), Hauswurst → Plent 100 % (14), Cordon Bleu → Kartoffelsalat 100 % (13), Currywurst → Pommes 100 % (9), Sparerips → Pommes 62 % (5), Gekochtes Rindfleisch → Salzkartoffeln 100 % (6), Pizzaiolaschnitzel → Ofenkartoffeln 60 % (3).
- **Vorspeise ↔ Hauptspeise**: kaum Zusammenhang (MI 1,656 vs Zufall 1,622 bit, p = 0,159); einzelne Paare mit hohem Lift entstehen v. a. über den gemeinsamen Wochentag.
- **Fisch & Fastenzeit**: Fisch an 16 % der Fastentage (10) vs 1 % sonst (3; p < 0,001). Sommer/Winter: keine signifikanten Unterschiede.
- Aktualitätsgewichtung: beste Halbwertszeit (Log-Loss, Tage) – Vorspeise 365, Hauptspeise 180, Beilage 180.
- **Tipp-Timing (alle Spieler)**: Tipps auf Gerichte, die vor 1–5 AT serviert wurden, treffen bei V nur 2,8 % (sonst 9,0 %), bei H 3,9 % (sonst 9,6 %). Beste Abstandsklasse: Vorspeise 11–20 AT (11,6 %, n=601), Hauptspeise 21–40 AT (11,8 %, n=305), Beilage 3–5 AT (28,5 %, n=499).
- **Spieler 2026**: beste Quote Lorenz mit 0,318 Punkten/Tag; Spannweite 0,071 Punkte/Tag: Lorenz 0,318 (22 T.), Andreas 0,285 (209 T.), Johannes 0,282 (202 T.), Johannes Paul III 0,281 (201 T.), Noah 0,248 (212 T.).

## 1. Häufigkeiten

Gezählt wird die erste angesagte Option (bei „A / B“ zählt A). „zuletzt“ berücksichtigt alle Optionen.

| Kategorie | verschiedene Gerichte | 2024 | 2025 | 2026 | Top-5-Anteil | Entropie (bit) |
|---|---|---|---|---|---|---|
| Vorspeise | 62 | 24 | 44 | 41 | 32 % | 4,97 |
| Hauptspeise | 49 | 20 | 35 | 42 | 31 % | 4,92 |
| Beilage | 20 | 13 | 14 | 18 | 64 % | 3,53 |

### Vorspeise – Top 20

| # | Gericht | gesamt | Anteil | 2024 | 2025 | 2026 | zuletzt |
|---|---|---|---|---|---|---|---|
| 1 | Arrabbiata | 32 | 6,8 % | 2 | 16 | 14 | 2026-11-23 |
| 2 | Nudel mit Käsesoße | 31 | 6,6 % | 1 | 15 | 15 | 2026-11-11 |
| 3 | Hirten | 30 | 6,4 % | 2 | 13 | 15 | 2026-11-19 |
| 4 | Aglio olio | 29 | 6,2 % | 1 | 15 | 13 | 2026-11-16 |
| 5 | Nudel mit Ragu | 27 | 5,8 % | 3 | 14 | 10 | 2026-11-16 |
| 6 | Nudel mit Thunfischsoße | 27 | 5,8 % | 2 | 14 | 11 | 2026-12-01 |
| 7 | Nudel Mammarosa | 25 | 5,3 % | 2 | 11 | 12 | 2026-11-26 |
| 8 | Schlutzer | 24 | 5,1 % | 1 | 12 | 11 | 2026-10-20 |
| 9 | Lasagne | 23 | 4,9 % | 2 | 9 | 12 | 2026-11-25 |
| 10 | Tortellini mit Schinken-Rahm | 20 | 4,3 % | 0 | 8 | 12 | 2026-11-03 |
| 11 | Amatriciana | 19 | 4,0 % | 1 | 10 | 8 | 2026-11-09 |
| 12 | Nudel mit Pesto | 17 | 3,6 % | 1 | 7 | 9 | 2026-11-04 |
| 13 | Gnocchi mit Tomatensoße | 16 | 3,4 % | 0 | 6 | 10 | 2026-11-30 |
| 14 | Spinatspatzlen | 16 | 3,4 % | 1 | 10 | 5 | 2026-09-29 |
| 15 | Pizzastrudel | 12 | 2,6 % | 1 | 5 | 6 | 2026-12-02 |
| 16 | Käseknödel | 11 | 2,4 % | 2 | 4 | 5 | 2026-09-24 |
| 17 | Spinatcannelloni | 11 | 2,4 % | 1 | 4 | 6 | 2026-10-29 |
| 18 | Carbonara | 10 | 2,1 % | 1 | 4 | 5 | 2026-09-18 |
| 19 | Nudel mit Lachs | 10 | 2,1 % | 0 | 5 | 5 | 2026-11-27 |
| 20 | Nudel mit Salsiccia-Ragu | 5 | 1,1 % | 0 | 2 | 3 | 2026-09-03 |

**Selten (n ≤ 2, 33 Gerichte):** Gerstsuppe, Gnocchi mit Gorgonzolasoße, Omelett mit Schinken und Käse, Plentauflauf, Ravioli, Spinatknödel, Spinatknödel mit Käsesoße, Spinatravioli, Gemüselasagne, Gnocchi, Gnocchi mit Kräutersauce, Gnocchi mit Lachs, Gnocchi mit Ragu, Gulaschsuppe, Käse-Sofficini mit Tomantensoße, Kürbisrisotto, Nudel mit Lachs und Tomantensoße, Nudel mit Schinken-Rahm, Nudel mit Tomatensoße, Nudel mit Tomatensoße und Schinken, Pilzrisotto, Putanesca, Ravioli mit Käsesoße, Ravioli mit Tomantensoße, Schlutzer Schinken-Rahm, Schupfnudel mit Lachs, Schüttelbrot-Risotto mit Speckstreifen, Spargelrisotto, Speck-Zwiebel-Kuchen, Spinatknödel mit Gorgonzolasoße, Spinatravioli mit Schinken-Rahm, Tomatenrisotto, Truthahn-Gemüse-Risotto

**Nur als Alternative angesagt:** Fleischsuppe, Nudelsalat, Reissalat

### Hauptspeise – Top 20

| # | Gericht | gesamt | Anteil | 2024 | 2025 | 2026 | zuletzt |
|---|---|---|---|---|---|---|---|
| 1 | Hühnerbrust | 33 | 7,0 % | 2 | 16 | 15 | 2026-11-19 |
| 2 | Champignonschnitzel | 30 | 6,4 % | 2 | 16 | 12 | 2026-11-23 |
| 3 | Truthahngeschnetzeltes | 29 | 6,2 % | 2 | 13 | 14 | 2026-12-01 |
| 4 | Truthahnbraten | 26 | 5,5 % | 4 | 11 | 11 | 2026-11-25 |
| 5 | Truthahnschnitzel | 26 | 5,5 % | 2 | 16 | 8 | 2026-09-14 |
| 6 | Schweinsschopf | 25 | 5,3 % | 3 | 11 | 11 | 2026-11-18 |
| 7 | Wienerschnitzel | 24 | 5,1 % | 1 | 12 | 11 | 2026-11-17 |
| 8 | Schweinsfilet | 23 | 4,9 % | 2 | 12 | 9 | 2026-11-27 |
| 9 | Schweinsschnitzel | 23 | 4,9 % | 1 | 13 | 9 | 2026-12-02 |
| 10 | Leberkas | 21 | 4,5 % | 2 | 10 | 9 | 2026-11-24 |
| 11 | Chilli con carne | 18 | 3,8 % | 0 | 10 | 8 | 2026-11-02 |
| 12 | Hühnerhaxlen | 18 | 3,8 % | 2 | 7 | 9 | 2026-11-26 |
| 13 | Schweinskotelett | 17 | 3,6 % | 2 | 12 | 3 | 2026-06-10 |
| 14 | Hauswurst | 14 | 3,0 % | 1 | 7 | 6 | 2026-10-16 |
| 15 | Cordon Bleu | 13 | 2,8 % | 0 | 5 | 8 | 2026-11-05 |
| 16 | Zwiebelrostbraten | 13 | 2,8 % | 1 | 5 | 7 | 2026-11-13 |
| 17 | Schweinsgulasch | 11 | 2,3 % | 0 | 5 | 6 | 2026-10-09 |
| 18 | Zigeunerschnitzel | 11 | 2,3 % | 0 | 5 | 6 | 2026-11-03 |
| 19 | Currywurst | 9 | 1,9 % | 0 | 3 | 6 | 2026-11-10 |
| 20 | Sparerips | 8 | 1,7 % | 1 | 1 | 6 | 2026-11-20 |

**Selten (n ≤ 2, 17 Gerichte):** Forelle, Frittiertes Pangasiusfilet, Hamburger, Kalbsgulasch, Rotbarschfilet, Schweinsfilet mit Pfeffersoße, 1/2 Brathuhn, Frittiertes Schollenfilet, Hirschgulasch, Lammbraten, Pangasiusfilet, Pangasiusfilet mit Kräuterrahmsoße, Panierter Pangasius, Paprika-Schweinegulasch, Saures Rindfleisch, Spiegelei, Surfleisch

**Nur als Alternative angesagt:** Fleischkrapfln

### Beilage – Top 20

| # | Gericht | gesamt | Anteil | 2024 | 2025 | 2026 | zuletzt |
|---|---|---|---|---|---|---|---|
| 1 | Reis | 105 | 22,3 % | 7 | 54 | 44 | 2026-11-30 |
| 2 | Pommes | 61 | 13,0 % | 3 | 28 | 30 | 2026-11-24 |
| 3 | Spatzlen | 49 | 10,4 % | 6 | 18 | 25 | 2026-12-01 |
| 4 | Püree | 47 | 10,0 % | 2 | 22 | 23 | 2026-11-25 |
| 5 | Ofenkartoffeln | 39 | 8,3 % | 4 | 23 | 12 | 2026-11-26 |
| 6 | Kartoffelsalat | 37 | 7,9 % | 1 | 15 | 21 | 2026-11-17 |
| 7 | Kroketten | 27 | 5,7 % | 2 | 14 | 11 | 2026-11-27 |
| 8 | Kartoffelgratin | 25 | 5,3 % | 1 | 16 | 8 | 2026-12-02 |
| 9 | Plent | 21 | 4,5 % | 1 | 12 | 8 | 2026-11-12 |
| 10 | Röstkartoffeln | 14 | 3,0 % | 2 | 7 | 5 | 2026-06-25 |
| 11 | Salzkartoffeln | 11 | 2,3 % | 1 | 5 | 5 | 2026-09-04 |
| 12 | Kartoffelstampf | 9 | 1,9 % | 2 | 3 | 4 | 2026-09-30 |
| 13 | Wedges | 8 | 1,7 % | 0 | 0 | 8 | 2026-11-18 |
| 14 | Bratkartoffeln | 6 | 1,3 % | 0 | 1 | 5 | 2026-08-06 |
| 15 | Röstinchen | 4 | 0,9 % | 0 | 0 | 4 | 2026-11-20 |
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
| Vorspeise | 3 | 17,0 | 0 % | 2 % | 17 % | 61 % | 0 | 40,2 | < 0,001 | 5 AT |
| Hauptspeise | 2 | 19,0 | 1 % | 4 % | 18 % | 57 % | 0 | 39,8 | < 0,001 | 3 AT |
| Beilage | 1 | 8,0 | 6 % | 30 % | 63 % | 87 % | 18 | 104,9 | < 0,001 | 1 AT |

- **Vorspeise**: Die Küche **vermeidet** Wiederholungen innerhalb von 5 Arbeitstagen (6 gleiche Paare, Zufall 101,1); innerhalb von 10 Arbeitstagen 62 vs 199,0. Erste Wiederholung frühestens nach 3 AT.
- **Hauptspeise**: Die Küche **vermeidet** Wiederholungen innerhalb von 5 Arbeitstagen (15 gleiche Paare, Zufall 99,9); innerhalb von 10 Arbeitstagen 72 vs 196,2. Erste Wiederholung frühestens nach 2 AT.
- **Beilage**: Die Küche wiederholt **seltener** als Zufall innerhalb von 5 Arbeitstagen (141 gleiche Paare, Zufall 263,3); innerhalb von 10 Arbeitstagen 386 vs 517,9. Erste Wiederholung frühestens nach 1 AT.

### Refraktärkurve P(gleiches Gericht im Abstand L)

Basis = Σ p² (globale Anteile, wie in `stats.json`); Saison-Basis = Erwartung für zwei Tage derselben Saison.

| L (AT) | Vorspeise | Hauptspeise | Beilage |
|---|---|---|---|
| 1 | 0,0 % (0/461) | 0,0 % (0/464) | 1,9 % (9/464) |
| 2 | 0,0 % (0/458) | 0,4 % (2/461) | 3,5 % (16/461) |
| 3 | 0,2 % (1/455) | 0,7 % (3/458) | 6,8 % (31/458) |
| 4 | 0,4 % (2/452) | 1,1 % (5/455) | 8,6 % (39/455) |
| 5 | 0,7 % (3/450) | 1,1 % (5/452) | 10,2 % (46/452) |
| 6 | 1,3 % (6/447) | 1,8 % (8/449) | 8,9 % (40/449) |
| 7 | 3,2 % (14/444) | 1,1 % (5/446) | 11,9 % (53/446) |
| 8 | 2,3 % (10/441) | 2,3 % (10/443) | 10,6 % (47/443) |
| 9 | 3,2 % (14/438) | 2,5 % (11/440) | 10,9 % (48/440) |
| 10 | 2,8 % (12/435) | 5,3 % (23/437) | 13,0 % (57/437) |
| 11 | 2,8 % (12/433) | 3,0 % (13/435) | 11,0 % (48/435) |
| 12 | 5,8 % (25/429) | 3,9 % (17/431) | 9,5 % (41/431) |
| 13 | 5,9 % (25/426) | 3,5 % (15/428) | 8,2 % (35/428) |
| 14 | 4,7 % (20/423) | 4,2 % (18/425) | 12,0 % (51/425) |
| 15 | 4,5 % (19/420) | 5,5 % (23/422) | 13,3 % (56/422) |
| 16 | 3,8 % (16/417) | 2,4 % (10/419) | 11,2 % (47/419) |
| 17 | 3,9 % (16/414) | 3,4 % (14/416) | 13,0 % (54/416) |
| 18 | 4,4 % (18/411) | 4,6 % (19/413) | 8,5 % (35/413) |
| 19 | 2,5 % (10/408) | 4,4 % (18/410) | 10,7 % (44/410) |
| 20 | 5,9 % (24/405) | 8,4 % (34/407) | 13,3 % (54/407) |
| 21 | 2,7 % (11/402) | 3,2 % (13/404) | 13,4 % (54/404) |
| 22 | 4,0 % (16/399) | 5,5 % (22/401) | 12,2 % (49/401) |
| 23 | 3,0 % (12/396) | 3,3 % (13/398) | 11,6 % (46/398) |
| 24 | 2,8 % (11/393) | 4,8 % (19/395) | 11,6 % (46/395) |
| 25 | 5,6 % (22/390) | 4,1 % (16/392) | 13,5 % (53/392) |
| 26 | 4,1 % (16/387) | 3,1 % (12/389) | 10,0 % (39/389) |
| 27 | 3,4 % (13/384) | 2,8 % (11/386) | 11,1 % (43/386) |
| 28 | 6,0 % (23/381) | 5,2 % (20/383) | 10,7 % (41/383) |
| 29 | 4,8 % (18/378) | 5,5 % (21/380) | 12,4 % (47/380) |
| 30 | 6,6 % (25/376) | 3,7 % (14/377) | 14,6 % (55/377) |
| Basis Σp² | 4,2 % | 4,1 % | 11,1 % |
| Saison-Basis | 4,4 % | 4,3 % | 11,5 % |

**Auffällige Spitzen (Rate > 1,3 × Saison-Basis, p < 0,05; L=5 ≈ 1 Woche, L=20 ≈ 4 Wochen):**

- Vorspeise: L=30 → 6,6 % vs 4,4 % (25/376, p = 0,029)
- Hauptspeise: L=20 → 8,4 % vs 4,3 % (34/407, p < 0,001)

**Wochenrhythmus** – gleiche Speise bei Abständen L = 10, 15, 20, 25, 30 AT (meist gleicher Wochentag) vs. allen anderen Abständen 10–30 AT:

| Kategorie | L = 5·k | andere L | p |
|---|---|---|---|
| Vorspeise | 5,0 % (102/2026) | 4,0 % (262/6481) | 0,016 |
| Hauptspeise | 5,4 % (110/2035) | 3,9 % (255/6513) | < 0,001 |
| Beilage | 13,5 % (275/2035) | 11,1 % (720/6513) | < 0,001 |

→ Der Wochentag-Effekt (Abschnitt 3) erzeugt einen schwachen Wochenrhythmus; die Refraktärzeit dominiert aber die ersten 1–2 Wochen.

### Abstände je Gericht – Vorspeise (n ≥ 8)

| Gericht | n | Mittel | Median | min | max | Wdh. gleiche Woche |
|---|---|---|---|---|---|---|
| Arrabbiata | 32 | 14,8 | 13,0 | 7 | 25 | 0 |
| Nudel mit Käsesoße | 31 | 14,3 | 14,0 | 5 | 30 | 0 |
| Hirten | 30 | 14,8 | 13,0 | 4 | 45 | 0 |
| Aglio olio | 29 | 16,0 | 14,0 | 6 | 41 | 0 |
| Nudel mit Ragu | 27 | 17,5 | 18,0 | 5 | 48 | 0 |
| Nudel mit Thunfischsoße | 27 | 17,1 | 14,0 | 6 | 41 | 0 |
| Nudel Mammarosa | 25 | 18,7 | 17,0 | 4 | 45 | 0 |
| Schlutzer | 24 | 17,8 | 14,0 | 3 | 41 | 0 |
| Lasagne | 23 | 19,3 | 17,0 | 8 | 48 | 0 |
| Tortellini mit Schinken-Rahm | 20 | 18,2 | 16,0 | 7 | 30 | 0 |
| Amatriciana | 19 | 22,9 | 20,0 | 12 | 71 | 0 |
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
| Hühnerbrust | 33 | 13,9 | 12,5 | 4 | 31 | 0 |
| Champignonschnitzel | 30 | 14,9 | 15,0 | 3 | 34 | 0 |
| Truthahngeschnetzeltes | 29 | 16,6 | 15,5 | 8 | 34 | 0 |
| Truthahnbraten | 26 | 16,7 | 12,0 | 4 | 66 | 0 |
| Truthahnschnitzel | 26 | 17,0 | 13,0 | 2 | 85 | 0 |
| Schweinsschopf | 25 | 19,3 | 16,0 | 4 | 73 | 0 |
| Wienerschnitzel | 24 | 18,3 | 17,0 | 7 | 41 | 0 |
| Schweinsfilet | 23 | 18,5 | 16,0 | 4 | 44 | 0 |
| Schweinsschnitzel | 23 | 19,8 | 15,5 | 2 | 59 | 0 |
| Leberkas | 21 | 23,8 | 21,0 | 13 | 61 | 0 |
| Chilli con carne | 18 | 24,0 | 21,5 | 12 | 44 | 0 |
| Hühnerhaxlen | 18 | 28,7 | 26,0 | 7 | 76 | 0 |
| Schweinskotelett | 17 | 18,7 | 17,5 | 9 | 60 | 0 |
| Hauswurst | 14 | 34,6 | 27,0 | 17 | 87 | 0 |
| Cordon Bleu | 13 | 29,6 | 23,0 | 15 | 62 | 0 |
| Zwiebelrostbraten | 13 | 35,1 | 36,0 | 6 | 61 | 0 |
| Schweinsgulasch | 11 | 40,1 | 31,0 | 17 | 78 | 0 |
| Zigeunerschnitzel | 11 | 42,7 | 35,0 | 14 | 92 | 0 |
| Currywurst | 9 | 43,4 | 39,0 | 20 | 77 | 0 |
| Sparerips | 8 | 26,6 | 23,0 | 16 | 45 | 0 |

### Abstände je Gericht – Beilage

| Gericht | n | Mittel | Median | min | max | Wdh. gleiche Woche |
|---|---|---|---|---|---|---|
| Reis | 105 | 4,5 | 4,0 | 1 | 11 | 14 |
| Pommes | 61 | 7,6 | 6,0 | 1 | 25 | 3 |
| Spatzlen | 49 | 9,7 | 8,0 | 3 | 26 | 0 |
| Püree | 47 | 9,6 | 9,0 | 3 | 20 | 0 |
| Ofenkartoffeln | 39 | 11,6 | 9,0 | 2 | 45 | 1 |
| Kartoffelsalat | 37 | 11,7 | 10,0 | 4 | 32 | 0 |
| Kroketten | 27 | 16,6 | 13,0 | 7 | 31 | 0 |
| Kartoffelgratin | 25 | 17,2 | 12,0 | 3 | 95 | 0 |
| Plent | 21 | 22,2 | 20,5 | 4 | 60 | 0 |
| Röstkartoffeln | 14 | 25,3 | 23,0 | 2 | 47 | 0 |
| Salzkartoffeln | 11 | 42,6 | 22,0 | 5 | 151 | 0 |
| Kartoffelstampf | 9 | 61,5 | 47,0 | 10 | 134 | 0 |
| Wedges | 8 | 28,0 | 25,0 | 7 | 65 | 0 |
| Bratkartoffeln | 6 | 27,0 | 21,5 | 5 | 60 | 0 |

## 3. Wochentage

Servierte Tage je Wochentag (Hauptspeise): Mo 91, Di 96, Mi 97, Do 96, Fr 90. Getestet wurden 310 Kombinationen (Gericht mit n ≥ 5 × Wochentag) mit einem einseitigen Binomialtest; bei so vielen Tests sind einzelne p < 0,05 auch zufällig zu erwarten (Bonferroni-Schwelle ≈ 0,0002).

### Gezielte Hypothesen

| Merkmal | n Tage | Mo | Di | Mi | Do | Fr | häufigster Tag | Anteil (erwartet) | p |
|---|---|---|---|---|---|---|---|---|---|
| Fisch (alle Fischgerichte) | 13 | 0 | 0 | 2 | 0 | 11 | Fr | 85 % (19 %) | < 0,001 |
| Fisch außerhalb Fastenzeit | 3 | 0 | 0 | 0 | 0 | 3 | Fr | 100 % (19 %) | 0,007 |
| Scombri | 3 | 0 | 0 | 1 | 0 | 2 | Fr | 67 % (19 %) | 0,096 |
| Plent | 21 | 0 | 0 | 5 | 6 | 10 | Fr | 48 % (19 %) | 0,003 |
| Leberkas | 21 | 3 | 3 | 6 | 5 | 4 | Mi | 29 % (21 %) | 0,255 |
| Hauswurst | 15 | 0 | 0 | 4 | 4 | 7 | Fr | 47 % (19 %) | 0,014 |

### Auffällige Wochentag-Vorlieben (Lift ≥ 1,5, mind. 3×, p < 0,05)

| Kategorie | Gericht | Tag | an diesem Tag | Anteil | erwartet | Lift | p | Bonferroni |
|---|---|---|---|---|---|---|---|---|
| Beilage | Reis | Mo | 46/105 | 44 % | 19 % | 2,26 | < 0,001 | ✔ |
| Hauptspeise | Schweinskotelett | Mi | 13/17 | 76 % | 21 % | 3,71 | < 0,001 | ✔ |
| Vorspeise | Arrabbiata | Mo | 18/32 | 56 % | 19 % | 2,90 | < 0,001 | ✔ |
| Hauptspeise | Champignonschnitzel | Mo | 17/30 | 57 % | 19 % | 2,93 | < 0,001 | ✔ |
| Vorspeise | Amatriciana | Mo | 11/19 | 58 % | 19 % | 2,98 | < 0,001 |  |
| Vorspeise | Spinatspatzlen | Di | 10/16 | 62 % | 20 % | 3,05 | < 0,001 |  |
| Hauptspeise | Schweinsschnitzel | Mo | 12/23 | 52 % | 19 % | 2,69 | < 0,001 |  |
| Vorspeise | Nudel mit Lachs | Fr | 7/10 | 70 % | 19 % | 3,61 | < 0,001 |  |
| Beilage | Wedges | Mi | 6/8 | 75 % | 21 % | 3,63 | 0,001 |  |
| Beilage | Salzkartoffeln | Fr | 7/11 | 64 % | 19 % | 3,32 | 0,002 |  |
| Hauptspeise | Truthahnbraten | Di | 12/26 | 46 % | 20 % | 2,26 | 0,003 |  |
| Beilage | Plent | Fr | 10/21 | 48 % | 19 % | 2,49 | 0,003 |  |
| Vorspeise | Tortellini mit Schinken-Rahm | Di | 10/20 | 50 % | 20 % | 2,44 | 0,003 |  |
| Hauptspeise | Ossobuchi | Do | 5/7 | 71 % | 20 % | 3,50 | 0,005 |  |
| Hauptspeise | Schweinsschnitzel mit Kräuterrahmsoße | Mo | 4/5 | 80 % | 19 % | 4,13 | 0,006 |  |
| Beilage | Spatzlen | Do | 18/49 | 37 % | 20 % | 1,80 | 0,006 |  |
| Hauptspeise | Truthahngeschnetzeltes | Di | 12/29 | 41 % | 20 % | 2,03 | 0,008 |  |
| Hauptspeise | Sparerips | Fr | 5/8 | 62 % | 19 % | 3,26 | 0,009 |  |
| Hauptspeise | Hühnerbrust | Di | 13/33 | 39 % | 20 % | 1,93 | 0,010 |  |
| Vorspeise | Lasagne | Di | 10/23 | 43 % | 20 % | 2,12 | 0,011 |  |
| Vorspeise | Nudel mit Ragu | Do | 11/27 | 41 % | 20 % | 2,03 | 0,011 |  |
| Vorspeise | Nudel Mammarosa | Mo | 10/25 | 40 % | 19 % | 2,06 | 0,014 |  |
| Beilage | Püree | Di | 16/47 | 34 % | 20 % | 1,67 | 0,021 |  |
| Hauptspeise | Currywurst | Di | 5/9 | 56 % | 20 % | 2,72 | 0,021 |  |
| Hauptspeise | Schweinsschopf | Mi | 10/25 | 40 % | 21 % | 1,94 | 0,021 |  |

### Gerichte, die an einem Wochentag (fast) nie kommen (n ≥ 10, p < 0,05)

| Kategorie | Gericht | Tag | an diesem Tag | erwartet | p |
|---|---|---|---|---|---|
| Beilage | Plent | Di | 0/21 | 4,3 | 0,008 |
| Hauptspeise | Champignonschnitzel | Mi | 1/30 | 6,2 | 0,009 |
| Beilage | Plent | Mo | 0/21 | 4,1 | 0,011 |
| Vorspeise | Amatriciana | Mi | 0/19 | 3,9 | 0,012 |
| Vorspeise | Tortellini mit Schinken-Rahm | Mo | 0/20 | 3,9 | 0,013 |
| Hauptspeise | Champignonschnitzel | Fr | 1/30 | 5,7 | 0,014 |
| Hauptspeise | Schweinskotelett | Di | 0/17 | 3,5 | 0,021 |
| Beilage | Kroketten | Mo | 1/27 | 5,2 | 0,022 |
| Vorspeise | Nudel mit Pesto | Mo | 0/17 | 3,3 | 0,026 |
| Hauptspeise | Schweinskotelett | Mo | 0/17 | 3,3 | 0,026 |
| Vorspeise | Arrabbiata | Mi | 2/32 | 6,6 | 0,026 |
| Hauptspeise | Schweinskotelett | Fr | 0/17 | 3,3 | 0,027 |
| Hauptspeise | Truthahnbraten | Fr | 1/26 | 5,0 | 0,028 |
| Vorspeise | Spinatspatzlen | Mo | 0/16 | 3,1 | 0,032 |
| Vorspeise | Nudel Mammarosa | Fr | 1/25 | 4,9 | 0,032 |

### Vorspeise: Anzahl je Wochentag (Top 12)

| Gericht | Mo | Di | Mi | Do | Fr | max. Lift |
|---|---|---|---|---|---|---|
| Arrabbiata | 18 | 4 | 2 | 5 | 3 | 2,90 |
| Nudel mit Käsesoße | 8 | 4 | 9 | 2 | 8 | 1,40 |
| Hirten | 6 | 7 | 10 | 5 | 2 | 1,61 |
| Aglio olio | 8 | 3 | 5 | 7 | 6 | 1,42 |
| Nudel mit Ragu | 5 | 4 | 4 | 11 | 3 | 2,03 |
| Nudel mit Thunfischsoße | 7 | 4 | 5 | 4 | 7 | 1,34 |
| Nudel Mammarosa | 10 | 3 | 2 | 9 | 1 | 2,06 |
| Schlutzer | 3 | 7 | 6 | 5 | 3 | 1,43 |
| Lasagne | 2 | 10 | 3 | 7 | 1 | 2,12 |
| Tortellini mit Schinken-Rahm | 0 | 10 | 1 | 3 | 6 | 2,44 |
| Amatriciana | 11 | 1 | 0 | 6 | 1 | 2,98 |
| Nudel mit Pesto | 0 | 3 | 7 | 3 | 4 | 1,99 |

### Hauptspeise: Anzahl je Wochentag (Top 12)

| Gericht | Mo | Di | Mi | Do | Fr | max. Lift |
|---|---|---|---|---|---|---|
| Hühnerbrust | 3 | 13 | 4 | 10 | 3 | 1,93 |
| Champignonschnitzel | 17 | 8 | 1 | 3 | 1 | 2,93 |
| Truthahngeschnetzeltes | 5 | 12 | 4 | 5 | 3 | 2,03 |
| Truthahnbraten | 5 | 12 | 5 | 3 | 1 | 2,26 |
| Truthahnschnitzel | 8 | 3 | 2 | 6 | 7 | 1,59 |
| Schweinsschopf | 4 | 5 | 10 | 3 | 3 | 1,94 |
| Wienerschnitzel | 5 | 3 | 7 | 7 | 2 | 1,43 |
| Schweinsfilet | 5 | 2 | 3 | 6 | 7 | 1,59 |
| Schweinsschnitzel | 12 | 4 | 3 | 1 | 3 | 2,69 |
| Leberkas | 3 | 3 | 6 | 5 | 4 | 1,38 |
| Chilli con carne | 3 | 3 | 5 | 4 | 3 | 1,35 |
| Hühnerhaxlen | 1 | 5 | 2 | 6 | 4 | 1,63 |

### Beilage: Anzahl je Wochentag (Top 12)

| Gericht | Mo | Di | Mi | Do | Fr | max. Lift |
|---|---|---|---|---|---|---|
| Reis | 46 | 21 | 14 | 10 | 14 | 2,26 |
| Pommes | 7 | 17 | 13 | 11 | 13 | 1,36 |
| Spatzlen | 7 | 9 | 9 | 18 | 6 | 1,80 |
| Püree | 5 | 16 | 13 | 8 | 5 | 1,67 |
| Ofenkartoffeln | 13 | 8 | 4 | 9 | 5 | 1,72 |
| Kartoffelsalat | 5 | 4 | 12 | 9 | 7 | 1,57 |
| Kroketten | 1 | 7 | 4 | 5 | 10 | 1,93 |
| Kartoffelgratin | 2 | 5 | 8 | 8 | 2 | 1,57 |
| Plent | 0 | 0 | 5 | 6 | 10 | 2,49 |
| Röstkartoffeln | 2 | 0 | 3 | 5 | 4 | 1,75 |
| Salzkartoffeln | 0 | 1 | 0 | 3 | 7 | 3,32 |
| Kartoffelstampf | 2 | 4 | 3 | 0 | 0 | 2,18 |

## 4. Kombinationen

### Beilage | Hauptspeise (Hauptspeisen mit n ≥ 3)

Wer die Hauptspeise kennt (bzw. richtig schätzt), sollte die dazu typische Beilage tippen: Treffer 49 % (Leave-one-out) statt 22 % mit der global häufigsten Beilage (Reis).

| Hauptspeise | n | Beilage 1 | Beilage 2 | Beilage 3 |
|---|---|---|---|---|
| Hühnerbrust | 33 | Kroketten 33 % (11) | Spatzlen 24 % (8) | Kartoffelgratin 12 % (4) |
| Champignonschnitzel | 30 | Reis 77 % (23) | Kartoffelgratin 17 % (5) | Püree 3 % (1) |
| Truthahngeschnetzeltes | 29 | Püree 45 % (13) | Reis 31 % (9) | Spatzlen 21 % (6) |
| Truthahnbraten | 26 | Püree 31 % (8) | Reis 19 % (5) | Spatzlen 19 % (5) |
| Truthahnschnitzel | 26 | Ofenkartoffeln 42 % (11) | Pommes 38 % (10) | Kroketten 8 % (2) |
| Schweinsschopf | 25 | Pommes 24 % (6) | Reis 16 % (4) | Wedges 16 % (4) |
| Wienerschnitzel | 24 | Kartoffelsalat 83 % (20) | Pommes 17 % (4) |  |
| Schweinsfilet | 23 | Kroketten 30 % (7) | Spatzlen 30 % (7) | Reis 22 % (5) |
| Schweinsschnitzel | 23 | Ofenkartoffeln 35 % (8) | Reis 26 % (6) | Pommes 9 % (2) |
| Leberkas | 21 | Röstkartoffeln 57 % (12) | Pommes 43 % (9) |  |
| Chilli con carne | 18 | Reis 100 % (18) |  |  |
| Hühnerhaxlen | 18 | Pommes 67 % (12) | Ofenkartoffeln 28 % (5) | Wedges 6 % (1) |
| Schweinskotelett | 17 | Kartoffelgratin 35 % (6) | Spatzlen 24 % (4) | Ofenkartoffeln 18 % (3) |
| Hauswurst | 14 | Plent 100 % (14) |  |  |
| Cordon Bleu | 13 | Kartoffelsalat 100 % (13) |  |  |
| Zwiebelrostbraten | 13 | Reis 54 % (7) | Püree 38 % (5) | Kroketten 8 % (1) |
| Schweinsgulasch | 11 | Püree 36 % (4) | Reis 36 % (4) | Spatzlen 18 % (2) |
| Zigeunerschnitzel | 11 | Reis 45 % (5) | Spatzlen 36 % (4) | Kartoffelstampf 9 % (1) |
| Currywurst | 9 | Pommes 100 % (9) |  |  |
| Sparerips | 8 | Pommes 62 % (5) | Röstinchen 25 % (2) | Wedges 12 % (1) |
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
| V–H | 1,656 | 1,622 | 0,159 |
| H–B | 2,076 | 0,817 | 0,003 |
| V–B | 0,912 | 0,886 | 0,209 |

| Vorspeise | Hauptspeise | zusammen | n(V) | n(H) | Lift | p |
|---|---|---|---|---|---|---|
| Gnocchi mit Tomatensoße | Zwiebelrostbraten | 3 | 16 | 13 | 6,75 | 0,009 |
| Lasagne | Truthahngeschnetzeltes | 5 | 22 | 29 | 3,67 | 0,010 |
| Nudel mit Thunfischsoße | Sparerips | 3 | 27 | 8 | 6,50 | 0,011 |
| Carbonara | Schweinsfilet | 3 | 10 | 23 | 6,10 | 0,011 |
| Arrabbiata | Champignonschnitzel | 6 | 32 | 30 | 2,92 | 0,015 |
| Nudel mit Lachs | Truthahnschnitzel | 3 | 10 | 26 | 5,40 | 0,015 |
| Nudel mit Thunfischsoße | Chilli con carne | 4 | 27 | 18 | 3,85 | 0,019 |
| Tortellini mit Schinken-Rahm | Schweinsschopf | 4 | 20 | 25 | 3,74 | 0,020 |
| Spinatspatzlen | Chilli con carne | 3 | 16 | 18 | 4,88 | 0,022 |
| Spinatspatzlen | Hühnerhaxlen | 3 | 16 | 18 | 4,88 | 0,022 |
| Tortellini mit Schinken-Rahm | Hühnerbrust | 4 | 20 | 33 | 2,84 | 0,048 |
| Hirten | Hühnerbrust | 5 | 30 | 33 | 2,36 | 0,057 |
| Nudel mit Ragu | Truthahnbraten | 4 | 27 | 26 | 2,67 | 0,060 |
| Nudel mit Käsesoße | Wienerschnitzel | 4 | 31 | 23 | 2,63 | 0,064 |
| Amatriciana | Schweinsschnitzel | 3 | 19 | 23 | 3,21 | 0,064 |
| Arrabbiata | Schweinsfilet | 4 | 32 | 23 | 2,54 | 0,070 |
| Hirten | Schweinskotelett | 3 | 30 | 17 | 2,75 | 0,094 |
| Aglio olio | Champignonschnitzel | 4 | 29 | 30 | 2,15 | 0,112 |
| Lasagne | Truthahnschnitzel | 3 | 22 | 26 | 2,45 | 0,120 |
| Nudel mit Thunfischsoße | Schweinsschnitzel | 3 | 27 | 23 | 2,26 | 0,145 |
| Nudel mit Ragu | Wienerschnitzel | 3 | 27 | 23 | 2,26 | 0,145 |
| Arrabbiata | Leberkas | 3 | 32 | 20 | 2,19 | 0,155 |
| Nudel mit Käsesoße | Schweinsschnitzel | 3 | 31 | 23 | 1,97 | 0,194 |
| Hirten | Truthahnbraten | 3 | 30 | 26 | 1,80 | 0,231 |
| Hirten | Truthahnschnitzel | 3 | 30 | 26 | 1,80 | 0,231 |

## 5. Saisonalität

### Fastenzeit (Aschermittwoch – Ostersonntag)

Fastenzeiten in den Daten: 2025: 05.03.–20.04., 2026: 18.02.–05.04.. Fisch = jede Hauptspeise, die als Fisch gilt (inkl. Scombri).

**Hauptspeise** (Fastentage n=64, sonst n=406; Gerichte mit ≥ 2 Fastentagen):

| Gericht | Fastenzeit | sonst | Lift | p |
|---|---|---|---|---|
| Scombri | 4,7 % (3) | 0,0 % (0) | nur Fastenzeit | 0,003 |
| Fisch | 15,6 % (10) | 0,7 % (3) | 21,15 | < 0,001 |
| Truthahnbraten | 9,4 % (6) | 4,9 % (20) | 1,90 | 0,133 |
| Currywurst | 3,1 % (2) | 1,7 % (7) | 1,81 | 0,352 |
| Zigeunerschnitzel | 3,1 % (2) | 2,2 % (9) | 1,41 | 0,454 |
| Schweinskotelett | 4,7 % (3) | 3,4 % (14) | 1,36 | 0,414 |
| Schweinsfilet | 6,2 % (4) | 4,7 % (19) | 1,34 | 0,384 |
| Chilli con carne | 4,7 % (3) | 3,7 % (15) | 1,27 | 0,452 |
| Zwiebelrostbraten | 3,1 % (2) | 2,7 % (11) | 1,15 | 0,545 |
| Champignonschnitzel | 6,2 % (4) | 6,4 % (26) | 0,98 | 0,598 |
| Wienerschnitzel | 4,7 % (3) | 5,2 % (21) | 0,91 | 0,653 |
| Truthahnschnitzel | 4,7 % (3) | 5,7 % (23) | 0,83 | 0,707 |

**Vorspeise** (Fastentage n=64, sonst n=405; Gerichte mit ≥ 2 Fastentagen):

| Gericht | Fastenzeit | sonst | Lift | p |
|---|---|---|---|---|
| Amatriciana | 6,2 % (4) | 3,7 % (15) | 1,69 | 0,255 |
| Nudel mit Lachs | 3,1 % (2) | 2,0 % (8) | 1,58 | 0,405 |
| Spinatspatzlen | 4,7 % (3) | 3,2 % (13) | 1,46 | 0,376 |
| Nudel mit Ragu | 7,8 % (5) | 5,4 % (22) | 1,44 | 0,305 |
| Spinatcannelloni | 3,1 % (2) | 2,2 % (9) | 1,41 | 0,455 |
| Schlutzer | 6,2 % (4) | 4,9 % (20) | 1,27 | 0,418 |
| Pizzastrudel | 3,1 % (2) | 2,5 % (10) | 1,27 | 0,502 |
| Nudel mit Käsesoße | 7,8 % (5) | 6,4 % (26) | 1,22 | 0,419 |
| Aglio olio | 6,2 % (4) | 6,2 % (25) | 1,01 | 0,572 |
| Lasagne | 4,7 % (3) | 4,9 % (20) | 0,95 | 0,625 |
| Arrabbiata | 6,2 % (4) | 6,9 % (28) | 0,90 | 0,652 |
| Gnocchi mit Tomatensoße | 3,1 % (2) | 3,5 % (14) | 0,90 | 0,663 |

**Beilage** (Fastentage n=64, sonst n=406; Gerichte mit ≥ 2 Fastentagen):

| Gericht | Fastenzeit | sonst | Lift | p |
|---|---|---|---|---|
| Salzkartoffeln | 4,7 % (3) | 2,0 % (8) | 2,38 | 0,180 |
| Kartoffelgratin | 9,4 % (6) | 4,7 % (19) | 2,00 | 0,115 |
| Plent | 7,8 % (5) | 3,9 % (16) | 1,98 | 0,148 |
| Röstkartoffeln | 4,7 % (3) | 2,7 % (11) | 1,73 | 0,296 |
| Kartoffelsalat | 10,9 % (7) | 7,4 % (30) | 1,48 | 0,232 |
| Püree | 12,5 % (8) | 9,6 % (39) | 1,30 | 0,306 |
| Kroketten | 6,2 % (4) | 5,7 % (23) | 1,10 | 0,511 |
| Reis | 20,3 % (13) | 22,7 % (92) | 0,90 | 0,686 |
| Spatzlen | 9,4 % (6) | 10,6 % (43) | 0,89 | 0,673 |
| Pommes | 7,8 % (5) | 13,8 % (56) | 0,57 | 0,931 |
| Ofenkartoffeln | 3,1 % (2) | 9,1 % (37) | 0,34 | 0,976 |

### Sommer (Jun–Aug) vs Winter (Dez–Feb)

**Vorspeise** (Sommertage n=106, Wintertage n=100):

| Gericht | Sommer | Winter | p (zweiseitig) |
|---|---|---|---|
| Nudel mit Pesto | 5,7 % (6) | 2,0 % (2) | 0,329 |
| Hirten | 8,5 % (9) | 5,0 % (5) | 0,491 |
| Lasagne | 4,7 % (5) | 2,0 % (2) | 0,502 |
| Tortellini mit Schinken-Rahm | 4,7 % (5) | 2,0 % (2) | 0,502 |
| Gnocchi mit Tomatensoße | 3,8 % (4) | 2,0 % (2) | 0,743 |
| Aglio olio | 6,6 % (7) | 5,0 % (5) | 0,854 |
| Arrabbiata | 7,5 % (8) | 9,0 % (9) | 0,903 |
| Fleischcannelloni | 0,0 % (0) | 2,0 % (2) | 0,471 |
| Pizzastrudel | 1,9 % (2) | 4,0 % (4) | 0,634 |
| Spinatspatzlen | 2,8 % (3) | 5,0 % (5) | 0,664 |
| Nudel mit Thunfischsoße | 5,7 % (6) | 8,0 % (8) | 0,706 |
| Käseknödel | 0,9 % (1) | 4,0 % (4) | 0,340 |

Signifikant (p < 0,05): _keine_

**Hauptspeise** (Sommertage n=106, Wintertage n=100):

| Gericht | Sommer | Winter | p (zweiseitig) |
|---|---|---|---|
| Truthahnschnitzel | 10,4 % (11) | 5,0 % (5) | 0,256 |
| Schweinsschnitzel | 8,5 % (9) | 5,0 % (5) | 0,491 |
| Rindsschnitzel | 2,8 % (3) | 0,0 % (0) | 0,272 |
| Schweinsschnitzel mit Kräuterrahmsoße | 1,9 % (2) | 0,0 % (0) | 0,530 |
| Vitello tonnato | 1,9 % (2) | 0,0 % (0) | 0,530 |
| Cordon Bleu | 3,8 % (4) | 2,0 % (2) | 0,743 |
| Hühnerbrust | 5,7 % (6) | 7,0 % (7) | 0,915 |
| Schweinsschopf | 5,7 % (6) | 7,0 % (7) | 0,915 |
| Gekochtes Rindfleisch | 0,0 % (0) | 2,0 % (2) | 0,471 |
| Hackbraten | 0,0 % (0) | 2,0 % (2) | 0,471 |
| Zigeunerschnitzel | 1,9 % (2) | 4,0 % (4) | 0,634 |
| Truthahngeschnetzeltes | 4,7 % (5) | 9,0 % (9) | 0,363 |

Signifikant (p < 0,05): _keine_

**Beilage** (Sommertage n=106, Wintertage n=100):

| Gericht | Sommer | Winter | p (zweiseitig) |
|---|---|---|---|
| Ofenkartoffeln | 12,3 % (13) | 6,0 % (6) | 0,210 |
| Pommes | 17,0 % (18) | 13,0 % (13) | 0,579 |
| Kartoffelsalat | 9,4 % (10) | 7,0 % (7) | 0,718 |
| Bratkartoffeln | 2,8 % (3) | 1,0 % (1) | 0,669 |
| Röstinchen | 0,9 % (1) | 0,0 % (0) | 1,000 |
| Röstkartoffeln | 3,8 % (4) | 3,0 % (3) | 1,000 |
| Gulasch | 0,9 % (1) | 2,0 % (2) | 0,956 |
| Plent | 2,8 % (3) | 5,0 % (5) | 0,664 |
| Kartoffelgratin | 3,8 % (4) | 6,0 % (6) | 0,683 |
| Spatzlen | 8,5 % (9) | 11,0 % (11) | 0,723 |
| Salzkartoffeln | 0,0 % (0) | 3,0 % (3) | 0,229 |
| Kartoffelstampf | 0,9 % (1) | 4,0 % (4) | 0,340 |

Signifikant (p < 0,05): _keine_

### Monate (Anteil der servierten Tage, Top 10)

**Vorspeise** (Tage je Monat: Jan 30, Feb 40, Mär 42, Apr 34, Mai 39, Jun 39, Jul 45, Aug 22, Sep 43, Okt 49, Nov 56, Dez 30)

| Gericht | Jan | Feb | Mär | Apr | Mai | Jun | Jul | Aug | Sep | Okt | Nov | Dez |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Arrabbiata | 10 | 8 | 5 | 6 | 5 | 8 | 7 | 9 | 7 | 4 | 7 | 10 |
| Nudel mit Käsesoße | 7 | 8 | 7 | 3 | 10 | 10 | 4 | 5 | 7 | 10 | 4 | 3 |
| Hirten | · | 8 | 7 | 3 | 8 | 8 | 7 | 14 | 9 | 6 | 4 | 7 |
| Aglio olio | 10 | · | 7 | 6 | 5 | 5 | 4 | 14 | 5 | 8 | 7 | 7 |
| Nudel mit Ragu | 7 | 8 | 5 | 9 | 5 | 3 | 9 | · | 7 | 6 | 5 | 3 |
| Nudel mit Thunfischsoße | 7 | 10 | 2 | 6 | 5 | 5 | 4 | 9 | 2 | 8 | 5 | 7 |
| Nudel Mammarosa | 3 | 5 | 5 | 3 | 3 | 8 | 4 | 5 | 7 | 4 | 7 | 10 |
| Schlutzer | 7 | 2 | 7 | 3 | 8 | 3 | 9 | 5 | 5 | 6 | 2 | 7 |
| Lasagne | 3 | · | 5 | 6 | 8 | 5 | 7 | · | 5 | 8 | 5 | 3 |
| Tortellini mit Schinken-Rahm | 3 | 2 | 2 | 6 | 10 | 5 | 4 | 5 | 2 | 6 | 4 | · |

**Hauptspeise** (Tage je Monat: Jan 30, Feb 40, Mär 42, Apr 34, Mai 39, Jun 39, Jul 45, Aug 22, Sep 44, Okt 49, Nov 56, Dez 30)

| Gericht | Jan | Feb | Mär | Apr | Mai | Jun | Jul | Aug | Sep | Okt | Nov | Dez |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hühnerbrust | 10 | 5 | 10 | 3 | 10 | 8 | 7 | · | 9 | 6 | 7 | 7 |
| Champignonschnitzel | 3 | 8 | 5 | 9 | 8 | 5 | 4 | 9 | 7 | 8 | 4 | 10 |
| Truthahngeschnetzeltes | 7 | 8 | 5 | 3 | 10 | 5 | 4 | 5 | 5 | 6 | 5 | 13 |
| Truthahnbraten | · | 5 | 10 | 9 | · | · | 4 | 14 | 7 | 6 | 9 | 3 |
| Truthahnschnitzel | 7 | 2 | 5 | 3 | 8 | 18 | 7 | 5 | 5 | 2 | 2 | 7 |
| Schweinsschopf | 7 | 8 | 2 | 6 | 3 | · | 9 | 9 | 5 | 6 | 5 | 7 |
| Wienerschnitzel | · | 10 | 2 | 3 | 5 | 3 | 9 | 5 | 9 | 6 | 4 | 3 |
| Schweinsfilet | 3 | 5 | 5 | 9 | 8 | 3 | 4 | · | 5 | 4 | 7 | 3 |
| Schweinsschnitzel | 3 | 5 | 2 | 3 | 3 | 8 | 9 | 9 | 2 | 4 | 5 | 7 |
| Leberkas | 7 | · | 2 | 6 | 5 | 5 | 4 | 5 | 5 | 6 | 5 | 3 |

**Beilage** (Tage je Monat: Jan 30, Feb 40, Mär 42, Apr 34, Mai 39, Jun 39, Jul 45, Aug 22, Sep 44, Okt 49, Nov 56, Dez 30)

| Gericht | Jan | Feb | Mär | Apr | Mai | Jun | Jul | Aug | Sep | Okt | Nov | Dez |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reis | 23 | 22 | 24 | 21 | 18 | 18 | 24 | 27 | 20 | 27 | 21 | 23 |
| Pommes | 13 | 12 | 10 | 12 | 13 | 15 | 18 | 18 | 11 | 16 | 7 | 13 |
| Spatzlen | 10 | 8 | 10 | 12 | 13 | 5 | 9 | 14 | 11 | 10 | 11 | 17 |
| Püree | 10 | 12 | 12 | 12 | 18 | 8 | 7 | 14 | 7 | 8 | 11 | 3 |
| Ofenkartoffeln | 3 | 8 | 2 | 6 | 5 | 13 | 13 | 9 | 14 | 8 | 9 | 7 |
| Kartoffelsalat | 3 | 10 | 5 | 9 | 8 | 13 | 9 | 5 | 9 | 8 | 7 | 7 |
| Kroketten | 7 | 8 | 7 | 6 | 3 | 8 | 2 | 5 | 7 | 6 | 9 | · |
| Kartoffelgratin | 3 | 8 | 10 | 6 | 8 | 5 | 4 | · | 2 | 4 | 5 | 7 |
| Plent | 7 | 2 | 7 | 6 | 3 | 3 | 4 | · | 5 | 4 | 5 | 7 |
| Röstkartoffeln | 3 | 2 | 2 | 6 | 3 | 8 | 2 | · | 2 | 2 | 2 | 3 |

### Weihnachtszeit (1.–23. Dezember)

- **Vorspeise** (Dezembertage n=30): Fleischcannelloni 2× (7 % vs 0 % sonst, p = 0,012); Pizzastrudel 2× (7 % vs 2 % sonst, p = 0,177); Nudel Mammarosa 3× (10 % vs 5 % sonst, p = 0,213); Arrabbiata 3× (10 % vs 7 % sonst, p = 0,336)
- **Hauptspeise** (Dezembertage n=30): Zwiebelrostbraten 2× (7 % vs 2 % sonst, p = 0,200); Hauswurst 2× (7 % vs 3 % sonst, p = 0,224); Truthahngeschnetzeltes 4× (13 % vs 6 % sonst, p = 0,111); Hühnerhaxlen 2× (7 % vs 4 % sonst, p = 0,321); Champignonschnitzel 3× (10 % vs 6 % sonst, p = 0,299)
- **Beilage** (Dezembertage n=30): Kartoffelstampf 2× (7 % vs 2 % sonst, p = 0,109); Spatzlen 5× (17 % vs 10 % sonst, p = 0,201); Plent 2× (7 % vs 4 % sonst, p = 0,391)
- Letztes Menü vor Weihnachten 2024 (19.12.): Lasagne / Truthahngeschnetzeltes / Spatzlen
- Letztes Menü vor Weihnachten 2025 (19.12.): Nudel Mammarosa / Cordon Bleu / Kartoffelsalat
- Letztes Menü vor Weihnachten 2026 (02.12.): Pizzastrudel / Schweinsschnitzel / Kartoffelgratin

## 6. Trends (2026 vs. 2024, 2025)

- **Vorspeise neu 2026** (12): Gnocchi mit Gorgonzolasoße (2×), Spinatknödel mit Käsesoße (2×), Gnocchi mit Kräutersauce (1×), Gnocchi mit Lachs (1×), Käse-Sofficini mit Tomantensoße (1×), Nudel mit Schinken-Rahm (1×), Pilzrisotto (1×), Spargelrisotto (1×), Speck-Zwiebel-Kuchen (1×), Spinatravioli mit Schinken-Rahm (1×), Tomatenrisotto (1×), Truthahn-Gemüse-Risotto (1×)
- **Vorspeise verschwunden 2026** (24): Fleischcannelloni (3×), Ravioli mit Parmesan-Butter (3×), Tomatenrisotto mit Mozzarella (3×), Gulaschsuppe (2×), Nudelsalat (2×), Omelett mit Schinken und Käse (2×), Plentauflauf (2×), Ravioli (2×), Fleischsuppe (1×), Gemüselasagne (1×), Gnocchi (1×), Gnocchi mit Ragu (1×), Kürbisrisotto (1×), Nudel mit Lachs und Tomantensoße (1×), Nudel mit Tomatensoße (1×), Nudel mit Tomatensoße und Schinken (1×), Putanesca (1×), Ravioli mit Käsesoße (1×), Ravioli mit Tomantensoße (1×), Reissalat (1×), Schlutzer Schinken-Rahm (1×), Schupfnudel mit Lachs (1×), Schüttelbrot-Risotto mit Speckstreifen (1×), Spinatknödel mit Gorgonzolasoße (1×)
- **Hauptspeise neu 2026** (14): Vitello tonnato (3×), Forelle (2×), Frittiertes Pangasiusfilet (2×), Hamburger (2×), Kalbsgulasch (2×), Schweinsfilet mit Pfeffersoße (2×), 1/2 Brathuhn (1×), Fleischkrapfln (1×), Hirschgulasch (1×), Lammbraten (1×), Pangasiusfilet mit Kräuterrahmsoße (1×), Panierter Pangasius (1×), Spiegelei (1×), Surfleisch (1×)
- **Hauptspeise verschwunden 2026** (7): Pizzaiolaschnitzel (5×), Knödel (3×), Rotbarschfilet (2×), Frittiertes Schollenfilet (1×), Pangasiusfilet (1×), Paprika-Schweinegulasch (1×), Saures Rindfleisch (1×)
- **Beilage neu 2026** (4): Wedges (8×), Röstinchen (4×), Kartoffel-Käse-Kroketten (1×), Knödel (1×)
- **Beilage verschwunden 2026** (3): Gulasch (3×), Safranreis (1×), Zucchini (1×)

**Aufsteiger / Absteiger** (Anteil 2025 → 2026, Gerichte mit n ≥ 5):

| Kategorie | Gericht |  | 2025 | 2026 |
|---|---|---|---|---|
| Vorspeise | Tortellini mit Schinken-Rahm | ↑ | 3,6 % | 5,6 % |
| Vorspeise | Gnocchi mit Tomatensoße | ↑ | 2,7 % | 4,6 % |
| Vorspeise | Lasagne | ↑ | 4,1 % | 5,6 % |
| Vorspeise | Hirten | ↑ | 5,9 % | 6,9 % |
| Vorspeise | Nudel mit Pesto | ↑ | 3,2 % | 4,2 % |
| Vorspeise | Spinatspatzlen | ↓ | 4,5 % | 2,3 % |
| Vorspeise | Nudel mit Ragu | ↓ | 6,4 % | 4,6 % |
| Vorspeise | Nudel mit Thunfischsoße | ↓ | 6,4 % | 5,1 % |
| Vorspeise | Amatriciana | ↓ | 4,5 % | 3,7 % |
| Vorspeise | Aglio olio | ↓ | 6,8 % | 6,0 % |
| Hauptspeise | Sparerips | ↑ | 0,5 % | 2,8 % |
| Hauptspeise | Cordon Bleu | ↑ | 2,3 % | 3,7 % |
| Hauptspeise | Currywurst | ↑ | 1,4 % | 2,8 % |
| Hauptspeise | Rindsschnitzel | ↑ | 0,5 % | 1,9 % |
| Hauptspeise | Hühnerhaxlen | ↑ | 3,2 % | 4,2 % |
| Hauptspeise | Schweinskotelett | ↓ | 5,4 % | 1,4 % |
| Hauptspeise | Truthahnschnitzel | ↓ | 7,2 % | 3,7 % |
| Hauptspeise | Pizzaiolaschnitzel | ↓ | 1,8 % | 0,0 % |
| Hauptspeise | Schweinsschnitzel | ↓ | 5,9 % | 4,2 % |
| Hauptspeise | Champignonschnitzel | ↓ | 7,2 % | 5,6 % |
| Beilage | Wedges | ↑ | 0,0 % | 3,7 % |
| Beilage | Spatzlen | ↑ | 8,1 % | 11,6 % |
| Beilage | Kartoffelsalat | ↑ | 6,8 % | 9,7 % |
| Beilage | Bratkartoffeln | ↑ | 0,5 % | 2,3 % |
| Beilage | Pommes | ↑ | 12,7 % | 13,9 % |
| Beilage | Ofenkartoffeln | ↓ | 10,4 % | 5,6 % |
| Beilage | Reis | ↓ | 24,4 % | 20,4 % |
| Beilage | Kartoffelgratin | ↓ | 7,2 % | 3,7 % |
| Beilage | Plent | ↓ | 5,4 % | 3,7 % |
| Beilage | Kroketten | ↓ | 6,3 % | 5,1 % |

### Gewichtung nach Aktualität

Mittlerer Log-Loss einer reinen Häufigkeitsprognose für jeden Tag 2026 (nur Vergangenheit, Gewicht 0,5^(Alter/Halbwertszeit), Glättung 0,5; kleiner = besser). Zeigt, ob jüngere Menüs mehr zählen sollten (Refraktärzeit und Wochentag sind hier bewusst nicht enthalten).

| Kategorie | 30 T | 60 T | 90 T | 180 T | 365 T | ∞ (ungewichtet) |
|---|---|---|---|---|---|---|
| Vorspeise | 3,779 | 3,630 | 3,572 | 3,528 | 3,523 | 3,540 |
| Hauptspeise | 3,758 | 3,668 | 3,636 | 3,616 | 3,621 | 3,642 |
| Beilage | 2,643 | 2,582 | 2,565 | 2,561 | 2,570 | 2,590 |

Aktualitätsgewichtung: beste Halbwertszeit (Log-Loss, Tage) – Vorspeise 365, Hauptspeise 180, Beilage 180.

### Anteile je Jahr (Top-Gerichte)

**Vorspeise**

| Gericht | 2024 | 2025 | 2026 |
|---|---|---|---|
| Arrabbiata | 6,1 % | 7,3 % | 6,5 % |
| Nudel mit Käsesoße | 3,0 % | 6,8 % | 6,9 % |
| Hirten | 6,1 % | 5,9 % | 6,9 % |
| Aglio olio | 3,0 % | 6,8 % | 6,0 % |
| Nudel mit Ragu | 9,1 % | 6,4 % | 4,6 % |
| Nudel mit Thunfischsoße | 6,1 % | 6,4 % | 5,1 % |
| Nudel Mammarosa | 6,1 % | 5,0 % | 5,6 % |
| Schlutzer | 3,0 % | 5,5 % | 5,1 % |
| Lasagne | 6,1 % | 4,1 % | 5,6 % |
| Tortellini mit Schinken-Rahm | 0,0 % | 3,6 % | 5,6 % |
| Amatriciana | 3,0 % | 4,5 % | 3,7 % |
| Nudel mit Pesto | 3,0 % | 3,2 % | 4,2 % |
| Gnocchi mit Tomatensoße | 0,0 % | 2,7 % | 4,6 % |
| Spinatspatzlen | 3,0 % | 4,5 % | 2,3 % |
| Pizzastrudel | 3,0 % | 2,3 % | 2,8 % |

**Hauptspeise**

| Gericht | 2024 | 2025 | 2026 |
|---|---|---|---|
| Hühnerbrust | 6,1 % | 7,2 % | 6,9 % |
| Champignonschnitzel | 6,1 % | 7,2 % | 5,6 % |
| Truthahngeschnetzeltes | 6,1 % | 5,9 % | 6,5 % |
| Truthahnbraten | 12,1 % | 5,0 % | 5,1 % |
| Truthahnschnitzel | 6,1 % | 7,2 % | 3,7 % |
| Schweinsschopf | 9,1 % | 5,0 % | 5,1 % |
| Wienerschnitzel | 3,0 % | 5,4 % | 5,1 % |
| Schweinsfilet | 6,1 % | 5,4 % | 4,2 % |
| Schweinsschnitzel | 3,0 % | 5,9 % | 4,2 % |
| Leberkas | 6,1 % | 4,5 % | 4,2 % |
| Chilli con carne | 0,0 % | 4,5 % | 3,7 % |
| Hühnerhaxlen | 6,1 % | 3,2 % | 4,2 % |
| Schweinskotelett | 6,1 % | 5,4 % | 1,4 % |
| Hauswurst | 3,0 % | 3,2 % | 2,8 % |
| Cordon Bleu | 0,0 % | 2,3 % | 3,7 % |

**Beilage**

| Gericht | 2024 | 2025 | 2026 |
|---|---|---|---|
| Reis | 21,2 % | 24,4 % | 20,4 % |
| Pommes | 9,1 % | 12,7 % | 13,9 % |
| Spatzlen | 18,2 % | 8,1 % | 11,6 % |
| Püree | 6,1 % | 10,0 % | 10,7 % |
| Ofenkartoffeln | 12,1 % | 10,4 % | 5,6 % |
| Kartoffelsalat | 3,0 % | 6,8 % | 9,7 % |
| Kroketten | 6,1 % | 6,3 % | 5,1 % |
| Kartoffelgratin | 3,0 % | 7,2 % | 3,7 % |
| Plent | 3,0 % | 5,4 % | 3,7 % |
| Röstkartoffeln | 6,1 % | 3,2 % | 2,3 % |
| Salzkartoffeln | 3,0 % | 2,3 % | 2,3 % |
| Kartoffelstampf | 6,1 % | 1,4 % | 1,8 % |
| Wedges | 0,0 % | 0,0 % | 3,7 % |
| Bratkartoffeln | 0,0 % | 0,4 % | 2,3 % |
| Röstinchen | 0,0 % | 0,0 % | 1,8 % |

## 7. Spieler

Punkte = Neuberechnung der Engine (`tips.points`; identisch mit dem Excel bis auf dokumentierte manuelle Korrekturen). Nur servierte Tage vor dem Stichtag. „Alles falsch“ = 0 Punkte, „Alles richtig“ = 3 Punkte.

| Jahr | Spieler | Tage | Punkte | P./Tag | Alles falsch | Alles richtig | V | H | B | R4-Verstöße | Abw. Excel |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026 | Lorenz | 22 | 7,0 | 0,318 | 11 (50 %) | 0 | 5 % | 14 % | 41 % | 0 | 0 |
| 2026 | Andreas | 209 | 59,5 | 0,285 | 132 (63 %) | 0 | 11 % | 11 % | 25 % | 2 | 1 |
| 2026 | Johannes | 202 | 57,0 | 0,282 | 126 (62 %) | 1 | 8 % | 11 % | 28 % | 5 | 0 |
| 2026 | Johannes Paul III | 201 | 56,5 | 0,281 | 134 (67 %) | 3 | 9 % | 12 % | 24 % | 1 | 0 |
| 2026 | Noah | 212 | 52,5 | 0,248 | 146 (69 %) | 1 | 8 % | 9 % | 25 % | 3 | 0 |
| 2025 | Noah | 213 | 51,5 | 0,242 | 151 (71 %) | 1 | 11 % | 8 % | 17 % | 0 | 0 |
| 2025 | Andreas | 214 | 47,5 | 0,222 | 153 (72 %) | 1 | 8 % | 8 % | 20 % | 3 | 1 |
| 2025 | Johannes | 209 | 39,0 | 0,187 | 158 (76 %) | 1 | 8 % | 4 % | 16 % | 0 | 2 |
| 2024 | Johannes | 27 | 6,0 | 0,222 | 20 (74 %) | 0 | 15 % | 8 % | 8 % | 0 | 0 |
| 2024 | Andreas | 34 | 6,5 | 0,191 | 29 (85 %) | 1 | 9 % | 6 % | 9 % | 0 | 0 |
| 2024 | Noah | 29 | 3,0 | 0,103 | 24 (83 %) | 0 | 0 % | 7 % | 14 % | 0 | 0 |

### Lieblingstipps

| Jahr | Spieler | Vorspeise | Hauptspeise | Beilage |
|---|---|---|---|---|
| 2026 | Lorenz | Nudel mit Thunfischsoße 4, Amatriciana 3, Aglio olio 2 | Truthahngeschnetzeltes 4, Wienerschnitzel 4, Cordon Bleu 3 | Reis 6, Kartoffelsalat 4, Pommes 4 |
| 2026 | Andreas | Nudel mit Käsesoße 23, Spinatspatzlen 20, Lasagne 18 | Wienerschnitzel 29, Champignonschnitzel 24, Currywurst 21 | Pommes 57, Reis 40, Kartoffelsalat 28 |
| 2026 | Johannes | Amatriciana 26, Carbonara 26, Hirten 21 | Wienerschnitzel 33, Champignonschnitzel 26, Hühnerhaxlen 20 | Pommes 52, Reis 47, Kartoffelsalat 22 |
| 2026 | Johannes Paul III | Hirten 20, Nudel mit Käsesoße 18, Amatriciana 17 | Champignonschnitzel 20, Wienerschnitzel 20, Hühnerbrust 18 | Reis 50, Pommes 28, Kartoffelsalat 25 |
| 2026 | Noah | Amatriciana 38, Carbonara 25, Aglio olio 22 | Truthahngeschnetzeltes 41, Champignonschnitzel 39, Hühnerbrust 18 | Reis 50, Püree 44, Kartoffelgratin 26 |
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
| Vorspeise | 13,3 % (n=391) | 7,1 % (n=1123) |
| Hauptspeise | 11,4 % (n=501) | 8,1 % (n=1014) |
| Beilage | 29,4 % (n=913) | 10,8 % (n=600) |

| Kategorie | 1–2 AT | 3–5 AT | 6–10 AT | 11–20 AT | 21–40 AT | > 40 AT | nie serviert |
|---|---|---|---|---|---|---|---|
| Vorspeise | 0,0 % (12) | 3,4 % (59) | 6,7 % (315) | 11,6 % (601) | 10,0 % (309) | 4,2 % (167) | 2,0 % (51) |
| Hauptspeise | 0,0 % (9) | 4,3 % (94) | 4,7 % (319) | 11,1 % (615) | 11,8 % (305) | 8,7 % (103) | 10,0 % (70) |
| Beilage | 25,8 % (89) | 28,5 % (499) | 22,0 % (410) | 17,8 % (326) | 14,7 % (116) | 4,8 % (62) | 0,0 % (11) |

- Vorspeise: Top-5-Tipps treffen 13,3 % vs 7,1 % (besser, Faktor 1,87).
- Hauptspeise: Top-5-Tipps treffen 11,4 % vs 8,1 % (besser, Faktor 1,41).
- Beilage: Top-5-Tipps treffen 29,4 % vs 10,8 % (besser, Faktor 2,71).

→ Tipps auf Gerichte, die erst vor 1–5 Arbeitstagen serviert wurden, treffen bei der Vorspeise nur 2,8 % (n=71) gegenüber 9,0 % sonst; Hauptspeise 3,9 % vs 9,6 %; Beilage 28,1 % vs 18,2 %.

### Strategie-Kennzahlen je Spieler und Jahr

Top-5-Anteil = Anteil der Tipps auf die 5 bis dahin häufigsten Gerichte; Vielfalt = mittlere Entropie der eigenen Tipps (bit); kürzlich = Anteil der Tipps auf Gerichte der letzten 5 Arbeitstage.

| Jahr | Spieler | P./Tag | Rang | Top-5-Anteil | Vielfalt | kürzlich |
|---|---|---|---|---|---|---|
| 2026 | Lorenz | 0,318 | 1 | 45 % | 3,11 | 17 % |
| 2026 | Andreas | 0,285 | 2 | 40 % | 3,72 | 16 % |
| 2026 | Johannes | 0,282 | 3 | 39 % | 3,82 | 15 % |
| 2026 | Johannes Paul III | 0,281 | 4 | 45 % | 3,91 | 19 % |
| 2026 | Noah | 0,248 | 5 | 50 % | 3,52 | 18 % |
| 2025 | Noah | 0,242 | 1 | 36 % | 3,80 | 16 % |
| 2025 | Andreas | 0,222 | 2 | 35 % | 3,91 | 15 % |
| 2025 | Johannes | 0,187 | 3 | 36 % | 3,89 | 19 % |
| 2024 | Johannes | 0,222 | 1 | 25 % | 3,19 | 11 % |
| 2024 | Andreas | 0,191 | 2 | 26 % | 3,46 | 7 % |
| 2024 | Noah | 0,103 | 3 | 30 % | 3,25 | 10 % |

Korrelation mit Punkten/Tag über 7 Spieler-Jahre mit ≥ 100 Tagen (sehr kleine Stichprobe, nur Hinweis): Top-5-Anteil r=0,41, Vielfalt r=-0,22, kürzlich r=-0,19, V-Trefferquote r=0,30. Die Vorspeise zählt doppelt so viel wie H oder B (1 vs 0,5 Punkte); über die Spieler-Jahre erklärt die V-Trefferquote die Rangfolge aber nur schwach.

### Notizen je Spieler

- **Lorenz 2026**: 0,32 Punkte/Tag (Rang 1/5 in 2026). Top-5-Anteil der Tipps 45 %, Vielfalt 3,1 bit, 17 % Tipps auf Gerichte, die in den letzten 5 Arbeitstagen serviert wurden. Stärkste Kategorie: Beilage (41 % Treffer).
- **Andreas 2026**: 0,28 Punkte/Tag (Rang 2/5 in 2026). Top-5-Anteil der Tipps 40 %, Vielfalt 3,7 bit, 16 % Tipps auf Gerichte, die in den letzten 5 Arbeitstagen serviert wurden. Stärkste Kategorie: Beilage (25 % Treffer). Regel-4-Verstöße: 2.
- **Johannes 2026**: 0,28 Punkte/Tag (Rang 3/5 in 2026). Top-5-Anteil der Tipps 39 %, Vielfalt 3,8 bit, 15 % Tipps auf Gerichte, die in den letzten 5 Arbeitstagen serviert wurden. Stärkste Kategorie: Beilage (28 % Treffer). Regel-4-Verstöße: 5.
- **Johannes Paul III 2026**: 0,28 Punkte/Tag (Rang 4/5 in 2026). Top-5-Anteil der Tipps 45 %, Vielfalt 3,9 bit, 19 % Tipps auf Gerichte, die in den letzten 5 Arbeitstagen serviert wurden. Stärkste Kategorie: Beilage (24 % Treffer). Regel-4-Verstöße: 1.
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

