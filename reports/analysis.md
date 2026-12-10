# Analyse Tippspiel Essen Wies

_Automatisch erzeugt von `engine/analyze.py` am 2026-12-10 10:21 UTC (Stichtag 2026-12-10). Datenstand: 474 servierte Menüs (2024: 34, 2025: 221, 2026: 219), letztes Menü 2026-12-09._

## Riassunto (IT)

- **Dati**: 474 menù serviti (2024: 34, 2025: 221, 2026: 219); piatti distinti: primo 62, secondo 49, contorno 20.
- **Primo più frequenti**: Arrabbiata (32), Nudel mit Käsesoße (31), Hirten (30); i primi 5 coprono 32 % dei giorni.
- **Secondo più frequenti**: Hühnerbrust (34), Champignonschnitzel (30), Truthahngeschnetzeltes (29); i primi 5 coprono 31 % dei giorni.
- **Contorno più frequenti**: Reis (105), Pommes (61), Spatzlen (49); i primi 5 coprono 64 % dei giorni.
- **Ripetizioni**: la cucina evita le ripetizioni. Primo e secondo: mai due volte nella stessa settimana (0 e 0 coppie contro 40 e 40 attese per caso, p < 0,001); quasi nessuna ripetizione entro 5 (primo) / 4 (secondo) giorni lavorativi; intervallo mediano 17 / 19 giorni lavorativi. Il contorno si ripete molto di più (18 coppie nella stessa settimana, 105 attese per caso). → Non tippare primo/secondo serviti negli ultimi giorni o già serviti questa settimana.
- **Giorno della settimana**: Reis (contorno) il lunedì 46/105 (atteso 19 %, p < 0,001); Schweinskotelett (secondo) il mercoledì 13/17 (atteso 21 %, p < 0,001); Arrabbiata (primo) il lunedì 18/32 (atteso 19 %, p < 0,001); Champignonschnitzel (secondo) il lunedì 17/30 (atteso 19 %, p < 0,001). 4 effetti restano significativi anche con correzione di Bonferroni: il giorno della settimana conta.
- **Ipotesi confermate**: pesce (tutti) il venerdì 11/13; pesce fuori Quaresima il venerdì 3/3; Plent (polenta) il venerdì 10/22. Non confermate: Scombri, Leberkas.
- **Contorno ↔ secondo**: conoscendo il secondo, il contorno più tipico è giusto nel 50 % dei casi (leave-one-out) contro 22 % tippando sempre Reis (es. Champignonschnitzel → Reis 77 %, Wienerschnitzel → Kartoffelsalat 84 %, Chilli con carne → Reis 100 %, Hühnerhaxlen → Pommes 67 %). Primo e secondo invece sono quasi indipendenti (MI 1,65 bit vs 1,62 per caso, p = 0,140).
- **Quaresima / pesce**: pesce in Quaresima nel 16 % dei giorni contro 1 % fuori (10 vs 3 giorni). Nessuna differenza significativa estate/inverno.
- **Trend 2026**: nuovi primi 12, nuovi secondi 14; spariti primi 24, secondi 7 (quasi tutti piatti rari, ≤ 3 volte). Pesatura per recenza (emivita migliore in giorni, log-loss): primo 365, secondo 180, contorno 180.
- **Giocatori 2026**: miglior media Lorenz con 0,30 punti/giorno. Tipp (tutti i giocatori e anni) su piatti serviti negli ultimi 5 giorni lavorativi: primo centrato nel 2,8 % (n=72) contro 9,0 % per gli altri tipp; il momento migliore per tippare un primo è 11–20 giorni lavorativi dopo l'ultima volta (11,7 %).

## Kernaussagen

- **Keine Wiederholung in derselben Woche**: Vorspeise nie zweimal in derselben Kalenderwoche (0 Paare, Zufall 40,4, p < 0,001), Hauptspeise nie zweimal in derselben Kalenderwoche (0 Paare, Zufall 40,3, p < 0,001). Beilage dagegen 18 Paare (Zufall 105,2), v. a. Reis.
- **Mindestabstand**: Vorspeise frühestens wieder nach 2 Arbeitstagen, Hauptspeise nach 2; innerhalb von 5 bzw. 4 AT praktisch nie (< 25 % der Zufallsrate). Median-Abstand 17,0 (V), 19,0 (H), 8,0 (B) Arbeitstage.
- **Wochenrhythmus**: Bei Abständen von 10, 15, … 30 AT (gleicher Wochentag) ist dieselbe Speise häufiger als bei anderen Abständen – V 5,0 % vs 4,0 % (p = 0,015), H 5,4 % vs 3,9 % (p < 0,001). Spitze Vorspeise L=30: 6,6 % vs 4,4 % (p = 0,031). Spitze Hauptspeise L=20: 8,3 % vs 4,3 % (p < 0,001).
- **Wochentag**: Reis (Beilage) am Montag 46/105 (44 %, erwartet 19 %, Lift 2,3, p < 0,001, Bonferroni-signifikant).
- **Wochentag**: Schweinskotelett (Hauptspeise) am Mittwoch 13/17 (76 %, erwartet 21 %, Lift 3,7, p < 0,001, Bonferroni-signifikant).
- **Wochentag**: Arrabbiata (Vorspeise) am Montag 18/32 (56 %, erwartet 19 %, Lift 2,9, p < 0,001, Bonferroni-signifikant).
- **Wochentag**: Champignonschnitzel (Hauptspeise) am Montag 17/30 (57 %, erwartet 19 %, Lift 2,9, p < 0,001, Bonferroni-signifikant).
- **Hypothese Fisch (alle Fischgerichte)**: häufigster Tag Freitag 11/13 (Mo–Fr: 0/0/2/0/11, p < 0,001) → bestätigt.
- **Hypothese Fisch außerhalb Fastenzeit**: häufigster Tag Freitag 3/3 (Mo–Fr: 0/0/0/0/3, p = 0,007) → bestätigt.
- **Hypothese Scombri**: häufigster Tag Freitag 2/3 (Mo–Fr: 0/0/1/0/2, p = 0,097) → nicht bestätigt.
- **Hypothese Plent**: häufigster Tag Freitag 10/22 (Mo–Fr: 0/0/5/7/10, p = 0,005) → bestätigt.
- **Hypothese Leberkas**: häufigster Tag Mittwoch 6/21 (Mo–Fr: 3/3/6/5/4, p = 0,258) → nicht bestätigt.
- **Hypothese Hauswurst**: häufigster Tag Freitag 7/16 (Mo–Fr: 0/0/4/5/7, p = 0,022) → Tendenz.
- **Beilage hängt an der Hauptspeise**: mit bekannter Hauptspeise trifft die typische Beilage in 50 % der Fälle (Leave-one-out), ohne nur 22 % (Reis); Entropie 3,54 → 1,45 bit. Feste Paare: Champignonschnitzel → Reis 77 % (23), Wienerschnitzel → Kartoffelsalat 84 % (21), Chilli con carne → Reis 100 % (18), Hühnerhaxlen → Pommes 67 % (12), Hauswurst → Plent 100 % (15), Cordon Bleu → Kartoffelsalat 100 % (13), Currywurst → Pommes 100 % (9), Sparerips → Pommes 62 % (5), Gekochtes Rindfleisch → Salzkartoffeln 100 % (6), Pizzaiolaschnitzel → Ofenkartoffeln 60 % (3).
- **Vorspeise ↔ Hauptspeise**: kaum Zusammenhang (MI 1,652 vs Zufall 1,617 bit, p = 0,140); einzelne Paare mit hohem Lift entstehen v. a. über den gemeinsamen Wochentag.
- **Fisch & Fastenzeit**: Fisch an 16 % der Fastentage (10) vs 1 % sonst (3; p < 0,001). Sommer/Winter: keine signifikanten Unterschiede.
- Aktualitätsgewichtung: beste Halbwertszeit (Log-Loss, Tage) – Vorspeise 365, Hauptspeise 180, Beilage 180.
- **Tipp-Timing (alle Spieler)**: Tipps auf Gerichte, die vor 1–5 AT serviert wurden, treffen bei V nur 2,8 % (sonst 9,0 %), bei H 3,9 % (sonst 9,5 %). Beste Abstandsklasse: Vorspeise 11–20 AT (11,7 %, n=605), Hauptspeise 21–40 AT (11,7 %, n=307), Beilage 3–5 AT (28,4 %, n=500).
- **Spieler 2026**: beste Quote Lorenz mit 0,304 Punkten/Tag; Spannweite 0,058 Punkte/Tag: Lorenz 0,304 (23 T.), Andreas 0,283 (210 T.), Johannes Paul III 0,282 (204 T.), Johannes 0,281 (203 T.), Noah 0,246 (213 T.).

## 1. Häufigkeiten

Gezählt wird die erste angesagte Option (bei „A / B“ zählt A). „zuletzt“ berücksichtigt alle Optionen.

