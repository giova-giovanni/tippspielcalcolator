"""Season limits, winter break, holidays and breaks (engine/dates.py, Dataset in engine/data.py).

The last game day before Christmas is followed by weeks without lunch (2026: 18.12. → 11.01.2027).
Those days must never become a tip day nor a "missing menu". Synthetic data or the real data cut
at a fixed day: a regular data update can never make these tests fail.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # run with plain `pytest` too

import datetime as dt
import zoneinfo

import pytest

from engine import CATEGORIES, site
from engine.data import Dataset, Menu, load_dataset
from engine.dates import public_holidays, season_start
from engine.recommend import _target_day, as_of, build, missing_menus

D = dt.date
ROME = zoneinfo.ZoneInfo("Europe/Rome")
LAST_2026 = D(2026, 12, 18)          # last game day of 2026 (21.–23.12. free)
FIRST_2027 = D(2027, 1, 11)          # first game day of 2027 (first Monday from 8 January)


def _at(day: dt.date, hh: int, mm: int = 0) -> dt.datetime:
    return dt.datetime(day.year, day.month, day.day, hh, mm, tzinfo=ROME)


def test_season_start_is_first_monday_from_8_january():
    assert season_start(2025) == D(2025, 1, 13)      # as in the data
    assert season_start(2026) == D(2026, 1, 12)      # as in the data
    assert season_start(2027) == FIRST_2027
    assert season_start(2028) == D(2028, 1, 10)
    assert season_start(2027, "01-11") == FIRST_2027  # already a Monday
    assert season_start(2027, "01-12") == D(2027, 1, 18)


def test_public_holidays_2027():
    h = public_holidays(2027)
    assert D(2027, 3, 29) in h                       # Easter Monday
    assert D(2027, 5, 17) in h                       # Whit Monday (South Tyrol)
    assert {D(2027, 1, 1), D(2027, 1, 6), D(2027, 6, 2), D(2027, 12, 8)} <= h
    assert D(2027, 3, 30) not in h


def _free(d: dt.date) -> Menu:
    return Menu(d, "free", ["Frei", "Frei", "Frei"], {c: [] for c in CATEGORIES})


@pytest.fixture(scope="module")
def cut():
    """Real data as of 09.10.2026 morning (later menus pending, later tips removed), rows up to the
    last game day of 2026, then 21.–23.12. "Frei" as in the sheet – and no row after that."""
    snap = as_of(load_dataset(), D(2026, 10, 9))
    menus = [m for m in snap.menus if m.date <= LAST_2026] + [_free(D(2026, 12, d)) for d in (21, 22, 23)]
    return Dataset(menus, list(snap.tips), snap.norm, dict(snap.config))


def test_winter_break_days_are_free_and_rows_win(cut):
    for d in (D(2026, 12, 21), D(2026, 12, 24), D(2026, 12, 31), D(2027, 1, 1), D(2027, 1, 4), D(2027, 1, 8)):
        assert d in cut.free_days and not cut.is_game_day(d), d
    assert cut.is_game_day(FIRST_2027) and cut.is_open(FIRST_2027)
    assert not cut.is_game_day(D(2027, 1, 9))         # Saturday
    assert D(2027, 3, 29) in cut.free_days            # Easter Monday without a row
    # a served row in the break (canteen opened earlier) is a game day: the data wins
    early = Menu(D(2027, 1, 7), "served", ["Lasagne", "Leberkas", "Pommes"],
                 {"vorspeise": ["Lasagne"], "hauptspeise": ["Leberkas"], "beilage": ["Pommes"]})
    dsx = Dataset(list(cut.menus) + [early], [], cut.norm, cut.config)
    assert dsx.is_game_day(D(2027, 1, 7)) and not dsx.is_open(D(2027, 1, 7))
    assert D(2027, 1, 7) not in dsx.free_days


def test_season_config_keys(cut):
    cfg = dict(cut.config, season_start_mmdd="01-04", public_holidays_free=False,
               breaks=[{"from": "2027-08-09", "to": "2027-08-20"}, {"from": "bad"}, "x"])
    dsx = Dataset(list(cut.menus), [], cut.norm, cfg)
    assert dsx.season(2027) == (D(2027, 1, 4), D(2027, 12, 23))
    assert dsx.is_game_day(D(2027, 1, 4)) and not dsx.is_game_day(D(2027, 1, 1))
    assert D(2027, 3, 29) not in dsx.free_days        # holidays switched off
    assert {D(2027, 8, 9), D(2027, 8, 20)} <= dsx.free_days and D(2027, 8, 23) not in dsx.free_days


def test_target_day_through_the_winter_break(cut):
    assert _target_day(cut, LAST_2026, _at(LAST_2026, 11, 0)) == (LAST_2026, False)
    assert _target_day(cut, LAST_2026, _at(LAST_2026, 12, 30)) == (None, True)
    for d in (D(2026, 12, 21), D(2026, 12, 28), D(2026, 12, 31)):
        assert _target_day(cut, d, _at(d, 10, 0)) == (None, True), d
    for d, hh in ((D(2027, 1, 1), 10), (D(2027, 1, 4), 13), (D(2027, 1, 8), 13), (FIRST_2027, 9)):
        assert _target_day(cut, d, _at(d, hh)) == (FIRST_2027, False), d


def test_build_in_january_recommends_the_first_game_day(cut):
    d = D(2027, 1, 4)
    obj, week = build(cut, d, now=_at(d, 13, 0))
    assert obj["date"] == FIRST_2027.isoformat() and obj["season_over"] is False
    assert all(obj["recommendation"][c]["dish"] for c in CATEGORIES)
    assert week["week_start"] == FIRST_2027.isoformat()
    assert [x["status"] for x in week["days"]] == ["pending"] * 5
    # nothing of the break is "missing" (only real game days of December, still pending in the cut)
    miss = missing_menus(cut, FIRST_2027)
    assert miss and all(x <= LAST_2026.isoformat() for x in miss)


def test_site_publishes_season_and_days_without_a_row(tmp_path, monkeypatch):
    menus = ("date,year,weekday,status,vorspeise,hauptspeise,beilage,vorspeise_norm,hauptspeise_norm,beilage_norm,source\n"
             "2026-12-18,2026,Fr,served,Lasagne,Leberkas,Pommes,,,,form\n"
             "2026-12-21,2026,Mo,free,Frei,Frei,Frei,,,,form\n"
             "2026-12-22,2026,Di,free,Frei,Frei,Frei,,,,form\n"
             "2026-12-23,2026,Mi,free,Frei,Frei,Frei,,,,form\n"
             "2027-01-11,2027,Mo,served,Hirten,Gulasch,Reis,,,,form\n"
             "2027-01-12,2027,Di,served,Lasagne,Leberkas,Pommes,,,,form\n")
    (tmp_path / "menus.csv").write_text(menus, encoding="utf-8")
    (tmp_path / "tips.csv").write_text("date,player,vorspeise,hauptspeise,beilage,points,points_sheet,source\n",
                                       encoding="utf-8")
    ds = load_dataset(tmp_path / "menus.csv", tmp_path / "tips.csv", config={"me": "Ich"})
    out = {}
    monkeypatch.setattr(site, "write_site_json", lambda name, obj, *a, **k: out.__setitem__(name, obj))
    today = D(2027, 1, 15)
    site.run(ds, today=today, now=_at(today, 13, 0))
    assert out["meta"]["season"] == {"start": "2027-01-11", "end": "2027-12-23", "next_start": "2028-01-10"}
    # last 5 weeks (from 11.12.): 11.–17.12.2026 and 13.–15.01.2027 have no row (sheet not uploaded)
    # and are reported; the winter break, the free days and the weekends are not
    assert out["menus"]["no_row_days"] == ["2026-12-11", "2026-12-14", "2026-12-15", "2026-12-16",
                                           "2026-12-17", "2027-01-13", "2027-01-14", "2027-01-15"]
    assert "2027-03-29" in out["menus"]["free_days_ahead"]        # Easter Monday
    assert all(d >= today.isoformat() for d in out["menus"]["free_days_ahead"])
