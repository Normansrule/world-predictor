"""The Stocks desk: well-known quant rules, a crowd-psychology model and our own models, each calling
every market up or down for tomorrow, next week, next month and next year, and each scored the same
way on years of history it could not see.

Every rule below makes its call at a date from prices up to and including that date only, and is
scored by whether the price really was higher or lower ``h`` trading days later (walk-forward). The
rules are fixed in advance (textbook settings); only the combined call learns anything, and it learns
only from calls whose answer was known before the date it is used.

* **Always up** - markets have risen more often than not; the bar everything else has to clear.
* **Random walk with drift** - up if the market's average daily change so far is positive.
* **Momentum (12-1)** - up if it rose from twelve months ago to one month ago (Jegadeesh & Titman,
  1993; Moskowitz, Ooi & Pedersen, 2012).
* **Mean reversion** - down if the price is above its 20-day average, up if below (Lehmann, 1990;
  Poterba & Summers, 1988).
* **Moving-average crossover** - up while the 50-day average is above the 200-day one (Brock,
  Lakonishok & LeBaron, 1992).
* **ARIMA** - an AR(1) model of daily log changes fitted on the last two years (Box & Jenkins, 1970);
  up if its forecast of the change over the horizon is positive.
* **GARCH volatility timing** - GARCH(1,1) volatility (Bollerslev, 1986) with standard settings; up
  while it is below its own one-year median (calm markets have tended to drift up), down in storms
  (Moreira & Muir, 2017).
* **Crowd psychology** - behavioural finance, not physics: points for fear (VIX in the top fifth of
  its past year: the crowd sells too much, so up; in the bottom fifth: complacency, so down; Whaley,
  2000), overreaction (a month's fall of more than two of its usual moves: up; a rise as big: down;
  De Bondt & Thaler, 1985), herding (most markets above their 200-day average: the crowd follows,
  up; most below: down; Bikhchandani, Hirshleifer & Welch, 1992), the market's own trend, and a small
  nudge up for the long-run drift. Up if the points add to zero or more.
* **Combined call** - a logistic regression on all of the above (and the kind of market), pooled
  over every market, refitted at the start of each year on calls already settled by then.

Our forecasters (TimesFM, Seldon, Radiant) are scored from the ten-year replay of the long-range
race (`race.py`): a call every month, read at one day, one week and one month ahead.
"""

from __future__ import annotations

import math

import numpy as np
import pandas as pd

from . import catalog

FRAMES = (("day", "Tomorrow"), ("week", "Next week"), ("month", "Next month"), ("year", "Next year"))
STEPS = {"B": {"day": 1, "week": 5, "month": 21, "year": 252}, "D": {"day": 1, "week": 7, "month": 28, "year": 365}}
RULES = (("up", "Always up"), ("drift", "Random walk with drift"), ("momentum", "Momentum (12-1)"),
         ("reversion", "Mean reversion"), ("crossover", "Moving-average crossover"), ("arima", "ARIMA"),
         ("garch", "GARCH volatility timing"), ("crowd", "Crowd psychology"), ("combined", "Combined call"))
MODELS = (("timesfm-2.5", "TimesFM"), ("seldon", "Seldon"), ("radiant", "Radiant"))
UP_RACE = ("up_race", "Always up, on the same days")  # the fair bar for the models' monthly calls
START = pd.Timestamp("2018-01-01")  # the first scored call: every rule has a year of history by then
SHRINK = 60  # a market's own hit rate is pulled toward all markets' by this many calls
GARCH = (0.08, 0.90)  # standard GARCH(1,1) alpha and beta (RiskMetrics-like persistence)
ARIMA_WINDOW = 504  # two years of daily changes for the AR(1) fit
FX = {"eurusd", "usdjpy", "gbpusd", "audusd", "usdcad", "usdinr", "usdchf", "usdmxn", "usdbrl", "usdkrw", "usdzar", "usdtry", "usdsgd", "usdsek", "usdpln", "usdcny", "usdnok"}
COMMODITIES = {"gold", "silver", "oil_wti", "oil_brent", "copper", "natgas", "wheat", "corn", "platinum", "soybeans", "cocoa",
               "coffee", "sugar", "palladium", "cattle", "cotton", "orange_juice", "oats", "rice", "heating_oil", "aluminum", "lean_hogs", "gasoline"}