| Kategorie | verschiedene Gerichte | 2024 | 2025 | 2026 | Top-5-Anteil | Entropie (bit) |
|---|---|---|---|---|---|---|
| Vorspeise | 62 | 24 | 44 | 41 | 32 % | 4,98 |
| Hauptspeise | 49 | 20 | 35 | 42 | 31 % | 4,92 |
| Beilage | 20 | 13 | 14 | 18 | 64 % | 3,54 |

### Vorspeise – Top 20

| # | Gericht | gesamt | Anteil | 2024 | 2025 | 2026 | zuletzt |
|---|---|---|---|---|---|---|---|
| 1 | Arrabbiata | 32 | 6,8 % | 2 | 16 | 14 | 2026-11-23 |
| 2 | Nudel mit Käsesoße | 31 | 6,6 % | 1 | 15 | 15 | 2026-11-11 |
| 3 | Hirten | 30 | 6,4 % | 2 | 13 | 15 | 2026-11-19 |
| 4 | Aglio olio | 29 | 6,1 % | 1 | 15 | 13 | 2026-11-16 |
| 5 | Nudel mit Ragu | 29 | 6,1 % | 3 | 14 | 12 | 2026-12-09 |
| 6 | Nudel mit Thunfischsoße | 27 | 5,7 % | 2 | 14 | 11 | 2026-12-01 |
| 7 | Nudel Mammarosa | 25 | 5,3 % | 2 | 11 | 12 | 2026-11-26 |
| 8 | Schlutzer | 24 | 5,1 % | 1 | 12 | 11 | 2026-10-20 |
| 9 | Lasagne | 23 | 4,9 % | 2 | 9 | 12 | 2026-11-25 |
| 10 | Tortellini mit Schinken-Rahm | 20 | 4,2 % | 0 | 8 | 12 | 2026-11-03 |
| 11 | Amatriciana | 19 | 4,0 % | 1 | 10 | 8 | 2026-11-09 |
| 12 | Nudel mit Pesto | 17 | 3,6 % | 1 | 7 | 9 | 2026-11-04 |
| 13 | Gnocchi mit Tomatensoße | 16 | 3,4 % | 0 | 6 | 10 | 2026-11-30 |
| 14 | Spinatspatzlen | 16 | 3,4 % | 1 | 10 | 5 | 2026-09-29 |
| 15 | Pizzastrudel | 12 | 2,5 % | 1 | 5 | 6 | 2026-12-02 |
| 16 | Käseknödel | 11 | 2,3 % | 2 | 4 | 5 | 2026-09-24 |
| 17 | Spinatcannelloni | 11 | 2,3 % | 1 | 4 | 6 | 2026-10-29 |
| 18 | Carbonara | 10 | 2,1 % | 1 | 4 | 5 | 2026-09-18 |
| 19 | Nudel mit Lachs | 10 | 2,1 % | 0 | 5 | 5 | 2026-11-27 |
| 20 | Nudel mit Salsiccia-Ragu | 5 | 1,1 % | 0 | 2 | 3 | 2026-09-03 |

**Selten (n ≤ 2, 32 Gerichte):** Gerstsuppe, Gnocchi mit Gorgonzolasoße, Omelett mit Schinken und Käse, Plentauflauf, Ravioli, Spinatknödel mit Käsesoße, Spinatravioli, Gemüselasagne, Gnocchi, Gnocchi mit Kräutersauce, Gnocchi mit Lachs, Gnocchi mit Ragu, Gulaschsuppe, Käse-Sofficini mit Tomantensoße, Kürbisrisotto, Nudel mit Lachs und Tomantensoße, Nudel mit Schinken-Rahm, Nudel mit Tomatensoße, Nudel mit Tomatensoße und Schinken, Pilzrisotto, Putanesca, Ravioli mit Käsesoße, Ravioli mit Tomantensoße, Schlutzer Schinken-Rahm, Schupfnudel mit Lachs, Schüttelbrot-Risotto mit Speckstreifen, Spargelrisotto, Speck-Zwiebel-Kuchen, Spinatknödel mit Gorgonzolasoße, Spinatravioli mit Schinken-Rahm, Tomatenrisotto, Truthahn-Gemüse-Risotto

**Nur als Alternative angesagt:** Fleischsuppe, Nudelsalat, Reissalat

### Hauptspeise – Top 20

| # | Gericht | gesamt | Anteil | 2024 | 2025 | 2026 | zuletzt |
|---|---|---|---|---|---|---|---|
| 1 | Hühnerbrust | 34 | 7,2 % | 2 | 16 | 16 | 2026-12-04 |
| 2 | Champignonschnitzel | 30 | 6,3 % | 2 | 16 | 12 | 2026-11-23 |
| 3 | Truthahngeschnetzeltes | 29 | 6,1 % | 2 | 13 | 14 | 2026-12-01 |
| 4 | Truthahnbraten | 26 | 5,5 % | 4 | 11 | 11 | 2026-11-25 |
| 5 | Truthahnschnitzel | 26 | 5,5 % | 2 | 16 | 8 | 2026-09-14 |
| 6 | Schweinsschopf | 25 | 5,3 % | 3 | 11 | 11 | 2026-11-18 |
| 7 | Wienerschnitzel | 25 | 5,3 % | 1 | 12 | 12 | 2026-12-09 |
| 8 | Schweinsfilet | 23 | 4,9 % | 2 | 12 | 9 | 2026-11-27 |
| 9 | Schweinsschnitzel | 23 | 4,9 % | 1 | 13 | 9 | 2026-12-02 |
| 10 | Leberkas | 21 | 4,4 % | 2 | 10 | 9 | 2026-11-24 |
| 11 | Chilli con carne | 18 | 3,8 % | 0 | 10 | 8 | 2026-11-02 |
| 12 | Hühnerhaxlen | 18 | 3,8 % | 2 | 7 | 9 | 2026-11-26 |
| 13 | Schweinskotelett | 17 | 3,6 % | 2 | 12 | 3 | 2026-06-10 |
| 14 | Hauswurst | 15 | 3,2 % | 1 | 7 | 7 | 2026-12-03 |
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
| 1 | Reis | 105 | 22,2 % | 7 | 54 | 44 | 2026-11-30 |
| 2 | Pommes | 61 | 12,9 % | 3 | 28 | 30 | 2026-11-24 |
| 3 | Spatzlen | 49 | 10,4 % | 6 | 18 | 25 | 2026-12-01 |
| 4 | Püree | 47 | 9,9 % | 2 | 22 | 23 | 2026-11-25 |
| 5 | Ofenkartoffeln | 39 | 8,2 % | 4 | 23 | 12 | 2026-11-26 |
| 6 | Kartoffelsalat | 38 | 8,0 % | 1 | 15 | 22 | 2026-12-09 |
| 7 | Kroketten | 28 | 5,9 % | 2 | 14 | 12 | 2026-12-04 |
| 8 | Kartoffelgratin | 25 | 5,3 % | 1 | 16 | 8 | 2026-12-02 |
| 9 | Plent | 22 | 4,7 % | 1 | 12 | 9 | 2026-12-03 |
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
| Vorspeise | 2 | 17,0 | 0 % | 2 % | 17 % | 61 % | 0 | 40,4 | < 0,001 | 5 AT |
| Hauptspeise | 2 | 19,0 | 1 % | 4 % | 18 % | 57 % | 0 | 40,3 | < 0,001 | 4 AT |
| Beilage | 1 | 8,0 | 6 % | 30 % | 63 % | 87 % | 18 | 105,2 | < 0,001 | 1 AT |

- **Vorspeise**: Die Küche **vermeidet** Wiederholungen innerhalb von 5 Arbeitstagen (7 gleiche Paare, Zufall 101,6); innerhalb von 10 Arbeitstagen 63 vs 199,9. Erste Wiederholung frühestens nach 2 AT.
- **Hauptspeise**: Die Küche **vermeidet** Wiederholungen innerhalb von 5 Arbeitstagen (15 gleiche Paare, Zufall 100,9); innerhalb von 10 Arbeitstagen 72 vs 198,1. Erste Wiederholung frühestens nach 2 AT.
- **Beilage**: Die Küche wiederholt **seltener** als Zufall innerhalb von 5 Arbeitstagen (142 gleiche Paare, Zufall 263,7); innerhalb von 10 Arbeitstagen 387 vs 518,7. Erste Wiederholung frühestens nach 1 AT.

### Refraktärkurve P(gleiches Gericht im Abstand L)

Basis = Σ p² (globale Anteile, wie in `stats.json`); Saison-Basis = Erwartung für zwei Tage derselben Saison.

