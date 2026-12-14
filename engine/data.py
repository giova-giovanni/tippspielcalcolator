"""Shared data access for every engine module.

>>> ds = load_dataset()
>>> ds.served            # served menus, chronological (Menu objects)
>>> ds.tips_of("Johannes Paul III")
>>> ds.norm.options("Pommes / Kartoffelsalat", "beilage")
"""
from __future__ import annotations

import datetime as dt
from dataclasses import dataclass, field

from . import CATEGORIES
from .config import MENUS_CSV, TIPS_CSV, load_config
from .dates import is_lent, public_holidays, season_end, season_start, to_date
from .normalize import Normalizer, clean
from .rules import R4, score_tip

BRIDGE = "bridge"          # source of what config "bridge_days" adds (never written to menus.csv)
BRIDGE_MIN_HISTORY = 20    # served menus needed before a bridge day to assume any dish


def _iso_day(x) -> dt.date | None:
    if isinstance(x, dt.date) and not isinstance(x, dt.datetime):
        return x
    try:
        return dt.date.fromisoformat(x.strip()) if isinstance(x, str) else None
    except ValueError:
        return None


@dataclass
class Menu:
    date: dt.date
    status: str                                   # served | free | unknown | pending
    raw: list[str]                                # [V, H, B] as written
    options: dict[str, list[str]] = field(default_factory=dict)   # cat -> canonical options (first = primary)
    source: str = ""

    @property
    def primary(self) -> dict[str, str]:
        return {c: (self.options[c][0] if self.options.get(c) else "") for c in CATEGORIES}

    @property
    def lent(self) -> bool:
        return is_lent(self.date)

    @property
    def weekday(self) -> int:
        return self.date.weekday()


@dataclass
class Tip:
    date: dt.date
    player: str
    raw: list[str]
    options: dict[str, list[str]] = field(default_factory=dict)
    points_sheet: float | None = None
    points: float | None = None                    # recomputed by the engine
    hits: dict[str, bool] = field(default_factory=dict)
    source: str = ""

    @property
    def is_adjustment(self) -> bool:
        """Points without any dish: start points of a player joining mid-season or a correction."""
        return not any(self.raw)