CRYPTO = {"bitcoin", "ethereum", "xrp", "solana"}
RATES = {"us10y", "tlt", "vix"}
# A fearful market: the VIX at 25 or more, the usual line between "elevated" and normal fear (its long-run
# average is near 19-20). Read on the day of each call, so it is known before the answer is.
FEAR_VIX = 25.0
MOODS = (("calm", f"Calm (VIX under {FEAR_VIX:g})"), ("fear", f"Fearful (VIX {FEAR_VIX:g}+)"))


def kind(series_id: str) -> str:
    return ("fx" if series_id in FX else "commodity" if series_id in COMMODITIES else "crypto" if series_id in CRYPTO
            else "rates" if series_id in RATES else "stock")


KINDS = ("stock", "fx", "commodity", "crypto", "rates")


def specs() -> list[catalog.SeriesSpec]:
    return [s for s in catalog.CATALOG if s.domain == "markets" and s.freq in STEPS]


def _sign(x: np.ndarray) -> np.ndarray:
    """+1 up, -1 down, NaN where there is no call; exactly zero counts as up."""
    out = np.where(x >= 0, 1.0, -1.0)
    return np.where(np.isfinite(x), out, np.nan)


def _garch_vol(r: np.ndarray) -> np.ndarray:
    """GARCH(1,1) conditional volatility with fixed alpha and beta, omega from the variance so far."""
    a, b = GARCH
    out = np.full(len(r), np.nan)
    if len(r) < 30:
        return out
    h = float(np.nanmean(r[:30] ** 2)) or 1e-12
    total, n = 0.0, 0
    for t, x in enumerate(r):
        if not np.isfinite(x):
            out[t] = math.sqrt(h)
            continue
        total += x * x
        n += 1
        h = (total / n) * (1 - a - b) + a * x * x + b * h
        out[t] = math.sqrt(h)
    return out


def rules(y: pd.Series, h: int, vix: pd.Series | None = None, breadth: pd.Series | None = None) -> pd.DataFrame:
    """Each fixed rule's call (+1 up, -1 down) at every date of ``y`` for ``h`` steps ahead, from data
    up to that date only. ``vix`` and ``breadth`` are read as of each date (carried forward)."""
    p = y.astype(float)
    lp = np.log(p.where(p > 0))
    r = lp.diff()
    out = pd.DataFrame(index=p.index)
    out["up"] = 1.0
    out["drift"] = _sign(r.expanding(min_periods=60).mean().to_numpy())
    out["momentum"] = _sign((p.shift(21) / p.shift(252) - 1).to_numpy())
    out["reversion"] = _sign(-(p / p.rolling(20).mean() - 1).to_numpy())
    above = p.rolling(50).mean() - p.rolling(200).mean()
    out["crossover"] = _sign(above.to_numpy())
    # AR(1) on daily log changes over a rolling window, its h-step cumulative forecast.
    w = ARIMA_WINDOW
    x0, x1 = r.shift(1), r
    m0, m1 = x0.rolling(w, min_periods=250).mean(), x1.rolling(w, min_periods=250).mean()
    cov = (x0 * x1).rolling(w, min_periods=250).mean() - m0 * m1
    var = (x0 * x0).rolling(w, min_periods=250).mean() - m0 * m0
    phi = (cov / var.where(var > 0)).clip(-0.95, 0.95)
    mu = r.rolling(w, min_periods=250).mean()
    gain = np.where(np.abs(phi) > 1e-9, phi * (1 - phi ** h) / (1 - phi), 0.0)
    out["arima"] = _sign((mu * h + gain * (r - mu)).to_numpy())
    vol = pd.Series(_garch_vol(r.to_numpy()), index=p.index)
    calm = vol - vol.rolling(252, min_periods=120).median()
    out["garch"] = _sign(-calm.to_numpy())
    out["crowd"] = crowd(p, vix, breadth)
    return out