| L (AT) | Vorspeise | Hauptspeise | Beilage |
|---|---|---|---|
| 1 | 0,0 % (0/464) | 0,0 % (0/467) | 1,9 % (9/467) |
| 2 | 0,2 % (1/461) | 0,4 % (2/464) | 3,4 % (16/464) |
| 3 | 0,2 % (1/458) | 0,7 % (3/461) | 6,7 % (31/461) |
| 4 | 0,4 % (2/455) | 1,1 % (5/458) | 8,5 % (39/458) |
| 5 | 0,7 % (3/453) | 1,1 % (5/455) | 10,3 % (47/455) |
| 6 | 1,3 % (6/450) | 1,8 % (8/452) | 8,8 % (40/452) |
| 7 | 3,1 % (14/447) | 1,1 % (5/449) | 11,8 % (53/449) |
| 8 | 2,3 % (10/444) | 2,2 % (10/446) | 10,5 % (47/446) |
| 9 | 3,2 % (14/441) | 2,5 % (11/443) | 10,8 % (48/443) |
| 10 | 2,7 % (12/438) | 5,2 % (23/440) | 13,0 % (57/440) |
| 11 | 2,8 % (12/436) | 3,2 % (14/438) | 11,0 % (48/438) |
| 12 | 5,8 % (25/432) | 3,9 % (17/434) | 9,4 % (41/434) |
| 13 | 5,8 % (25/429) | 3,5 % (15/431) | 8,1 % (35/431) |
| 14 | 4,7 % (20/426) | 4,4 % (19/428) | 12,1 % (52/428) |
| 15 | 4,7 % (20/423) | 5,4 % (23/425) | 13,4 % (57/425) |
| 16 | 3,8 % (16/420) | 2,4 % (10/422) | 11,1 % (47/422) |
| 17 | 4,1 % (17/417) | 3,3 % (14/419) | 13,1 % (55/419) |
| 18 | 4,6 % (19/414) | 4,6 % (19/416) | 8,4 % (35/416) |
| 19 | 2,4 % (10/411) | 4,4 % (18/413) | 10,7 % (44/413) |
| 20 | 5,9 % (24/408) | 8,3 % (34/410) | 13,2 % (54/410) |
| 21 | 2,7 % (11/405) | 3,2 % (13/407) | 13,3 % (54/407) |
| 22 | 4,0 % (16/402) | 5,4 % (22/404) | 12,4 % (50/404) |
| 23 | 3,0 % (12/399) | 3,2 % (13/401) | 11,5 % (46/401) |
| 24 | 2,8 % (11/396) | 4,8 % (19/398) | 11,6 % (46/398) |
| 25 | 5,6 % (22/393) | 4,1 % (16/395) | 13,4 % (53/395) |
| 26 | 4,1 % (16/390) | 3,1 % (12/392) | 9,9 % (39/392) |
| 27 | 3,4 % (13/387) | 2,8 % (11/389) | 11,1 % (43/389) |
| 28 | 6,0 % (23/384) | 5,2 % (20/386) | 10,6 % (41/386) |
| 29 | 4,7 % (18/381) | 5,5 % (21/383) | 12,3 % (47/383) |
| 30 | 6,6 % (25/379) | 3,7 % (14/380) | 14,5 % (55/380) |
| Basis Σp² | 4,2 % | 4,1 % | 11,1 % |
| Saison-Basis | 4,4 % | 4,3 % | 11,4 % |

**Auffällige Spitzen (Rate > 1,3 × Saison-Basis, p < 0,05; L=5 ≈ 1 Woche, L=20 ≈ 4 Wochen):**

- Vorspeise: L=30 → 6,6 % vs 4,4 % (25/379, p = 0,031)
- Hauptspeise: L=20 → 8,3 % vs 4,3 % (34/410, p < 0,001)

**Wochenrhythmus** – gleiche Speise bei Abständen L = 10, 15, 20, 25, 30 AT (meist gleicher Wochentag) vs. allen anderen Abständen 10–30 AT:

| Kategorie | L = 5·k | andere L | p |
|---|---|---|---|
| Vorspeise | 5,0 % (103/2041) | 4,0 % (264/6529) | 0,015 |
| Hauptspeise | 5,4 % (110/2050) | 3,9 % (257/6561) | < 0,001 |
| Beilage | 13,5 % (276/2050) | 11,0 % (723/6561) | < 0,001 |

→ Der Wochentag-Effekt (Abschnitt 3) erzeugt einen schwachen Wochenrhythmus; die Refraktärzeit dominiert aber die ersten 1–2 Wochen.

### Abstände je Gericht – Vorspeise (n ≥ 8)

| Gericht | n | Mittel | Median | min | max | Wdh. gleiche Woche |
|---|---|---|---|---|---|---|
| Arrabbiata | 32 | 14,8 | 13,0 | 7 | 25 | 0 |
| Nudel mit Käsesoße | 31 | 14,3 | 14,0 | 5 | 30 | 0 |
| Hirten | 30 | 14,8 | 13,0 | 4 | 45 | 0 |
| Aglio olio | 29 | 16,0 | 14,0 | 6 | 41 | 0 |
| Nudel mit Ragu | 29 | 16,8 | 18,0 | 2 | 48 | 0 |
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
| Hühnerbrust | 34 | 13,8 | 12,0 | 4 | 31 | 0 |
| Champignonschnitzel | 30 | 14,9 | 15,0 | 3 | 34 | 0 |
| Truthahngeschnetzeltes | 29 | 16,6 | 15,5 | 8 | 34 | 0 |
| Truthahnbraten | 26 | 16,7 | 12,0 | 4 | 66 | 0 |
| Truthahnschnitzel | 26 | 17,0 | 13,0 | 2 | 85 | 0 |
| Schweinsschopf | 25 | 19,3 | 16,0 | 4 | 73 | 0 |
| Wienerschnitzel | 25 | 18,1 | 16,0 | 7 | 41 | 0 |
| Schweinsfilet | 23 | 18,5 | 16,0 | 4 | 44 | 0 |
| Schweinsschnitzel | 23 | 19,8 | 15,5 | 2 | 59 | 0 |
| Leberkas | 21 | 23,8 | 21,0 | 13 | 61 | 0 |
| Chilli con carne | 18 | 24,0 | 21,5 | 12 | 44 | 0 |
| Hühnerhaxlen | 18 | 28,7 | 26,0 | 7 | 76 | 0 |
| Schweinskotelett | 17 | 18,7 | 17,5 | 9 | 60 | 0 |
| Hauswurst | 15 | 34,6 | 28,0 | 17 | 87 | 0 |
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
| Kartoffelsalat | 38 | 11,8 | 10,0 | 4 | 32 | 0 |
| Kroketten | 28 | 16,1 | 12,0 | 5 | 31 | 0 |
| Kartoffelgratin | 25 | 17,2 | 12,0 | 3 | 95 | 0 |
| Plent | 22 | 21,8 | 20,0 | 4 | 60 | 0 |
| Röstkartoffeln | 14 | 25,3 | 23,0 | 2 | 47 | 0 |
| Salzkartoffeln | 11 | 42,6 | 22,0 | 5 | 151 | 0 |
| Kartoffelstampf | 9 | 61,5 | 47,0 | 10 | 134 | 0 |
| Wedges | 8 | 28,0 | 25,0 | 7 | 65 | 0 |
| Bratkartoffeln | 6 | 27,0 | 21,5 | 5 | 60 | 0 |

## 3. Wochentage

Servierte Tage je Wochentag (Hauptspeise): Mo 91, Di 96, Mi 98, Do 97, Fr 91. Getestet wurden 310 Kombinationen (Gericht mit n ≥ 5 × Wochentag) mit einem einseitigen Binomialtest; bei so vielen Tests sind einzelne p < 0,05 auch zufällig zu erwarten (Bonferroni-Schwelle ≈ 0,0002).

### Gezielte Hypothesen

| Merkmal | n Tage | Mo | Di | Mi | Do | Fr | häufigster Tag | Anteil (erwartet) | p |
|---|---|---|---|---|---|---|---|---|---|
| Fisch (alle Fischgerichte) | 13 | 0 | 0 | 2 | 0 | 11 | Fr | 85 % (19 %) | < 0,001 |
| Fisch außerhalb Fastenzeit | 3 | 0 | 0 | 0 | 0 | 3 | Fr | 100 % (19 %) | 0,007 |
| Scombri | 3 | 0 | 0 | 1 | 0 | 2 | Fr | 67 % (19 %) | 0,097 |
| Plent | 22 | 0 | 0 | 5 | 7 | 10 | Fr | 45 % (19 %) | 0,005 |
| Leberkas | 21 | 3 | 3 | 6 | 5 | 4 | Mi | 29 % (21 %) | 0,258 |
| Hauswurst | 16 | 0 | 0 | 4 | 5 | 7 | Fr | 44 % (19 %) | 0,022 |

### Auffällige Wochentag-Vorlieben (Lift ≥ 1,5, mind. 3×, p < 0,05)

