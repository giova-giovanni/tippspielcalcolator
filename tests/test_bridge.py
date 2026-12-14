"""Bridge days (config ``bridge_days``, engine/data.py): the company is closed – no game, no tip – but the
canteen cooks. 7.12.2026 (Monday before the holiday): the sheet said "Frei", so the model skipped the
day, took Reis (served almost every Monday) for "due" and recommended it on 9., 10. and 11.12. –
Reis never came. Now the day counts for the kitchen and the very likely dishes count as served.

Synthetic data, or the real data cut at a fixed day: a regular data update can never make these
tests fail (config passed explicitly, never read from data/config.json).
"""
from __future__ import annotations

import datetime as dt
import zoneinfo

import pytest

from engine import CATEGORIES, model as M, site
from engine.config import load_config
from engine.data import BRIDGE, Dataset, Menu, load_dataset, refresh_csvs
from engine.normalize import Normalizer
from engine.recommend import _target_day, as_of, build

D = dt.date
ROME = zoneinfo.ZoneInfo("Europe/Rome")
V = ["Lasagne", "Hirten", "Carbonara", "Arrabbiata", "Schlutzer", "Aglio olio", "Spinatknödel"]
H = ["Leberkas", "Gulasch", "Cordon Bleu", "Wienerschnitzel", "Hühnerbrust", "Hackbraten", "Currywurst", "Surfleisch"]
B = ["Pommes", "Püree", "Spatzlen", "Kartoffelsalat", "Kroketten", "Plent"]
BRIDGE_DAY, HOLIDAY, WED = D(2030, 10, 14), D(2030, 10, 15), D(2030, 10, 16)


def _menu(d, status="served", v="", h="", b="", source="form"):
    raw = [v, h, b] if status != "free" else ["Frei"] * 3
    opts = {"vorspeise": [v] if v else [], "hauptspeise": [h] if h else [], "beilage": [b] if b else []}
    return Menu(d, status, raw, opts if status == "served" else {c: [] for c in CATEGORIES}, source)


def _rows():
    """12 weeks to Fri 11.10.2030, Reis every Monday; then Mon 14.10. "Frei" (the bridge), Tue 15.10.
    "Frei" (the holiday), Wed–Fri open."""
    out, i, start = [], 0, D(2030, 7, 22)
    for w in range(12):
        for k in range(5):
            d = start + dt.timedelta(days=7 * w + k)
            out.append(_menu(d, v=V[i % len(V)], h=H[i % len(H)], b="Reis" if k == 0 else B[i % len(B)]))
            i += 1
    assert out[-1].date == D(2030, 10, 11)
    return out + [_menu(BRIDGE_DAY, "free", source="xlsx"), _menu(HOLIDAY, "free", source="xlsx")] + [
        _menu(D(2030, 10, d), "pending", source="xlsx") for d in (16, 17, 18)]


@pytest.fixture(scope="module")
def norm():
    return Normalizer()


def _ds(norm, rows=None, **cfg):
    return Dataset(list(rows if rows is not None else _rows()), [], norm, {"me": "Ich", **cfg})


def _p_reis(ds, day):
    _, params = M.load_params()
    pr = M.Predictor("heuristic", params, ds.norm, M.WorkCalendar(ds.workdays(), ds.free_days))
    return pr.fit([m for m in ds.served if m.date < day]).predict(day)["beilage"].get("Reis", 0.0)


def test_bridge_day_is_a_kitchen_day_but_no_game_day(norm):
    ds = _ds(norm, bridge_days=["2030-10-14"], bridge_min_p=0.3)
    assert ds.bridge_days == {BRIDGE_DAY}
    # kitchen: a working day of the model's calendar
    assert BRIDGE_DAY not in ds.free_days and BRIDGE_DAY in ds.workdays()
    assert HOLIDAY in ds.free_days and HOLIDAY not in ds.workdays()
    # game: no tip, no "open" day, free for rule 4, the row stays "Frei"
    assert not ds.is_game_day(BRIDGE_DAY) and not ds.is_open(BRIDGE_DAY)
    assert BRIDGE_DAY in ds.r4().free_days
    assert ds.menus_by_date[BRIDGE_DAY].status == "free"
    # Reis (every Monday) is the most likely Beilage: above 0.3 it counts as served
    b = ds.bridge[BRIDGE_DAY]
    assert b["top"]["beilage"][0] == "Reis" and b["top"]["beilage"][1] >= 0.3
    assumed = [m for m in ds.served if m.date == BRIDGE_DAY]
    assert len(assumed) == 1 and assumed[0].source == BRIDGE
    assert assumed[0].options["beilage"] == ["Reis"]
    assert all(not assumed[0].options[c] or b["top"][c][1] >= 0.3 for c in CATEGORIES)
    # the next game day is Wednesday, never the bridge day
    now = dt.datetime(2030, 10, 14, 9, 0, tzinfo=ROME)
    assert _target_day(ds, BRIDGE_DAY, now) == (WED, False)


def test_bridge_day_moves_the_forecast_of_the_next_days(norm):
    frei = _ds(norm)
    counted = _ds(norm, bridge_days=["2030-10-14"])                  # default 0.5: nothing assumed
    assumed = _ds(norm, bridge_days=["2030-10-14"], bridge_min_p=0.3)  # Reis assumed
    assert counted.bridge[BRIDGE_DAY]["menu"] is None
    assert len(counted.served) == len(frei.served) and len(assumed.served) == len(frei.served) + 1
    p_frei, p_counted, p_assumed = (_p_reis(x, WED) for x in (frei, counted, assumed))
    # as "Frei" the Monday disappears and Reis looks due on Wednesday; counted (and assumed) it is not
    assert p_frei > 0.2
    assert p_counted < p_frei and p_assumed < p_frei
    assert p_assumed < 0.6 * p_frei