def crowd(p: pd.Series, vix: pd.Series | None, breadth: pd.Series | None) -> np.ndarray:
    """The crowd-psychology points at every date (see the module notes): fear and complacency from the
    VIX, overreaction, herding across markets, the market's own trend and a nudge for the drift."""
    score = pd.Series(0.25, index=p.index)  # the long-run drift
    if vix is not None and len(vix):
        v = vix.reindex(p.index, method="ffill")
        lo, hi = v.rolling(252, min_periods=120).quantile(0.2), v.rolling(252, min_periods=120).quantile(0.8)
        score += np.where(v >= hi, 1.0, 0.0) - np.where(v <= lo, 1.0, 0.0)
    r = np.log(p.where(p > 0)).diff()
    month = r.rolling(21).sum()
    usual = r.rolling(252, min_periods=120).std() * math.sqrt(21)
    z = month / usual
    score += np.where(z < -2, 1.0, 0.0) - np.where(z > 2, 1.0, 0.0)
    if breadth is not None and len(breadth):
        b = breadth.reindex(p.index, method="ffill")
        score += np.where(b > 0.6, 1.0, 0.0) - np.where(b < 0.4, 1.0, 0.0)
    trend = p - p.rolling(200).mean()
    score += 0.5 * np.sign(trend.fillna(0.0))
    ready = p.rolling(252).count() >= 200
    return np.where(ready, np.where(score >= 0, 1.0, -1.0), np.nan)


def breadth_of(data: dict[str, pd.Series]) -> pd.Series:
    """The share of markets above their 200-day average on each date (herding: where the crowd is)."""
    rows = []
    for spec in specs():
        s = data.get(spec.id)
        if s is None or len(s) < 220 or spec.id == "vix":
            continue
        s = s.astype(float)
        rows.append((s > s.rolling(200).mean()).where(s.rolling(200).count() >= 200))
    if not rows:
        return pd.Series(dtype=float)
    frame = pd.concat(rows, axis=1).sort_index().ffill()
    return frame.mean(axis=1, skipna=True)


def _logit_fit(X: np.ndarray, y: np.ndarray, l2: float = 1.0, iters: int = 25) -> np.ndarray:
    """Logistic regression by Newton's method with a small ridge penalty (numpy only)."""
    w = np.zeros(X.shape[1])
    for _ in range(iters):
        z = np.clip(X @ w, -30, 30)
        pr = 1 / (1 + np.exp(-z))
        g = X.T @ (pr - y) + l2 * w
        H = (X * (pr * (1 - pr))[:, None]).T @ X + l2 * np.eye(X.shape[1])
        step = np.linalg.solve(H, g)
        w -= step
        if np.abs(step).max() < 1e-8:
            break
    return w


FEATURES = ("drift", "momentum", "reversion", "crossover", "arima", "garch", "crowd")


def _design(t: pd.DataFrame) -> np.ndarray:
    cols = [t[f].fillna(0.0).to_numpy() for f in FEATURES] + [(t["kind"] == k).to_numpy(float) for k in KINDS]
    return np.column_stack(cols)


def combined(table: pd.DataFrame) -> pd.Series:
    """The combined call for every row of ``table`` (rows of one frame, every market): refitted at the
    start of each year on rows whose answer (``target``) was known before that day."""
    out = pd.Series(np.nan, index=table.index)
    if table.empty:
        return out
    years = sorted(table["date"].dt.year.unique())
    X_all = _design(table)
    for yr in years:
        cut = pd.Timestamp(f"{yr}-01-01")
        now = (table["date"].dt.year == yr).to_numpy()
        train = (table["target"] < cut).to_numpy() & table["went_up"].notna().to_numpy()
        if train.sum() < 500:
            continue
        idx = np.flatnonzero(train)[::3]  # every third day: overlapping answers add little
        w = _logit_fit(X_all[idx], table["went_up"].to_numpy(float)[idx])
        out[now] = np.where(X_all[now] @ w >= 0, 1.0, -1.0)
    return out