| Kategorie | Gericht | Tag | an diesem Tag | Anteil | erwartet | Lift | p | Bonferroni |
|---|---|---|---|---|---|---|---|---|
| Beilage | Reis | Mo | 46/105 | 44 % | 19 % | 2,28 | < 0,001 | ✔ |
| Hauptspeise | Schweinskotelett | Mi | 13/17 | 76 % | 21 % | 3,69 | < 0,001 | ✔ |
| Vorspeise | Arrabbiata | Mo | 18/32 | 56 % | 19 % | 2,92 | < 0,001 | ✔ |
| Hauptspeise | Champignonschnitzel | Mo | 17/30 | 57 % | 19 % | 2,95 | < 0,001 | ✔ |
| Vorspeise | Amatriciana | Mo | 11/19 | 58 % | 19 % | 3,00 | < 0,001 |  |
| Vorspeise | Spinatspatzlen | Di | 10/16 | 62 % | 20 % | 3,07 | < 0,001 |  |
| Hauptspeise | Schweinsschnitzel | Mo | 12/23 | 52 % | 19 % | 2,71 | < 0,001 |  |
| Vorspeise | Nudel mit Lachs | Fr | 7/10 | 70 % | 19 % | 3,59 | < 0,001 |  |
| Beilage | Wedges | Mi | 6/8 | 75 % | 21 % | 3,62 | 0,001 |  |
| Beilage | Salzkartoffeln | Fr | 7/11 | 64 % | 19 % | 3,31 | 0,002 |  |
| Hauptspeise | Truthahnbraten | Di | 12/26 | 46 % | 20 % | 2,27 | 0,003 |  |
| Vorspeise | Tortellini mit Schinken-Rahm | Di | 10/20 | 50 % | 20 % | 2,46 | 0,003 |  |
| Beilage | Plent | Fr | 10/22 | 45 % | 19 % | 2,36 | 0,005 |  |
| Hauptspeise | Ossobuchi | Do | 5/7 | 71 % | 21 % | 3,48 | 0,005 |  |
| Hauptspeise | Schweinsschnitzel mit Kräuterrahmsoße | Mo | 4/5 | 80 % | 19 % | 4,16 | 0,006 |  |
| Beilage | Spatzlen | Do | 18/49 | 37 % | 21 % | 1,79 | 0,006 |  |
| Vorspeise | Nudel mit Ragu | Do | 12/29 | 41 % | 20 % | 2,06 | 0,007 |  |
| Hauptspeise | Truthahngeschnetzeltes | Di | 12/29 | 41 % | 20 % | 2,04 | 0,008 |  |
| Hauptspeise | Sparerips | Fr | 5/8 | 62 % | 19 % | 3,25 | 0,009 |  |
| Vorspeise | Lasagne | Di | 10/23 | 43 % | 20 % | 2,14 | 0,010 |  |
| Beilage | Kroketten | Fr | 11/28 | 39 % | 19 % | 2,04 | 0,011 |  |
| Hauptspeise | Hühnerbrust | Di | 13/34 | 38 % | 20 % | 1,88 | 0,012 |  |
| Vorspeise | Nudel Mammarosa | Mo | 10/25 | 40 % | 19 % | 2,07 | 0,013 |  |
| Beilage | Püree | Di | 16/47 | 34 % | 20 % | 1,68 | 0,020 |  |
| Hauptspeise | Currywurst | Di | 5/9 | 56 % | 20 % | 2,74 | 0,021 |  |

### Gerichte, die an einem Wochentag (fast) nie kommen (n ≥ 10, p < 0,05)

| Kategorie | Gericht | Tag | an diesem Tag | erwartet | p |
|---|---|---|---|---|---|
| Beilage | Plent | Di | 0/22 | 4,5 | 0,007 |
| Hauptspeise | Champignonschnitzel | Mi | 1/30 | 6,2 | 0,008 |
| Beilage | Plent | Mo | 0/22 | 4,2 | 0,009 |
| Vorspeise | Amatriciana | Mi | 0/19 | 3,9 | 0,012 |
| Hauptspeise | Champignonschnitzel | Fr | 1/30 | 5,8 | 0,013 |
| Vorspeise | Tortellini mit Schinken-Rahm | Mo | 0/20 | 3,9 | 0,014 |
| Beilage | Kroketten | Mo | 1/28 | 5,4 | 0,019 |
| Hauptspeise | Schweinskotelett | Di | 0/17 | 3,5 | 0,021 |
| Vorspeise | Arrabbiata | Mi | 2/32 | 6,6 | 0,025 |
| Vorspeise | Nudel mit Pesto | Mo | 0/17 | 3,3 | 0,026 |
| Hauptspeise | Schweinskotelett | Mo | 0/17 | 3,3 | 0,026 |
| Hauptspeise | Schweinskotelett | Fr | 0/17 | 3,3 | 0,026 |
| Hauptspeise | Truthahnbraten | Fr | 1/26 | 5,0 | 0,028 |
| Vorspeise | Nudel Mammarosa | Fr | 1/25 | 4,9 | 0,031 |
| Vorspeise | Spinatspatzlen | Mo | 0/16 | 3,1 | 0,032 |

### Vorspeise: Anzahl je Wochentag (Top 12)

| Gericht | Mo | Di | Mi | Do | Fr | max. Lift |
|---|---|---|---|---|---|---|
| Arrabbiata | 18 | 4 | 2 | 5 | 3 | 2,92 |
| Nudel mit Käsesoße | 8 | 4 | 9 | 2 | 8 | 1,40 |
| Hirten | 6 | 7 | 10 | 5 | 2 | 1,60 |
| Aglio olio | 8 | 3 | 5 | 7 | 6 | 1,43 |
| Nudel mit Ragu | 5 | 4 | 5 | 12 | 3 | 2,06 |
| Nudel mit Thunfischsoße | 7 | 4 | 5 | 4 | 7 | 1,34 |
| Nudel Mammarosa | 10 | 3 | 2 | 9 | 1 | 2,08 |
| Schlutzer | 3 | 7 | 6 | 5 | 3 | 1,43 |
| Lasagne | 2 | 10 | 3 | 7 | 1 | 2,14 |
| Tortellini mit Schinken-Rahm | 0 | 10 | 1 | 3 | 6 | 2,46 |
| Amatriciana | 11 | 1 | 0 | 6 | 1 | 3,00 |
| Nudel mit Pesto | 0 | 3 | 7 | 3 | 4 | 1,98 |

### Hauptspeise: Anzahl je Wochentag (Top 12)

| Gericht | Mo | Di | Mi | Do | Fr | max. Lift |
|---|---|---|---|---|---|---|
| Hühnerbrust | 3 | 13 | 4 | 10 | 4 | 1,88 |
| Champignonschnitzel | 17 | 8 | 1 | 3 | 1 | 2,94 |
| Truthahngeschnetzeltes | 5 | 12 | 4 | 5 | 3 | 2,04 |
| Truthahnbraten | 5 | 12 | 5 | 3 | 1 | 2,27 |
| Truthahnschnitzel | 8 | 3 | 2 | 6 | 7 | 1,60 |
| Schweinsschopf | 4 | 5 | 10 | 3 | 3 | 1,93 |
| Wienerschnitzel | 5 | 3 | 8 | 7 | 2 | 1,54 |
| Schweinsfilet | 5 | 2 | 3 | 6 | 7 | 1,58 |
| Schweinsschnitzel | 12 | 4 | 3 | 1 | 3 | 2,71 |
| Leberkas | 3 | 3 | 6 | 5 | 4 | 1,38 |
| Chilli con carne | 3 | 3 | 5 | 4 | 3 | 1,34 |
| Hühnerhaxlen | 1 | 5 | 2 | 6 | 4 | 1,62 |

### Beilage: Anzahl je Wochentag (Top 12)

| Gericht | Mo | Di | Mi | Do | Fr | max. Lift |
|---|---|---|---|---|---|---|
| Reis | 46 | 21 | 14 | 10 | 14 | 2,28 |
| Pommes | 7 | 17 | 13 | 11 | 13 | 1,37 |
| Spatzlen | 7 | 9 | 9 | 18 | 6 | 1,79 |
| Püree | 5 | 16 | 13 | 8 | 5 | 1,68 |
| Ofenkartoffeln | 13 | 8 | 4 | 9 | 5 | 1,73 |
| Kartoffelsalat | 5 | 4 | 13 | 9 | 7 | 1,65 |
| Kroketten | 1 | 7 | 4 | 5 | 11 | 2,04 |
| Kartoffelgratin | 2 | 5 | 8 | 8 | 2 | 1,56 |
| Plent | 0 | 0 | 5 | 7 | 10 | 2,36 |
| Röstkartoffeln | 2 | 0 | 3 | 5 | 4 | 1,74 |
| Salzkartoffeln | 0 | 1 | 0 | 3 | 7 | 3,31 |
| Kartoffelstampf | 2 | 4 | 3 | 0 | 0 | 2,19 |

## 4. Kombinationen

### Beilage | Hauptspeise (Hauptspeisen mit n ≥ 3)

Wer die Hauptspeise kennt (bzw. richtig schätzt), sollte die dazu typische Beilage tippen: Treffer 50 % (Leave-one-out) statt 22 % mit der global häufigsten Beilage (Reis).