@dataclass
class Dataset:
    menus: list[Menu]
    tips: list[Tip]
    norm: Normalizer
    config: dict

    def __post_init__(self):
        self.menus.sort(key=lambda m: m.date)
        self.tips.sort(key=lambda t: (t.date, t.player))
        # bridge days (config "bridge_days"): the company is closed – no game, no tip – but the canteen
        # cooks. A bridge day without a row gets a "Frei" row here (game view; not written to the CSV)
        self.bridge_days = self._bridge_days({m.date: m for m in self.menus})
        extra = [Menu(d, "free", ["", "", ""], {c: [] for c in CATEGORIES}, BRIDGE)
                 for d in sorted(self.bridge_days - {m.date for m in self.menus})]
        if extra:
            self.menus = sorted(self.menus + extra, key=lambda m: m.date)
        self.menus_by_date = {m.date: m for m in self.menus}
        # no lunch: rows "Frei" + calendar days without a row (winter break before the season start
        # and after its end, public holidays, configured breaks) – a row always wins. Bridge days are
        # no game days (is_game_day, r4) but the kitchen works: not free for the model's calendar.
        self.free_days = (({m.date for m in self.menus if m.status == "free"}
                           | (self._closed_days() - set(self.menus_by_date))) - self.bridge_days)
        # what the model learns from: the served menus + the dishes assumed on bridge days
        self.bridge = self._assume_bridge_menus()
        self.served = sorted([m for m in self.menus if m.status == "served"]
                             + [b["menu"] for b in self.bridge.values() if b["menu"] is not None],
                             key=lambda m: m.date)
        seen = []
        for t in self.tips:
            if t.player not in seen:
                seen.append(t.player)
        self.players = seen
        self.me = self.config.get("me", "")

    def _closed_days(self) -> set[dt.date]:
        """Mon–Fri days without lunch by the calendar, for every year of the data and the next one:

        * the winter break: before the season start (config ``season_start_mmdd``, first Monday on
          or after it) and after the season end (``season_end_mmdd``);
        * public holidays (config ``public_holidays_free``, default true);
        * the config ``breaks``: ``[{"from": "YYYY-MM-DD", "to": "YYYY-MM-DD"}]`` (inclusive), e.g. a
          summer break that is not in the sheet yet.
        """
        cfg = self.config
        out: set[dt.date] = set()
        if self.menus:
            for y in range(self.menus[0].date.year, self.menus[-1].date.year + 2):
                start, end = self.season(y)
                d = dt.date(y, 1, 1)
                while d <= dt.date(y, 12, 31):
                    if d < start or d > end:
                        out.add(d)
                    d += dt.timedelta(days=1)
                if cfg.get("public_holidays_free", True):
                    out |= public_holidays(y)
        for b in cfg.get("breaks") or []:
            a, z = (to_date(b.get("from")), to_date(b.get("to"))) if isinstance(b, dict) else (None, None)
            if a is None or z is None or z < a or (z - a).days > 366:
                print(f"config.json: Pause {b!r} ignoriert (erwartet {{\"from\": \"JJJJ-MM-TT\", \"to\": \"JJJJ-MM-TT\"}})")
                continue
            out |= {a + dt.timedelta(days=i) for i in range((z - a).days + 1)}
        return {d for d in out if d.weekday() < 5}

    def _bridge_days(self, rows: dict) -> set[dt.date]:
        """Config ``bridge_days``: Mon–Fri days on which the company is closed – no game, no tip – while
        the canteen cooks as usual, e.g. ``["2026-12-07"]`` (the Monday before the holiday of 8.12.);
        ranges ``{"from": "YYYY-MM-DD", "to": "YYYY-MM-DD"}`` (inclusive) work too. Only days with a row
        "Frei" or without a row: a row with a menu, or one still open, wins (as for ``breaks``)."""
        out: set[dt.date] = set()
        for b in self.config.get("bridge_days") or []:
            a, z = (_iso_day(b.get("from")), _iso_day(b.get("to"))) if isinstance(b, dict) else (_iso_day(b),) * 2
            if a is None or z is None or z < a or (z - a).days > 366:
                print(f"config.json: Brückentag {b!r} ignoriert (erwartet \"JJJJ-MM-TT\" oder "
                      f"{{\"from\": \"JJJJ-MM-TT\", \"to\": \"JJJJ-MM-TT\"}})")
                continue
            out |= {a + dt.timedelta(days=i) for i in range((z - a).days + 1)}
        return {d for d in out if d.weekday() < 5 and (d not in rows or rows[d].status == "free")}

    def _assume_bridge_menus(self) -> dict[dt.date, dict]:
        """Bridge days: every dish the model gives ``p >= bridge_min_p`` (config, default 0.5) counts as
        served; the other categories stay unknown. The day is a working day of the kitchen either way.

        Nobody of us ate there, so the menu is unknown – but a very likely dish was most probably
        served (Reis on Monday 7.12.2026, p 0.54). Without it the model took the dish for "due" and
        recommended it day after day (Reis on 9., 10., 11. and 14.12.2026). Model: the heuristic with
        the parameters of data/model_params.json (the fast Bayesian part of the site's ensemble),
        trained on the served menus before the day and the dishes assumed on earlier bridge days.

        -> ``{date: {"menu": Menu | None, "top": {cat: [dish, p]}, "min_p": float}}`` (``top`` = the most
        likely dish per category; empty with less than BRIDGE_MIN_HISTORY served menus before the day).
        """
        if not self.bridge_days:
            return {}
        from . import model as M   # only needed when there are bridge days

        try:
            min_p = float(self.config.get("bridge_min_p", 0.5))
        except (TypeError, ValueError):
            min_p = 0.5
        if not 0 < min_p <= 1:
            min_p = 0.5
        _, params = M.load_params()
        cal = M.WorkCalendar(self.workdays(), self.free_days)
        real = [m for m in self.menus if m.status == "served"]
        assumed: list[Menu] = []
        out: dict[dt.date, dict] = {}
        for d in sorted(self.bridge_days):
            hist = sorted((m for m in real + assumed if m.date < d), key=lambda m: m.date)
            top: dict[str, list] = {}
            if len(hist) >= BRIDGE_MIN_HISTORY:
                probs = M.Predictor("heuristic", params, self.norm, cal).fit(hist).predict(d)
                for c in CATEGORIES:
                    if probs.get(c):
                        dish, p = max(probs[c].items(), key=lambda kv: kv[1])
                        top[c] = [dish, round(float(p), 4)]
            opts = {c: [top[c][0]] if c in top and top[c][1] >= min_p else [] for c in CATEGORIES}
            menu = None
            if any(opts.values()):
                menu = Menu(d, "served", [(opts[c] or [""])[0] for c in CATEGORIES], opts, BRIDGE)
                assumed.append(menu)
            out[d] = {"menu": menu, "top": top, "min_p": min_p}
        return out

    def season(self, year: int) -> tuple[dt.date, dt.date]:
        """(first, last) possible game day of the season ``year`` (config season_start_mmdd /
        season_end_mmdd)."""
        cfg = self.config
        return (season_start(year, cfg.get("season_start_mmdd", "01-08")),
                season_end(year, cfg.get("season_end_mmdd", "12-23")))

    def is_game_day(self, d: dt.date) -> bool:
        """Mon–Fri, not free (row "Frei", or no row and winter break / holiday / configured break),
        no bridge day, not after the season end. A row before the season start counts (the data wins)."""
        if d.weekday() >= 5 or d in self.free_days or d in self.bridge_days:
            return False
        start, end = self.season(d.year)
        return d <= end and (d >= start or d in self.menus_by_date)

    def is_open(self, d: dt.date) -> bool:
        """A game day whose menu is not known yet (no row or a "pending" row)."""
        m = self.menus_by_date.get(d)
        return (m is None or m.status == "pending") and self.is_game_day(d)

    def tips_of(self, player: str) -> list[Tip]:
        return [t for t in self.tips if t.player == player]

    def tip_history(self, player: str, cat: str) -> dict[dt.date, list[str]]:
        """date -> canonical options of ``player``'s tips in ``cat`` (for rule 4)."""
        return {t.date: t.options.get(cat, []) for t in self.tips if t.player == player and t.options.get(cat)}

    def r4(self) -> R4:
        """Rule 4 counts game days: bridge days are free for it (nobody tips), unlike for the kitchen."""
        return R4.from_config(self.config, self.free_days | self.bridge_days)

    def workdays(self) -> list[dt.date]:
        """Every known working day of the kitchen, chronological: rows served / unknown / pending and
        the bridge days (no game, but the canteen cooks – the rotation goes on)."""
        return sorted({m.date for m in self.menus if m.status != "free"} | self.bridge_days)