def backtest(data: dict[str, pd.Series]) -> pd.DataFrame:
    """Every rule's call at every date from ``START`` with a known answer, for every market and frame:
    series_id, frame, date, rule calls (+1/-1) and whether the market went up. The newest dates (no
    answer yet) are kept too, with ``went_up`` empty, for today's calls."""
    vix = data.get("vix")
    breadth = breadth_of(data)
    parts = []
    for spec in specs():
        s = data.get(spec.id)
        if s is None or len(s.dropna()) < 300:
            continue
        s = s.dropna().astype(float)
        for frame, h in STEPS[spec.freq].items():
            calls = rules(s, h, vix if spec.id != "vix" else None, breadth)
            ahead = s.shift(-h)
            t = calls.assign(series_id=spec.id, kind=kind(spec.id), frame=frame, date=s.index,
                             vix=vix.dropna().astype(float).reindex(s.index, method="ffill").to_numpy() if vix is not None and len(vix) else np.nan,
                             target=pd.Series(s.index, index=s.index).shift(-h),
                             went_up=np.where(ahead.isna(), np.nan, np.where(ahead > s, 1.0, np.where(ahead < s, 0.0, np.nan))))
            t.loc[ahead.isna(), "went_up"] = np.nan
            keep = (t["date"] >= START - pd.DateOffset(years=3))
            parts.append(t[keep])
    if not parts:
        return pd.DataFrame()
    table = pd.concat(parts, ignore_index=True)
    table["combined"] = np.nan
    for frame, g in table.groupby("frame"):
        table.loc[g.index, "combined"] = combined(g)
    return table


def score(table: pd.DataFrame, since: pd.Timestamp = START) -> pd.DataFrame:
    """Hits and calls per market, frame and rule, on dates from ``since`` with a known answer; plus
    an "all" row per kind of market and frame, and one over every stock."""
    t = table[(table["date"] >= since) & table["went_up"].notna()]
    rows = []
    for name, _ in RULES:
        c = t[name]
        ok = c.notna()
        hit = (c == np.where(t["went_up"] == 1, 1.0, -1.0)) & ok
        g = pd.DataFrame({"series_id": t["series_id"], "kind": t["kind"], "frame": t["frame"], "hit": hit, "n": ok})
        per = g.groupby(["series_id", "frame"])[["hit", "n"]].sum().reset_index()
        per["rule"] = name
        rows.append(per)
        for k, gk in g.groupby("kind"):
            agg = gk.groupby("frame")[["hit", "n"]].sum().reset_index().assign(series_id=f"all:{k}", rule=name)
            rows.append(agg)
    out = pd.concat(rows, ignore_index=True)
    out = out[out["n"] > 0]
    out["share"] = out["hit"] / out["n"]
    return out[["series_id", "frame", "rule", "n", "hit", "share"]].astype({"n": int, "hit": int})


def mood_of(vix: float | None) -> str | None:
    """"fear" when the VIX is at ``FEAR_VIX`` or above, "calm" below it, None when unknown."""
    if vix is None or not np.isfinite(vix):
        return None
    return "fear" if vix >= FEAR_VIX else "calm"


def mood_scores(table: pd.DataFrame, since: pd.Timestamp = START) -> dict[str, pd.DataFrame]:
    """``score`` split by the market's mood on the day of each call (calm or fearful VIX)."""
    if table is None or not len(table) or "vix" not in table or table["vix"].notna().sum() == 0:
        return {}
    fear = table["vix"] >= FEAR_VIX
    known = table["vix"].notna()
    return {"calm": score(table[known & ~fear], since), "fear": score(table[known & fear], since)}


def recent_since(table: pd.DataFrame, months: int = 12) -> pd.Timestamp | None:
    """The start of the last ``months`` of calls whose answer is known (the newest answered day back)."""
    if table is None or not len(table) or table["went_up"].notna().sum() == 0:
        return None
    return pd.Timestamp(table.loc[table["went_up"].notna(), "date"].max()) - pd.DateOffset(months=months)


def recent_scores(table: pd.DataFrame, months: int = 12) -> tuple[pd.DataFrame, dict[str, str]]:
    """``score`` on each frame's own last ``months`` of answered calls (a year-ahead call made last
    month has no answer yet, so its window ends earlier), with the day each window starts."""
    parts, starts = [], {}
    for frame, g in table.groupby("frame") if len(table) else []:
        since = recent_since(g, months)
        if since is not None:
            parts.append(score(g, since))
            starts[frame] = since.date().isoformat()
    return (pd.concat(parts, ignore_index=True) if parts else pd.DataFrame(columns=["series_id", "frame", "rule", "n", "hit", "share"])), starts