| Hauptspeise | n | Beilage 1 | Beilage 2 | Beilage 3 |
|---|---|---|---|---|
| Hühnerbrust | 34 | Kroketten 35 % (12) | Spatzlen 24 % (8) | Kartoffelgratin 12 % (4) |
| Champignonschnitzel | 30 | Reis 77 % (23) | Kartoffelgratin 17 % (5) | Püree 3 % (1) |
| Truthahngeschnetzeltes | 29 | Püree 45 % (13) | Reis 31 % (9) | Spatzlen 21 % (6) |
| Truthahnbraten | 26 | Püree 31 % (8) | Reis 19 % (5) | Spatzlen 19 % (5) |
| Truthahnschnitzel | 26 | Ofenkartoffeln 42 % (11) | Pommes 38 % (10) | Kroketten 8 % (2) |
| Schweinsschopf | 25 | Pommes 24 % (6) | Reis 16 % (4) | Wedges 16 % (4) |
| Wienerschnitzel | 25 | Kartoffelsalat 84 % (21) | Pommes 16 % (4) |  |
| Schweinsfilet | 23 | Kroketten 30 % (7) | Spatzlen 30 % (7) | Reis 22 % (5) |
| Schweinsschnitzel | 23 | Ofenkartoffeln 35 % (8) | Reis 26 % (6) | Pommes 9 % (2) |
| Leberkas | 21 | Röstkartoffeln 57 % (12) | Pommes 43 % (9) |  |
| Chilli con carne | 18 | Reis 100 % (18) |  |  |
| Hühnerhaxlen | 18 | Pommes 67 % (12) | Ofenkartoffeln 28 % (5) | Wedges 6 % (1) |
| Schweinskotelett | 17 | Kartoffelgratin 35 % (6) | Spatzlen 24 % (4) | Ofenkartoffeln 18 % (3) |
| Hauswurst | 15 | Plent 100 % (15) |  |  |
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
| V–H | 1,652 | 1,617 | 0,140 |
| H–B | 2,085 | 0,814 | 0,003 |
| V–B | 0,913 | 0,884 | 0,189 |

| Vorspeise | Hauptspeise | zusammen | n(V) | n(H) | Lift | p |
|---|---|---|---|---|---|---|
| Gnocchi mit Tomatensoße | Zwiebelrostbraten | 3 | 16 | 13 | 6,79 | 0,009 |
| Lasagne | Truthahngeschnetzeltes | 5 | 22 | 29 | 3,69 | 0,010 |
| Nudel mit Thunfischsoße | Sparerips | 3 | 27 | 8 | 6,54 | 0,011 |
| Carbonara | Schweinsfilet | 3 | 10 | 23 | 6,14 | 0,011 |
| Arrabbiata | Champignonschnitzel | 6 | 32 | 30 | 2,94 | 0,014 |
| Nudel mit Lachs | Truthahnschnitzel | 3 | 10 | 26 | 5,43 | 0,015 |
| Nudel mit Thunfischsoße | Chilli con carne | 4 | 27 | 18 | 3,88 | 0,019 |
| Tortellini mit Schinken-Rahm | Schweinsschopf | 4 | 20 | 25 | 3,77 | 0,019 |
| Spinatspatzlen | Chilli con carne | 3 | 16 | 18 | 4,91 | 0,022 |
| Spinatspatzlen | Hühnerhaxlen | 3 | 16 | 18 | 4,91 | 0,022 |
| Tortellini mit Schinken-Rahm | Hühnerbrust | 4 | 20 | 34 | 2,77 | 0,052 |
| Nudel mit Ragu | Wienerschnitzel | 4 | 29 | 24 | 2,71 | 0,058 |
| Hirten | Hühnerbrust | 5 | 30 | 34 | 2,31 | 0,062 |
| Amatriciana | Schweinsschnitzel | 3 | 19 | 23 | 3,23 | 0,063 |
| Arrabbiata | Schweinsfilet | 4 | 32 | 23 | 2,56 | 0,069 |
| Nudel mit Käsesoße | Wienerschnitzel | 4 | 31 | 24 | 2,53 | 0,071 |
| Nudel mit Ragu | Truthahnbraten | 4 | 29 | 26 | 2,50 | 0,073 |
| Hirten | Schweinskotelett | 3 | 30 | 17 | 2,77 | 0,093 |
| Aglio olio | Champignonschnitzel | 4 | 29 | 30 | 2,17 | 0,110 |
| Lasagne | Truthahnschnitzel | 3 | 22 | 26 | 2,47 | 0,119 |
| Nudel mit Thunfischsoße | Schweinsschnitzel | 3 | 27 | 23 | 2,28 | 0,143 |
| Arrabbiata | Leberkas | 3 | 32 | 20 | 2,21 | 0,153 |
| Nudel mit Käsesoße | Schweinsschnitzel | 3 | 31 | 23 | 1,98 | 0,191 |
| Hirten | Truthahnbraten | 3 | 30 | 26 | 1,81 | 0,229 |
| Hirten | Truthahnschnitzel | 3 | 30 | 26 | 1,81 | 0,229 |

## 5. Saisonalität

### Fastenzeit (Aschermittwoch – Ostersonntag)

Fastenzeiten in den Daten: 2025: 05.03.–20.04., 2026: 18.02.–05.04.. Fisch = jede Hauptspeise, die als Fisch gilt (inkl. Scombri).

**Hauptspeise** (Fastentage n=64, sonst n=409; Gerichte mit ≥ 2 Fastentagen):

| Gericht | Fastenzeit | sonst | Lift | p |
|---|---|---|---|---|
| Scombri | 4,7 % (3) | 0,0 % (0) | nur Fastenzeit | 0,002 |
| Fisch | 15,6 % (10) | 0,7 % (3) | 21,30 | < 0,001 |
| Truthahnbraten | 9,4 % (6) | 4,9 % (20) | 1,92 | 0,130 |
| Currywurst | 3,1 % (2) | 1,7 % (7) | 1,83 | 0,349 |
| Zigeunerschnitzel | 3,1 % (2) | 2,2 % (9) | 1,42 | 0,450 |
| Schweinskotelett | 4,7 % (3) | 3,4 % (14) | 1,37 | 0,410 |
| Schweinsfilet | 6,2 % (4) | 4,6 % (19) | 1,35 | 0,379 |
| Chilli con carne | 4,7 % (3) | 3,7 % (15) | 1,28 | 0,448 |
| Zwiebelrostbraten | 3,1 % (2) | 2,7 % (11) | 1,16 | 0,542 |
| Champignonschnitzel | 6,2 % (4) | 6,4 % (26) | 0,98 | 0,593 |
| Wienerschnitzel | 4,7 % (3) | 5,4 % (22) | 0,87 | 0,676 |
| Truthahnschnitzel | 4,7 % (3) | 5,6 % (23) | 0,83 | 0,703 |

**Vorspeise** (Fastentage n=64, sonst n=408; Gerichte mit ≥ 2 Fastentagen):

| Gericht | Fastenzeit | sonst | Lift | p |
|---|---|---|---|---|
| Amatriciana | 6,2 % (4) | 3,7 % (15) | 1,70 | 0,251 |
| Nudel mit Lachs | 3,1 % (2) | 2,0 % (8) | 1,59 | 0,402 |
| Spinatspatzlen | 4,7 % (3) | 3,2 % (13) | 1,47 | 0,372 |
| Spinatcannelloni | 3,1 % (2) | 2,2 % (9) | 1,42 | 0,451 |
| Nudel mit Ragu | 7,8 % (5) | 5,9 % (24) | 1,33 | 0,357 |
| Schlutzer | 6,2 % (4) | 4,9 % (20) | 1,27 | 0,413 |
| Pizzastrudel | 3,1 % (2) | 2,5 % (10) | 1,27 | 0,498 |
| Nudel mit Käsesoße | 7,8 % (5) | 6,4 % (26) | 1,23 | 0,413 |
| Aglio olio | 6,2 % (4) | 6,1 % (25) | 1,02 | 0,567 |
| Lasagne | 4,7 % (3) | 4,9 % (20) | 0,96 | 0,620 |
| Arrabbiata | 6,2 % (4) | 6,9 % (28) | 0,91 | 0,647 |
| Gnocchi mit Tomatensoße | 3,1 % (2) | 3,4 % (14) | 0,91 | 0,659 |

**Beilage** (Fastentage n=64, sonst n=409; Gerichte mit ≥ 2 Fastentagen):

| Gericht | Fastenzeit | sonst | Lift | p |
|---|---|---|---|---|
| Salzkartoffeln | 4,7 % (3) | 2,0 % (8) | 2,40 | 0,178 |
| Kartoffelgratin | 9,4 % (6) | 4,6 % (19) | 2,02 | 0,112 |
| Plent | 7,8 % (5) | 4,2 % (17) | 1,88 | 0,168 |
| Röstkartoffeln | 4,7 % (3) | 2,7 % (11) | 1,74 | 0,292 |
| Kartoffelsalat | 10,9 % (7) | 7,6 % (31) | 1,44 | 0,249 |
| Püree | 12,5 % (8) | 9,5 % (39) | 1,31 | 0,300 |
| Kroketten | 6,2 % (4) | 5,9 % (24) | 1,07 | 0,536 |
| Reis | 20,3 % (13) | 22,5 % (92) | 0,90 | 0,677 |
| Spatzlen | 9,4 % (6) | 10,5 % (43) | 0,89 | 0,666 |
| Pommes | 7,8 % (5) | 13,7 % (56) | 0,57 | 0,929 |
| Ofenkartoffeln | 3,1 % (2) | 9,0 % (37) | 0,35 | 0,976 |