def test_bridge_config_rows_and_csv(norm, tmp_path, monkeypatch):
    rows = _rows()
    cfg = {"bridge_days": ["2030-10-16", {"from": "2030-10-21", "to": "2030-10-22"}, "2030-10-19", "x",
                          {"from": "2030-10-25"}, 7, "2030-10-14"]}
    ds = _ds(norm, rows, **cfg)
    # a row with a menu or still open wins (16.10. pending), weekends drop out (19.10.), bad entries too;
    # 21.–22.10. have no row: a "Frei" row is made for them (game view), never written to menus.csv
    assert ds.bridge_days == {BRIDGE_DAY, D(2030, 10, 21), D(2030, 10, 22)}
    made = ds.menus_by_date[D(2030, 10, 21)]
    assert made.status == "free" and made.source == BRIDGE
    assert ds.is_open(D(2030, 10, 16)) and not ds.is_game_day(D(2030, 10, 21))
    assert {D(2030, 10, 21), D(2030, 10, 22)} <= set(ds.workdays())
    # the next game day after Friday 18.10. is Wednesday 23.10. (no tip on the bridge days without a row)
    now = dt.datetime(2030, 10, 18, 13, 0, tzinfo=ROME)
    assert _target_day(ds, D(2030, 10, 18), now)[0] == D(2030, 10, 23)

    # refresh_csvs keeps the CSV as it is: the bridge "Frei" stays, nothing is added
    header = "date,year,weekday,status,vorspeise,hauptspeise,beilage,vorspeise_norm,hauptspeise_norm,beilage_norm,source\n"
    (tmp_path / "menus.csv").write_text(header + "".join(
        f"{m.date},{m.date.year},x,{m.status},{m.raw[0]},{m.raw[1]},{m.raw[2]},,,,{m.source}\n" for m in rows), encoding="utf-8")
    (tmp_path / "tips.csv").write_text("date,player,vorspeise,hauptspeise,beilage,points,points_sheet,source\n", encoding="utf-8")
    monkeypatch.setattr("engine.data.load_config", lambda *a, **k: {"me": "Ich", **cfg})
    before = len(rows)
    ds2 = refresh_csvs(tmp_path / "menus.csv", tmp_path / "tips.csv")
    assert ds2.bridge_days == ds.bridge_days
    text = (tmp_path / "menus.csv").read_text(encoding="utf-8")
    assert len(text.strip().splitlines()) == before + 1
    assert "2030-10-21" not in text and BRIDGE not in text
    assert "2030-10-14,2030,Mo,free,Frei,Frei,Frei" in text


def test_site_marks_bridge_days(norm, monkeypatch):
    ds = _ds(norm, bridge_days=["2030-10-14", "2030-10-21"], bridge_min_p=0.3)
    out = {}
    monkeypatch.setattr(site, "write_site_json", lambda name, obj, *a, **k: out.__setitem__(name, obj))
    today = D(2030, 10, 16)
    site.run(ds, today=today, now=dt.datetime(2030, 10, 16, 9, 0, tzinfo=ROME))
    row = next(r for r in out["menus"]["rows"] if r["date"] == "2030-10-14")
    assert row["status"] == "free" and row["bridge"]["min_p"] == 0.3
    beil = next(x for x in row["bridge"]["dishes"] if x["cat"] == "beilage")
    assert beil["dish"] == "Reis" and beil["assumed"] is True
    assert "2030-10-21" in out["menus"]["free_days_ahead"]           # future bridge day: no game
    # counters and the autocomplete see the real menus only, not the assumed Reis
    assert out["meta"]["n_menus"] == 60 and out["meta"]["last_menu_date"] == "2030-10-11"
    assert "2030-10-14" not in out["menus"]["no_row_days"]


def test_december_2026_reis_no_longer_due_after_the_bridge():
    """Real data as of Wednesday 9.12.2026, 9:00 (later menus and tips hidden): as "Frei" the bridge
    Monday made Reis the tip (p ≈ 0.25); counted as a kitchen day with Reis assumed it is unlikely."""
    cfg = load_config()
    day, now = D(2026, 12, 9), dt.datetime(2026, 12, 9, 9, 0, tzinfo=ROME)
    p = {}
    for key, bridge in (("frei", []), ("bridge", ["2026-12-07"])):
        ds = as_of(load_dataset(config={**cfg, "bridge_days": bridge, "bridge_min_p": 0.5}), day)
        if bridge:
            assert ds.bridge[D(2026, 12, 7)]["menu"].options == {"vorspeise": [], "hauptspeise": [], "beilage": ["Reis"]}
        obj, _ = build(ds, day, now=now)
        assert obj["date"] == day.isoformat()
        p[key] = {a["dish"]: a["p"] for a in obj["alternatives"]["beilage"]}.get("Reis", 0.0)
        if key == "frei":
            assert obj["recommendation"]["beilage"]["dish"] == "Reis"     # what the site showed
        else:
            assert obj["recommendation"]["beilage"]["dish"] != "Reis"
    assert p["frei"] > 0.2 and p["bridge"] < 0.12