def model_scores(race_paths: pd.DataFrame | None, data: dict[str, pd.Series], since: pd.Timestamp = START,
                 mood: str | None = None) -> pd.DataFrame:
    """TimesFM, Seldon and Radiant from the long-range race's replays: for each market, frame (one
    day, week and month ahead) and model, how often the middle path was on the right side of the last
    value. The race calls once a month for ten years, so these are fewer calls than the rules'."""
    cols = ["series_id", "frame", "rule", "n", "hit", "share"]
    if race_paths is None or race_paths.empty:
        return pd.DataFrame(columns=cols)
    sp = {s.id: s for s in specs()}
    rows = []
    p = race_paths[race_paths["series_id"].isin(sp.keys()) & (pd.to_datetime(race_paths["origin"]) >= since)]
    if mood is not None:  # only the calls made on calm (or fearful) days, by the VIX on the day of the call
        vix = data.get("vix")
        if vix is None or vix.dropna().empty:
            return pd.DataFrame(columns=cols)
        v = vix.dropna().astype(float)
        at = v.reindex(pd.to_datetime(p["origin"]).to_numpy(), method="ffill").to_numpy()
        p = p[[mood_of(x) == mood for x in at]]
    base = p[p["model"] == MODELS[0][0]].assign(model="up_race", q50=np.finfo(float).max)  # always up, on the same days
    p = pd.concat([p, base], ignore_index=True)
    for sid, g in p.groupby("series_id"):
        s = data.get(sid)
        if s is None:
            continue
        s = s.dropna()
        steps = {v: k for k, v in STEPS[sp[sid].freq].items() if k != "year"}
        g = g[g["step"].isin(steps.keys())]
        if g.empty:
            continue
        o = pd.to_datetime(g["origin"])
        pos = s.index.searchsorted(o.to_numpy(), side="right") - 1
        last = s.to_numpy(float)[np.clip(pos, 0, len(s) - 1)]
        ok = (pos >= 0) & (g["actual"].to_numpy(float) != last) & np.isfinite(g["q50"].to_numpy(float))
        hit = ((g["q50"].to_numpy(float) > last) == (g["actual"].to_numpy(float) > last)) & ok
        t = pd.DataFrame({"frame": g["step"].map(steps).to_numpy(), "rule": g["model"].to_numpy(), "hit": hit, "n": ok, "kind": kind(sid)})
        per = t.groupby(["frame", "rule"])[["hit", "n"]].sum().reset_index().assign(series_id=sid)
        rows.append(per)
    if not rows:
        return pd.DataFrame(columns=cols)
    out = pd.concat(rows, ignore_index=True)
    out["kind"] = out["series_id"].map(kind)
    alls = out.groupby(["kind", "frame", "rule"])[["hit", "n"]].sum().reset_index()
    alls["series_id"] = "all:" + alls["kind"]
    out = pd.concat([out, alls], ignore_index=True)
    out = out[out["n"] > 0]
    out["share"] = out["hit"] / out["n"]
    return out[cols].astype({"n": int, "hit": int})


def chance(hit: int, n: int, pooled: float | None) -> float | None:
    """How often a call like this has been right on this market, pulled toward all markets of its kind
    by ``SHRINK`` calls so a short record does not shout."""
    if not n and pooled is None:
        return None
    base = 0.5 if pooled is None else pooled
    return (hit + SHRINK * base) / (n + SHRINK)