### Sommer (Jun–Aug) vs Winter (Dez–Feb)

**Vorspeise** (Sommertage n=106, Wintertage n=103):

| Gericht | Sommer | Winter | p (zweiseitig) |
|---|---|---|---|
| Nudel mit Pesto | 5,7 % (6) | 1,9 % (2) | 0,308 |
| Hirten | 8,5 % (9) | 4,9 % (5) | 0,456 |
| Lasagne | 4,7 % (5) | 1,9 % (2) | 0,477 |
| Tortellini mit Schinken-Rahm | 4,7 % (5) | 1,9 % (2) | 0,477 |
| Gnocchi mit Tomatensoße | 3,8 % (4) | 1,9 % (2) | 0,715 |
| Aglio olio | 6,6 % (7) | 4,9 % (5) | 0,814 |
| Fleischcannelloni | 0,0 % (0) | 1,9 % (2) | 0,486 |
| Pizzastrudel | 1,9 % (2) | 3,9 % (4) | 0,661 |
| Spinatspatzlen | 2,8 % (3) | 4,9 % (5) | 0,695 |
| Nudel mit Thunfischsoße | 5,7 % (6) | 7,8 % (8) | 0,749 |
| Käseknödel | 0,9 % (1) | 3,9 % (4) | 0,357 |
| Nudel mit Ragu | 4,7 % (5) | 7,8 % (8) | 0,546 |

Signifikant (p < 0,05): _keine_

**Hauptspeise** (Sommertage n=106, Wintertage n=103):

| Gericht | Sommer | Winter | p (zweiseitig) |
|---|---|---|---|
| Truthahnschnitzel | 10,4 % (11) | 4,9 % (5) | 0,232 |
| Schweinsschnitzel | 8,5 % (9) | 4,9 % (5) | 0,456 |
| Rindsschnitzel | 2,8 % (3) | 0,0 % (0) | 0,261 |
| Schweinsschnitzel mit Kräuterrahmsoße | 1,9 % (2) | 0,0 % (0) | 0,514 |
| Vitello tonnato | 1,9 % (2) | 0,0 % (0) | 0,514 |
| Cordon Bleu | 3,8 % (4) | 1,9 % (2) | 0,715 |
| Gekochtes Rindfleisch | 0,0 % (0) | 1,9 % (2) | 0,486 |
| Hackbraten | 0,0 % (0) | 1,9 % (2) | 0,486 |
| Zigeunerschnitzel | 1,9 % (2) | 3,9 % (4) | 0,661 |
| Hauswurst | 2,8 % (3) | 4,9 % (5) | 0,695 |
| Hühnerbrust | 5,7 % (6) | 7,8 % (8) | 0,749 |
| Truthahngeschnetzeltes | 4,7 % (5) | 8,7 % (9) | 0,393 |

Signifikant (p < 0,05): _keine_

**Beilage** (Sommertage n=106, Wintertage n=103):

| Gericht | Sommer | Winter | p (zweiseitig) |
|---|---|---|---|
| Ofenkartoffeln | 12,3 % (13) | 5,8 % (6) | 0,187 |
| Pommes | 17,0 % (18) | 12,6 % (13) | 0,524 |
| Bratkartoffeln | 2,8 % (3) | 1,0 % (1) | 0,647 |
| Kartoffelsalat | 9,4 % (10) | 7,8 % (8) | 0,863 |
| Röstinchen | 0,9 % (1) | 0,0 % (0) | 1,000 |
| Röstkartoffeln | 3,8 % (4) | 2,9 % (3) | 1,000 |
| Kroketten | 4,7 % (5) | 5,8 % (6) | 0,961 |
| Kartoffelgratin | 3,8 % (4) | 5,8 % (6) | 0,719 |
| Spatzlen | 8,5 % (9) | 10,7 % (11) | 0,774 |
| Salzkartoffeln | 0,0 % (0) | 2,9 % (3) | 0,239 |
| Kartoffelstampf | 0,9 % (1) | 3,9 % (4) | 0,357 |
| Plent | 2,8 % (3) | 5,8 % (6) | 0,480 |

Signifikant (p < 0,05): _keine_

### Monate (Anteil der servierten Tage, Top 10)

**Vorspeise** (Tage je Monat: Jan 30, Feb 40, Mär 42, Apr 34, Mai 39, Jun 39, Jul 45, Aug 22, Sep 43, Okt 49, Nov 56, Dez 33)

| Gericht | Jan | Feb | Mär | Apr | Mai | Jun | Jul | Aug | Sep | Okt | Nov | Dez |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Arrabbiata | 10 | 8 | 5 | 6 | 5 | 8 | 7 | 9 | 7 | 4 | 7 | 9 |
| Nudel mit Käsesoße | 7 | 8 | 7 | 3 | 10 | 10 | 4 | 5 | 7 | 10 | 4 | 3 |
| Hirten | · | 8 | 7 | 3 | 8 | 8 | 7 | 14 | 9 | 6 | 4 | 6 |
| Aglio olio | 10 | · | 7 | 6 | 5 | 5 | 4 | 14 | 5 | 8 | 7 | 6 |
| Nudel mit Ragu | 7 | 8 | 5 | 9 | 5 | 3 | 9 | · | 7 | 6 | 5 | 9 |
| Nudel mit Thunfischsoße | 7 | 10 | 2 | 6 | 5 | 5 | 4 | 9 | 2 | 8 | 5 | 6 |
| Nudel Mammarosa | 3 | 5 | 5 | 3 | 3 | 8 | 4 | 5 | 7 | 4 | 7 | 9 |
| Schlutzer | 7 | 2 | 7 | 3 | 8 | 3 | 9 | 5 | 5 | 6 | 2 | 6 |
| Lasagne | 3 | · | 5 | 6 | 8 | 5 | 7 | · | 5 | 8 | 5 | 3 |
| Tortellini mit Schinken-Rahm | 3 | 2 | 2 | 6 | 10 | 5 | 4 | 5 | 2 | 6 | 4 | · |

**Hauptspeise** (Tage je Monat: Jan 30, Feb 40, Mär 42, Apr 34, Mai 39, Jun 39, Jul 45, Aug 22, Sep 44, Okt 49, Nov 56, Dez 33)

| Gericht | Jan | Feb | Mär | Apr | Mai | Jun | Jul | Aug | Sep | Okt | Nov | Dez |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Hühnerbrust | 10 | 5 | 10 | 3 | 10 | 8 | 7 | · | 9 | 6 | 7 | 9 |
| Champignonschnitzel | 3 | 8 | 5 | 9 | 8 | 5 | 4 | 9 | 7 | 8 | 4 | 9 |
| Truthahngeschnetzeltes | 7 | 8 | 5 | 3 | 10 | 5 | 4 | 5 | 5 | 6 | 5 | 12 |
| Truthahnbraten | · | 5 | 10 | 9 | · | · | 4 | 14 | 7 | 6 | 9 | 3 |
| Truthahnschnitzel | 7 | 2 | 5 | 3 | 8 | 18 | 7 | 5 | 5 | 2 | 2 | 6 |
| Schweinsschopf | 7 | 8 | 2 | 6 | 3 | · | 9 | 9 | 5 | 6 | 5 | 6 |
| Wienerschnitzel | · | 10 | 2 | 3 | 5 | 3 | 9 | 5 | 9 | 6 | 4 | 6 |
| Schweinsfilet | 3 | 5 | 5 | 9 | 8 | 3 | 4 | · | 5 | 4 | 7 | 3 |
| Schweinsschnitzel | 3 | 5 | 2 | 3 | 3 | 8 | 9 | 9 | 2 | 4 | 5 | 6 |
| Leberkas | 7 | · | 2 | 6 | 5 | 5 | 4 | 5 | 5 | 6 | 5 | 3 |

**Beilage** (Tage je Monat: Jan 30, Feb 40, Mär 42, Apr 34, Mai 39, Jun 39, Jul 45, Aug 22, Sep 44, Okt 49, Nov 56, Dez 33)