def _read(path):
    import csv

    if not path.exists():
        return []
    with open(path, encoding="utf-8", newline="") as f:
        return [dict(r) for r in csv.DictReader(f)]


def _float(v):
    try:
        return None if v in (None, "") else float(v)
    except ValueError:
        return None


def load_dataset(menus_path=MENUS_CSV, tips_path=TIPS_CSV, config: dict | None = None,
                 aliases: dict | None = None) -> Dataset:
    cfg = config if config is not None else load_config()
    norm = Normalizer(aliases)
    mrows, trows = _read(menus_path), _read(tips_path)
    norm.fit({c: [r.get(c, "") for r in mrows] + [r.get(c, "") for r in trows] for c in CATEGORIES})
    aliases_p = cfg.get("player_aliases", {})
    menus = []
    for r in mrows:
        d = to_date(r.get("date"))
        if d is None:
            continue
        if d.weekday() >= 5:  # hand-edited weekend row: no game on Sat/Sun
            print(f"Warnung: Menüzeile am Wochenende ignoriert ({d})")
            continue
        raw = [clean(r.get(c, "")) for c in CATEGORIES]
        status = (r.get("status") or "").strip()
        if not status:  # hand-edited row without status
            if any(norm.is_free(x) for x in raw if x):
                status = "free"
            elif not any(raw):
                status = "pending"
            elif all(not x or norm.is_missing(x) for x in raw):
                status = "unknown"
            else:
                status = "served"
        opts = {c: norm.options(x, c) for c, x in zip(CATEGORIES, raw)} if status in ("served", "unknown") else {c: [] for c in CATEGORIES}
        menus.append(Menu(d, status, raw, opts, r.get("source", "")))
    by_date = {m.date: m for m in menus}
    scoring = cfg.get("scoring", {})
    canon_player: dict[str, str] = {}
    if cfg.get("me"):
        canon_player[cfg["me"].casefold()] = cfg["me"]
    for r in trows:  # prefer the spelling of the workbook rows
        name = aliases_p.get(clean(r.get("player")), clean(r.get("player")))
        if name and r.get("source") == "xlsx":
            canon_player.setdefault(name.casefold(), name)
    tips = []
    for r in trows:
        d = to_date(r.get("date"))
        player = clean(r.get("player"))
        if d is None or not player:
            continue
        player = aliases_p.get(player, player)
        player = canon_player.setdefault(player.casefold(), player)  # 'johannes paul iii' == 'Johannes Paul III'
        if d.weekday() >= 5:
            print(f"Warnung: Tipp am Wochenende ignoriert ({d}, {player})")
            continue
        raw = [clean(r.get(c, "")) for c in CATEGORIES]
        opts = {c: norm.options(x, c) for c, x in zip(CATEGORIES, raw)}
        t = Tip(d, player, raw, opts, _float(r.get("points_sheet")), None, {}, r.get("source", ""))
        m = by_date.get(d)
        if not any(raw):  # adjustment (start points / correction): the sheet value is the score
            if not t.points_sheet:
                continue
            t.points, t.hits = t.points_sheet, {}
        elif m and m.status in ("served", "unknown") and any(opts.values()):
            t.points, t.hits = score_tip(opts, m.options, d, norm, scoring)
        elif m and m.status in ("served", "unknown"):
            t.points, t.hits = 0.0, {c: False for c in CATEGORIES}
        tips.append(t)
    # one tip per (date, player); the workbook row wins over a website/manual duplicate
    uniq: dict[tuple, Tip] = {}
    for t in tips:
        k = (t.date, t.player)
        if k not in uniq or t.source == "xlsx" or uniq[k].source != "xlsx":
            uniq[k] = t
    return Dataset(menus, list(uniq.values()), norm, cfg)