def payload(data: dict[str, pd.Series], table: pd.DataFrame, scores: pd.DataFrame, ledger: pd.DataFrame | None = None,
            recent: pd.DataFrame | None = None, recent_from: dict[str, str] | None = None,
            moods: dict[str, pd.DataFrame] | None = None) -> dict:
    """What the Stocks tab shows: for every stock and index, each rule's and model's call for each
    frame today, with how often that kind of call was right on it, and the scoreboard over all stocks."""
    sc = {(r.series_id, r.frame, r.rule): (int(r.hit), int(r.n)) for r in scores.itertuples()}
    names = dict(RULES) | dict(MODELS) | dict([UP_RACE])
    newest = None
    if ledger is not None and not ledger.empty:
        led = ledger[ledger["model"].isin([m for m, _ in MODELS])]
        if not led.empty:
            newest = led[led["made_on"] == led["made_on"].max()]
    markets = []
    latest = table.sort_values("date").groupby(["series_id", "frame"]).tail(1) if len(table) else table
    now = {(r.series_id, r.frame): r for r in latest.itertuples()} if len(latest) else {}
    for spec in specs():
        if kind(spec.id) != "stock" or spec.id not in data:
            continue
        s = data[spec.id].dropna()
        if s.empty:
            continue
        cells = {}
        for frame, _ in FRAMES:
            r = now.get((spec.id, frame))
            row = {}
            for name, _ in RULES:
                call = getattr(r, name, np.nan) if r is not None else np.nan
                if not np.isfinite(call):
                    continue
                hit, n = sc.get((spec.id, frame, name), (0, 0))
                pool = sc.get((f"all:stock", frame, name))
                ch = chance(hit, n, pool[0] / pool[1] if pool and pool[1] else None)
                row[name] = [int(call), round(ch, 4) if ch is not None else None, n, hit]
            if newest is not None and frame != "year":
                step = STEPS[spec.freq][frame]
                mine = newest[(newest["series_id"] == spec.id) & (newest["step"] == step)]
                for m, _ in MODELS:
                    x = mine[mine["model"] == m]
                    if x.empty or not np.isfinite(float(x.iloc[0]["q50"])):
                        continue
                    call = 1 if float(x.iloc[0]["q50"]) >= float(x.iloc[0]["last_value"]) else -1
                    hit, n = sc.get((spec.id, frame, m), (0, 0))
                    pool = sc.get(("all:stock", frame, m))
                    ch = chance(hit, n, pool[0] / pool[1] if pool and pool[1] else None)
                    row[m] = [call, round(ch, 4) if ch is not None else None, n, hit]
            if row:
                cells[frame] = row
        if cells:
            markets.append({"id": spec.id, "title": spec.description, "last": float(s.iloc[-1]), "date": s.index[-1].date().isoformat(),
                            "spark": [round(float(v), 4) for v in s.iloc[-60:]], "cells": cells})
    board = {}
    for frame, _ in FRAMES:
        row = {}
        for name in list(dict(RULES)) + [m for m, _ in MODELS] + [UP_RACE[0]]:
            x = sc.get(("all:stock", frame, name))
            if x and x[1]:
                row[name] = [x[0], x[1]]
        board[frame] = row
    # The same scoreboard on the last twelve months only, beside the long record.
    rc = {} if recent is None or recent.empty else {(r.series_id, r.frame, r.rule): (int(r.hit), int(r.n)) for r in recent.itertuples()}
    lately = {}
    for frame, _ in FRAMES:
        row = {name: [x[0], x[1]] for name in board[frame] if (x := rc.get(("all:stock", frame, name))) and x[1]}
        if row:
            lately[frame] = row
    # The same scoreboard on calm days and on fearful days (the VIX on the day of each call).
    by_mood = {}
    for mood, sc_m in (moods or {}).items():
        mc = {(r.series_id, r.frame, r.rule): (int(r.hit), int(r.n)) for r in sc_m.itertuples()} if len(sc_m) else {}
        rows = {}
        for frame, _ in FRAMES:
            row = {name: [x[0], x[1]] for name in board[frame] if (x := mc.get(("all:stock", frame, name))) and x[1]}
            if row:
                rows[frame] = row
        if rows:
            by_mood[mood] = rows
    vix = data.get("vix")
    v = vix.dropna() if vix is not None else pd.Series(dtype=float)
    mood_now = {"vix": round(float(v.iloc[-1]), 2), "date": v.index[-1].date().isoformat(), "mood": mood_of(float(v.iloc[-1]))} if len(v) else None
    return {"frames": [list(f) for f in FRAMES], "names": names, "order": [n for n, _ in MODELS] + [n for n, _ in RULES],
            "moods": by_mood, "mood_names": dict(MOODS), "fear_at": FEAR_VIX, "mood_now": mood_now,
            "since": START.date().isoformat(), "markets": markets, "board": board,
            "lately": lately, "lately_from": {f: d for f, d in (recent_from or {}).items() if f in lately}}


def describe(scores: pd.DataFrame) -> str:
    lines = ["How often each call was right on every stock and index, walk-forward from " + START.date().isoformat() + ":"]
    for frame, label in FRAMES:
        part = scores[(scores["series_id"] == "all:stock") & (scores["frame"] == frame)].sort_values("share", ascending=False)
        lines.append(f"  {label}: " + ", ".join(f"{r.rule} {r.share:.1%} ({r.n})" for r in part.itertuples()))
    return "\n".join(lines)