| Gericht | Jan | Feb | Mär | Apr | Mai | Jun | Jul | Aug | Sep | Okt | Nov | Dez |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reis | 23 | 22 | 24 | 21 | 18 | 18 | 24 | 27 | 20 | 27 | 21 | 21 |
| Pommes | 13 | 12 | 10 | 12 | 13 | 15 | 18 | 18 | 11 | 16 | 7 | 12 |
| Spatzlen | 10 | 8 | 10 | 12 | 13 | 5 | 9 | 14 | 11 | 10 | 11 | 15 |
| Püree | 10 | 12 | 12 | 12 | 18 | 8 | 7 | 14 | 7 | 8 | 11 | 3 |
| Ofenkartoffeln | 3 | 8 | 2 | 6 | 5 | 13 | 13 | 9 | 14 | 8 | 9 | 6 |
| Kartoffelsalat | 3 | 10 | 5 | 9 | 8 | 13 | 9 | 5 | 9 | 8 | 7 | 9 |
| Kroketten | 7 | 8 | 7 | 6 | 3 | 8 | 2 | 5 | 7 | 6 | 9 | 3 |
| Kartoffelgratin | 3 | 8 | 10 | 6 | 8 | 5 | 4 | · | 2 | 4 | 5 | 6 |
| Plent | 7 | 2 | 7 | 6 | 3 | 3 | 4 | · | 5 | 4 | 5 | 9 |
| Röstkartoffeln | 3 | 2 | 2 | 6 | 3 | 8 | 2 | · | 2 | 2 | 2 | 3 |

### Weihnachtszeit (1.–23. Dezember)

- **Vorspeise** (Dezembertage n=33): Fleischcannelloni 2× (6 % vs 0 % sonst, p = 0,014); Pizzastrudel 2× (6 % vs 2 % sonst, p = 0,203); Nudel Mammarosa 3× (9 % vs 5 % sonst, p = 0,253); Nudel mit Ragu 3× (9 % vs 6 % sonst, p = 0,331)
- **Hauptspeise** (Dezembertage n=33): Hauswurst 3× (9 % vs 3 % sonst, p = 0,082); Zwiebelrostbraten 2× (6 % vs 2 % sonst, p = 0,229); Truthahngeschnetzeltes 4× (12 % vs 6 % sonst, p = 0,140); Hühnerhaxlen 2× (6 % vs 4 % sonst, p = 0,361)
- **Beilage** (Dezembertage n=33): Kartoffelstampf 2× (6 % vs 2 % sonst, p = 0,126); Plent 3× (9 % vs 4 % sonst, p = 0,195); Spatzlen 5× (15 % vs 10 % sonst, p = 0,255)
- Letztes Menü vor Weihnachten 2024 (19.12.): Lasagne / Truthahngeschnetzeltes / Spatzlen
- Letztes Menü vor Weihnachten 2025 (19.12.): Nudel Mammarosa / Cordon Bleu / Kartoffelsalat
- Letztes Menü vor Weihnachten 2026 (09.12.): Nudel mit Ragu / Wienerschnitzel / Kartoffelsalat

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
| Vorspeise | Tortellini mit Schinken-Rahm | ↑ | 3,6 % | 5,5 % |
| Vorspeise | Gnocchi mit Tomatensoße | ↑ | 2,7 % | 4,6 % |
| Vorspeise | Lasagne | ↑ | 4,1 % | 5,5 % |
| Vorspeise | Hirten | ↑ | 5,9 % | 6,8 % |
| Vorspeise | Nudel mit Pesto | ↑ | 3,2 % | 4,1 % |
| Vorspeise | Spinatspatzlen | ↓ | 4,5 % | 2,3 % |
| Vorspeise | Nudel mit Thunfischsoße | ↓ | 6,4 % | 5,0 % |
| Vorspeise | Amatriciana | ↓ | 4,5 % | 3,7 % |
| Vorspeise | Nudel mit Ragu | ↓ | 6,4 % | 5,5 % |
| Vorspeise | Aglio olio | ↓ | 6,8 % | 5,9 % |
| Hauptspeise | Sparerips | ↑ | 0,5 % | 2,7 % |
| Hauptspeise | Cordon Bleu | ↑ | 2,3 % | 3,7 % |
| Hauptspeise | Currywurst | ↑ | 1,4 % | 2,7 % |
| Hauptspeise | Rindsschnitzel | ↑ | 0,5 % | 1,8 % |
| Hauptspeise | Hühnerhaxlen | ↑ | 3,2 % | 4,1 % |
| Hauptspeise | Schweinskotelett | ↓ | 5,4 % | 1,4 % |
| Hauptspeise | Truthahnschnitzel | ↓ | 7,2 % | 3,7 % |
| Hauptspeise | Pizzaiolaschnitzel | ↓ | 1,8 % | 0,0 % |
| Hauptspeise | Schweinsschnitzel | ↓ | 5,9 % | 4,1 % |
| Hauptspeise | Champignonschnitzel | ↓ | 7,2 % | 5,5 % |
| Beilage | Wedges | ↑ | 0,0 % | 3,7 % |
| Beilage | Spatzlen | ↑ | 8,1 % | 11,4 % |
| Beilage | Kartoffelsalat | ↑ | 6,8 % | 10,0 % |
| Beilage | Bratkartoffeln | ↑ | 0,5 % | 2,3 % |
| Beilage | Pommes | ↑ | 12,7 % | 13,7 % |
| Beilage | Ofenkartoffeln | ↓ | 10,4 % | 5,5 % |
| Beilage | Reis | ↓ | 24,4 % | 20,1 % |
| Beilage | Kartoffelgratin | ↓ | 7,2 % | 3,7 % |
| Beilage | Plent | ↓ | 5,4 % | 4,1 % |
| Beilage | Röstkartoffeln | ↓ | 3,2 % | 2,3 % |

### Gewichtung nach Aktualität

Mittlerer Log-Loss einer reinen Häufigkeitsprognose für jeden Tag 2026 (nur Vergangenheit, Gewicht 0,5^(Alter/Halbwertszeit), Glättung 0,5; kleiner = besser). Zeigt, ob jüngere Menüs mehr zählen sollten (Refraktärzeit und Wochentag sind hier bewusst nicht enthalten).

| Kategorie | 30 T | 60 T | 90 T | 180 T | 365 T | ∞ (ungewichtet) |
|---|---|---|---|---|---|---|
| Vorspeise | 3,777 | 3,631 | 3,574 | 3,530 | 3,525 | 3,542 |
| Hauptspeise | 3,755 | 3,663 | 3,630 | 3,609 | 3,613 | 3,634 |
| Beilage | 2,647 | 2,586 | 2,569 | 2,565 | 2,574 | 2,593 |

Aktualitätsgewichtung: beste Halbwertszeit (Log-Loss, Tage) – Vorspeise 365, Hauptspeise 180, Beilage 180.

### Anteile je Jahr (Top-Gerichte)

**Vorspeise**

| Gericht | 2024 | 2025 | 2026 |
|---|---|---|---|
| Arrabbiata | 6,1 % | 7,3 % | 6,4 % |
| Nudel mit Käsesoße | 3,0 % | 6,8 % | 6,9 % |
| Hirten | 6,1 % | 5,9 % | 6,9 % |
| Aglio olio | 3,0 % | 6,8 % | 5,9 % |
| Nudel mit Ragu | 9,1 % | 6,4 % | 5,5 % |
| Nudel mit Thunfischsoße | 6,1 % | 6,4 % | 5,0 % |
| Nudel Mammarosa | 6,1 % | 5,0 % | 5,5 % |
| Schlutzer | 3,0 % | 5,5 % | 5,0 % |
| Lasagne | 6,1 % | 4,1 % | 5,5 % |
| Tortellini mit Schinken-Rahm | 0,0 % | 3,6 % | 5,5 % |
| Amatriciana | 3,0 % | 4,5 % | 3,6 % |
| Nudel mit Pesto | 3,0 % | 3,2 % | 4,1 % |
| Gnocchi mit Tomatensoße | 0,0 % | 2,7 % | 4,6 % |
| Spinatspatzlen | 3,0 % | 4,5 % | 2,3 % |
| Pizzastrudel | 3,0 % | 2,3 % | 2,7 % |

**Hauptspeise**

| Gericht | 2024 | 2025 | 2026 |
|---|---|---|---|
| Hühnerbrust | 6,1 % | 7,2 % | 7,3 % |
| Champignonschnitzel | 6,1 % | 7,2 % | 5,5 % |
| Truthahngeschnetzeltes | 6,1 % | 5,9 % | 6,4 % |
| Truthahnbraten | 12,1 % | 5,0 % | 5,0 % |
| Truthahnschnitzel | 6,1 % | 7,2 % | 3,6 % |
| Schweinsschopf | 9,1 % | 5,0 % | 5,0 % |
| Wienerschnitzel | 3,0 % | 5,4 % | 5,5 % |
| Schweinsfilet | 6,1 % | 5,4 % | 4,1 % |
| Schweinsschnitzel | 3,0 % | 5,9 % | 4,1 % |
| Leberkas | 6,1 % | 4,5 % | 4,1 % |
| Chilli con carne | 0,0 % | 4,5 % | 3,6 % |
| Hühnerhaxlen | 6,1 % | 3,2 % | 4,1 % |
| Schweinskotelett | 6,1 % | 5,4 % | 1,4 % |
| Hauswurst | 3,0 % | 3,2 % | 3,2 % |
| Cordon Bleu | 0,0 % | 2,3 % | 3,6 % |