def refresh_csvs(menus_path=MENUS_CSV, tips_path=TIPS_CSV) -> Dataset:
    """Rewrite derived columns (``*_norm``, ``points``) so hand edits stay consistent."""
    from .ingest import MENU_FIELDS, TIP_FIELDS, fmt_points, write_csv
    from .dates import WEEKDAYS_DE

    ds = load_dataset(menus_path, tips_path)
    mrows = []
    for m in ds.menus:
        if m.source == BRIDGE:   # "Frei" row made for a bridge day without a row: not data
            continue
        row = {"date": m.date.isoformat(), "year": m.date.year, "weekday": WEEKDAYS_DE[m.date.weekday()],
               "status": m.status, "source": m.source}
        for c, x in zip(CATEGORIES, m.raw):
            row[c] = x
            row[f"{c}_norm"] = " / ".join(m.options.get(c, []))
        mrows.append(row)
    write_csv(menus_path, MENU_FIELDS, mrows)
    trows = []
    for t in ds.tips:
        row = {"date": t.date.isoformat(), "player": t.player, "points": fmt_points(t.points),
               "points_sheet": fmt_points(t.points_sheet), "source": t.source}
        for c, x in zip(CATEGORIES, t.raw):
            row[c] = x
        trows.append(row)
    write_csv(tips_path, TIP_FIELDS, trows)
    return ds


if __name__ == "__main__":
    ds = refresh_csvs()
    print(f"{len(ds.menus)} Menüs ({len(ds.served)} serviert), {len(ds.tips)} Tipps, Spieler: {ds.players}")