**Beilage**

| Gericht | 2024 | 2025 | 2026 |
|---|---|---|---|
| Reis | 21,2 % | 24,4 % | 20,1 % |
| Pommes | 9,1 % | 12,7 % | 13,7 % |
| Spatzlen | 18,2 % | 8,1 % | 11,4 % |
| Püree | 6,1 % | 10,0 % | 10,5 % |
| Ofenkartoffeln | 12,1 % | 10,4 % | 5,5 % |
| Kartoffelsalat | 3,0 % | 6,8 % | 10,1 % |
| Kroketten | 6,1 % | 6,3 % | 5,5 % |
| Kartoffelgratin | 3,0 % | 7,2 % | 3,6 % |
| Plent | 3,0 % | 5,4 % | 4,1 % |
| Röstkartoffeln | 6,1 % | 3,2 % | 2,3 % |
| Salzkartoffeln | 3,0 % | 2,3 % | 2,3 % |
| Kartoffelstampf | 6,1 % | 1,4 % | 1,8 % |
| Wedges | 0,0 % | 0,0 % | 3,6 % |
| Bratkartoffeln | 0,0 % | 0,4 % | 2,3 % |
| Röstinchen | 0,0 % | 0,0 % | 1,8 % |

## 7. Spieler

Punkte = Neuberechnung der Engine (`tips.points`; identisch mit dem Excel bis auf dokumentierte manuelle Korrekturen). Nur servierte Tage vor dem Stichtag. „Alles falsch“ = 0 Punkte, „Alles richtig“ = 3 Punkte.

| Jahr | Spieler | Tage | Punkte | P./Tag | Alles falsch | Alles richtig | V | H | B | R4-Verstöße | Abw. Excel |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026 | Lorenz | 23 | 7,0 | 0,304 | 12 (52 %) | 0 | 4 % | 13 % | 39 % | 0 | 0 |
| 2026 | Andreas | 210 | 59,5 | 0,283 | 133 (63 %) | 0 | 10 % | 11 % | 25 % | 2 | 1 |
| 2026 | Johannes Paul III | 204 | 57,5 | 0,282 | 136 (67 %) | 3 | 9 % | 12 % | 24 % | 1 | 0 |
| 2026 | Johannes | 203 | 57,0 | 0,281 | 127 (63 %) | 1 | 8 % | 11 % | 28 % | 5 | 0 |
| 2026 | Noah | 213 | 52,5 | 0,246 | 147 (69 %) | 1 | 8 % | 9 % | 24 % | 3 | 0 |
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
| 2026 | Andreas | Nudel mit Käsesoße 23, Spinatspatzlen 20, Lasagne 18 | Wienerschnitzel 30, Champignonschnitzel 24, Currywurst 21 | Pommes 58, Reis 40, Kartoffelsalat 28 |
| 2026 | Johannes Paul III | Hirten 20, Nudel mit Käsesoße 19, Amatriciana 17 | Champignonschnitzel 20, Wienerschnitzel 20, Hühnerbrust 19 | Reis 51, Pommes 29, Kartoffelsalat 26 |
| 2026 | Johannes | Amatriciana 26, Carbonara 26, Hirten 21 | Wienerschnitzel 33, Champignonschnitzel 26, Hühnerhaxlen 20 | Pommes 53, Reis 47, Kartoffelsalat 22 |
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
| Vorspeise | 13,4 % (n=396) | 7,1 % (n=1125) |
| Hauptspeise | 11,3 % (n=503) | 8,0 % (n=1019) |
| Beilage | 29,2 % (n=917) | 10,8 % (n=603) |

| Kategorie | 1–2 AT | 3–5 AT | 6–10 AT | 11–20 AT | 21–40 AT | > 40 AT | nie serviert |
|---|---|---|---|---|---|---|---|
| Vorspeise | 0,0 % (12) | 3,3 % (60) | 6,6 % (316) | 11,7 % (605) | 10,0 % (309) | 4,2 % (168) | 2,0 % (51) |
| Hauptspeise | 0,0 % (9) | 4,3 % (94) | 4,7 % (321) | 11,0 % (618) | 11,7 % (307) | 8,7 % (103) | 10,0 % (70) |
| Beilage | 25,8 % (89) | 28,4 % (500) | 21,8 % (413) | 17,6 % (329) | 14,7 % (116) | 4,8 % (62) | 0,0 % (11) |

- Vorspeise: Top-5-Tipps treffen 13,4 % vs 7,1 % (besser, Faktor 1,88).
- Hauptspeise: Top-5-Tipps treffen 11,3 % vs 8,0 % (besser, Faktor 1,41).
- Beilage: Top-5-Tipps treffen 29,2 % vs 10,8 % (besser, Faktor 2,71).

→ Tipps auf Gerichte, die erst vor 1–5 Arbeitstagen serviert wurden, treffen bei der Vorspeise nur 2,8 % (n=72) gegenüber 9,0 % sonst; Hauptspeise 3,9 % vs 9,5 %; Beilage 28,0 % vs 18,0 %.

### Strategie-Kennzahlen je Spieler und Jahr

Top-5-Anteil = Anteil der Tipps auf die 5 bis dahin häufigsten Gerichte; Vielfalt = mittlere Entropie der eigenen Tipps (bit); kürzlich = Anteil der Tipps auf Gerichte der letzten 5 Arbeitstage.

| Jahr | Spieler | P./Tag | Rang | Top-5-Anteil | Vielfalt | kürzlich |
|---|---|---|---|---|---|---|
| 2026 | Lorenz | 0,304 | 1 | 45 % | 3,17 | 17 % |
| 2026 | Andreas | 0,283 | 2 | 40 % | 3,71 | 16 % |
| 2026 | Johannes Paul III | 0,282 | 3 | 45 % | 3,90 | 19 % |
| 2026 | Johannes | 0,281 | 4 | 39 % | 3,82 | 15 % |
| 2026 | Noah | 0,246 | 5 | 50 % | 3,52 | 18 % |
| 2025 | Noah | 0,242 | 1 | 36 % | 3,80 | 16 % |
| 2025 | Andreas | 0,222 | 2 | 35 % | 3,91 | 15 % |
| 2025 | Johannes | 0,187 | 3 | 36 % | 3,89 | 19 % |
| 2024 | Johannes | 0,222 | 1 | 25 % | 3,19 | 11 % |
| 2024 | Andreas | 0,191 | 2 | 26 % | 3,46 | 7 % |
| 2024 | Noah | 0,103 | 3 | 30 % | 3,25 | 10 % |

Korrelation mit Punkten/Tag über 7 Spieler-Jahre mit ≥ 100 Tagen (sehr kleine Stichprobe, nur Hinweis): Top-5-Anteil r=0,43, Vielfalt r=-0,22, kürzlich r=-0,21, V-Trefferquote r=0,33. Die Vorspeise zählt doppelt so viel wie H oder B (1 vs 0,5 Punkte); über die Spieler-Jahre erklärt die V-Trefferquote die Rangfolge aber nur schwach.

### Notizen je Spieler

- **Lorenz 2026**: 0,30 Punkte/Tag (Rang 1/5 in 2026). Top-5-Anteil der Tipps 45 %, Vielfalt 3,2 bit, 17 % Tipps auf Gerichte, die in den letzten 5 Arbeitstagen serviert wurden. Stärkste Kategorie: Beilage (39 % Treffer).
- **Andreas 2026**: 0,28 Punkte/Tag (Rang 2/5 in 2026). Top-5-Anteil der Tipps 40 %, Vielfalt 3,7 bit, 16 % Tipps auf Gerichte, die in den letzten 5 Arbeitstagen serviert wurden. Stärkste Kategorie: Beilage (25 % Treffer). Regel-4-Verstöße: 2.
- **Johannes Paul III 2026**: 0,28 Punkte/Tag (Rang 3/5 in 2026). Top-5-Anteil der Tipps 45 %, Vielfalt 3,9 bit, 19 % Tipps auf Gerichte, die in den letzten 5 Arbeitstagen serviert wurden. Stärkste Kategorie: Beilage (24 % Treffer). Regel-4-Verstöße: 1.
- **Johannes 2026**: 0,28 Punkte/Tag (Rang 4/5 in 2026). Top-5-Anteil der Tipps 39 %, Vielfalt 3,8 bit, 15 % Tipps auf Gerichte, die in den letzten 5 Arbeitstagen serviert wurden. Stärkste Kategorie: Beilage (28 % Treffer). Regel-4-Verstöße: 5.
- **Noah 2026**: 0,25 Punkte/Tag (Rang 5/5 in 2026). Top-5-Anteil der Tipps 50 %, Vielfalt 3,5 bit, 18 % Tipps auf Gerichte, die in den letzten 5 Arbeitstagen serviert wurden. Stärkste Kategorie: Beilage (24 % Treffer). Regel-4-Verstöße: 3.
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

