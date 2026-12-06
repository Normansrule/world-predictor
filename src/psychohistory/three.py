"""Higher, about the same, or lower: every week-ahead forecast as three chances.

A forecast's range says more than "up or down": it also says how likely a move too small to matter
is. This module reads the newest week-ahead forecast of each series as three chances that add up to
100%: **higher**, **about the same** and **lower**.

"About the same" has to mean something different for each series (a 1% week is wild for the Swiss
franc and nothing for bitcoin), so it is set from the series' own history: a move smaller than
**half its typical week** (the median size of its settled weekly moves), measured on the value (as a
percentage) for most series and in degrees for temperatures. Roughly a quarter of weeks land there,
so all three outcomes are real possibilities. A series with fewer than ``MIN_MOVES`` settled weeks
borrows the middle threshold of its area.

The chances come from the forecast's 10th, 50th and 90th percentiles, read the way the rest of the
app reads them (straight lines between them, tails capped at 5% and 95%; ``frames.p_up3``).

``record`` scores the three-way calls already settled, with no hindsight: each call's threshold is
set only from weeks that had settled before the call was made. It reports how often the outcome
given the highest chance happened (a blind pick among three is right about a third of the time),
against a harder guess, habit (whatever the series did most often in its earlier settled weeks), and, for each outcome, the average chance given against how often it happened.

Rain is a yes-or-no question (1 mm or more), so it keeps its two-way call.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

OUTCOMES = ("higher", "same", "lower")
HALF = 0.5  # "about the same": a move smaller than this share of the typical week
MIN_MOVES = 5  # settled weeks a series needs before it sets its own threshold
ABSOLUTE = ("temp",)  # kinds whose moves are measured in their own units, not as a percentage


RECENT = 8  # newest settled three-way calls kept per series
MOVERS = 5  # series in each of Today's two lists


def _name(series_id: str) -> str:
    from .tally import NAMES
    return NAMES.get(series_id, (series_id, "price"))[0]


def _kind(series_id: str) -> str:
    from .tally import NAMES
    return NAMES.get(series_id, (series_id, "price"))[1]


def moves(scored: pd.DataFrame | None, freqs: dict[str, str], model: str = "timesfm-2.5") -> pd.DataFrame:
    """Every settled week-ahead move: series, the day it settled, and the move (relative, or in
    degrees for temperatures). One row per series and settled day."""
    from .tally import WEEK, is_rain
    cols = ["series_id", "domain", "target_date", "move"]
    if scored is None or scored.empty or "actual" not in scored:
        return pd.DataFrame(columns=cols)
    s = scored[(scored["model"] == model) & scored["actual"].notna() & scored["last_value"].notna()].copy()
    s = s[[freqs.get(x) in WEEK and st == WEEK[freqs[x]] and not is_rain(x) for x, st in zip(s["series_id"], s["step"])]]
    if s.empty:
        return pd.DataFrame(columns=cols)
    s["target_date"] = pd.to_datetime(s["target_date"], errors="coerce", format="mixed")
    s = s.dropna(subset=["target_date"]).drop_duplicates(["series_id", "target_date"], keep="last")
    absolute = np.array([_kind(x) in ABSOLUTE for x in s["series_id"]], dtype=bool)
    with np.errstate(divide="ignore", invalid="ignore"):
        s["move"] = np.where(absolute, s["actual"] - s["last_value"], s["actual"] / s["last_value"] - 1)
    s = s[np.isfinite(s["move"])]
    return s[cols].sort_values(["series_id", "target_date"]).reset_index(drop=True)


def threshold(m: pd.Series | np.ndarray) -> float | None:
    """Half the typical (median) size of the weekly moves given; None with too few of them."""
    a = np.abs(np.asarray(m, dtype=float))
    a = a[np.isfinite(a)]
    if len(a) < MIN_MOVES:
        return None
    t = float(HALF * np.median(a))
    return t if t > 0 else None


def thresholds(mv: pd.DataFrame, before: pd.Timestamp | None = None) -> tuple[dict[str, float], dict[str, float]]:
    """Each series' threshold, and each area's middle one for series without their own, from the
    moves settled before ``before`` (all of them when None)."""
    if before is not None and len(mv):
        mv = mv[mv["target_date"] < before]
    own = {}
    for sid, g in mv.groupby("series_id"):
        t = threshold(g["move"])
        if t is not None:
            own[sid] = t
    area = {}
    if own:
        dom = mv.drop_duplicates("series_id").set_index("series_id")["domain"]
        by: dict[str, list[float]] = {}
        for sid, t in own.items():
            if _kind(sid) not in ABSOLUTE:  # degrees and percentages do not mix
                by.setdefault(str(dom.get(sid)), []).append(t)
        area = {d: float(np.median(v)) for d, v in by.items()}
    return own, area


def split(q10: float, q50: float, q90: float, last: float, t: float, absolute: bool = False) -> dict[str, float] | None:
    """The chances of ending higher than ``last`` by more than the threshold ``t``, within it either
    way, and lower by more than it, from three percentiles. They add up to 1."""
    if not all(np.isfinite(v) for v in (q10, q50, q90, last, t)) or t <= 0:
        return None
    lo, mid, hi = sorted((q10, q50, q90))
    edge_lo, edge_hi = (last - t, last + t) if absolute else (last * (1 - t), last * (1 + t))
    cdf = lambda x: float(np.interp(x, [lo, mid, hi], [0.1, 0.5, 0.9], left=0.05, right=0.95))  # noqa: E731
    higher, lower = 1 - cdf(edge_hi), cdf(edge_lo)
    same = max(0.0, 1 - higher - lower)
    total = higher + same + lower
    return {"higher": higher / total, "same": same / total, "lower": lower / total}


def percents(p: dict[str, float]) -> dict[str, int]:
    """Whole percentages that add up to exactly 100 (largest remainders get the leftover points)."""
    raw = {k: p[k] * 100 for k in OUTCOMES}
    out = {k: int(np.floor(v)) for k, v in raw.items()}
    for k in sorted(OUTCOMES, key=lambda k: -(raw[k] - out[k]))[: 100 - sum(out.values())]:
        out[k] += 1
    return out


def outcome(move: float, t: float) -> str:
    return "higher" if move > t else "lower" if move < -t else "same"


def attach(now: list[dict], ledger: pd.DataFrame | None, mv: pd.DataFrame, model: str = "timesfm-2.5") -> list[dict]:
    """Add ``three`` to each of the Track record's newest calls (``tally.now``): the three chances as
    whole percentages, the threshold and how it is measured."""
    if not now or ledger is None or ledger.empty:
        return now
    own, area = thresholds(mv)
    led = ledger[ledger["model"] == model]
    for c in now:
        if c.get("kind") == "rain":
            continue
        absolute = c.get("kind") in ABSOLUTE
        t = own.get(c["id"]) or (None if absolute else area.get(c.get("domain")))
        if t is None:
            continue
        rows = led[(led["series_id"] == c["id"]) & (led["target_date"].astype(str).str[:10] == c["target"])
                   & (led["made_on"].astype(str).str[:10] == c["made_on"])]
        if rows.empty:
            continue
        r = rows.iloc[-1]
        p = split(float(r["q10"]), float(r["q50"]), float(r["q90"]), float(r["last_value"]), t, absolute)
        if p is None:
            continue
        c["three"] = {**percents(p), "t": float(f"{t:.3g}"), "abs": absolute, "own": c["id"] in own,
                      "last": float(f"{float(r['last_value']):.6g}")}
    return now


def record(scored: pd.DataFrame | None, freqs: dict[str, str], model: str = "timesfm-2.5") -> dict | None:
    """The settled three-way calls, each with a threshold from weeks settled before it was made:
    how often the likeliest outcome happened, and each outcome's average chance against how often it
    happened, overall and by area."""
    from .tally import WEEK
    mv = moves(scored, freqs, model)
    if mv.empty:
        return None
    s = scored[(scored["model"] == model) & scored["actual"].notna()].copy()
    s = s[[freqs.get(x) in WEEK and st == WEEK[freqs[x]] for x, st in zip(s["series_id"], s["step"])]]
    s = s[s["series_id"].isin(set(mv["series_id"]))]
    if s.empty:
        return None
    for c in ("made_on", "target_date"):
        s[c] = pd.to_datetime(s[c], errors="coerce", format="mixed")
    s = s.dropna(subset=["made_on", "target_date"])
    s = s[s["made_on"] < s["target_date"]].sort_values("made_on").drop_duplicates(["series_id", "target_date"], keep="last")
    cache: dict = {}
    rows = []
    for r in s.itertuples(index=False):
        key = r.made_on.normalize()
        if key not in cache:
            cache[key] = thresholds(mv, before=key)
        own, area = cache[key]
        absolute = _kind(r.series_id) in ABSOLUTE
        t = own.get(r.series_id) or (None if absolute else area.get(r.domain))
        if t is None:
            continue
        p = split(r.q10, r.q50, r.q90, r.last_value, t, absolute)
        if p is None:
            continue
        move = (r.actual - r.last_value) if absolute else (r.actual / r.last_value - 1 if r.last_value else np.nan)
        if not np.isfinite(move):
            continue
        happened = outcome(move, t)
        top = max(OUTCOMES, key=lambda k: p[k])
        # The habit guess: whatever this series did most often in the weeks settled before the call.
        past = mv[(mv["series_id"] == r.series_id) & (mv["target_date"] < key)]["move"]
        habit = None
        if len(past) >= MIN_MOVES:
            counts = {k: 0 for k in OUTCOMES}
            for x in past:
                counts[outcome(x, t)] += 1
            habit = max(OUTCOMES, key=lambda k: counts[k])
        rows.append({"series_id": r.series_id, "made": key, "target": r.target_date.date().isoformat(), "domain": r.domain, "top": top, "happened": happened, "hit": top == happened,
                     "habit": None if habit is None else habit == happened, **{f"p_{k}": p[k] for k in OUTCOMES}})
    if not rows:
        return None
    df = pd.DataFrame(rows)

    def score(g: pd.DataFrame) -> dict:
        return {"n": int(len(g)), "hit": int(g["hit"].sum()), "share": round(float(g["hit"].mean()), 4),
                "said": {k: round(float(g[f"p_{k}"].mean()), 4) for k in OUTCOMES},
                "happened": {k: round(float((g["happened"] == k).mean()), 4) for k in OUTCOMES},
                "top": {k: int((g["top"] == k).sum()) for k in OUTCOMES},
                "habit": (lambda h: {"n": int(len(h)), "hit": int(h["habit"].sum()), "share": round(float(h["habit"].mean()), 4),
                                     "model": round(float(h["hit"].mean()), 4)} if len(h) else None)(g[g["habit"].notna()].astype({"habit": bool}))}

    out = score(df)
    out["areas"] = {d: score(g) for d, g in df.groupby("domain") if len(g) >= 10}
    out["half"] = HALF
    # Each series' own record, [settled calls, times the likeliest happened], for its own page.
    out["series"] = {sid: [int(len(g)), int(g["hit"].sum())] for sid, g in df.groupby("series_id")}
    # Each series' newest settled three-way calls for its page: [date, higher, same, lower (whole
    # percentages), what happened], newest first.
    out["recent"] = {sid: [[t, *(percents({k: getattr(x, f"p_{k}") for k in OUTCOMES})[k] for k in OUTCOMES), x.happened]
                           for t, x in zip(g["target"], g.itertuples())][::-1][:RECENT]
                     for sid, g in df.sort_values("target").groupby("series_id")}
    out["movers"] = movers_record(df)
    return out


def pick_movers(week: pd.DataFrame, n: int = MOVERS) -> tuple[list[str], list[str]]:
    """The series Today would have named most likely to move and most likely to stay put from one
    batch of calls, by the same rule as the app: ranked by higher plus lower (or by about the same),
    one per area first, then the rest, and nobody in both lists."""
    def spread(order: pd.DataFrame, skip: set) -> list[str]:
        out, seen = [], set()
        for sid, dom in zip(order["series_id"], order["domain"]):
            if len(out) < n and sid not in skip and dom not in seen:
                out.append(sid)
                seen.add(dom)
        for sid in order["series_id"]:
            if len(out) < n and sid not in skip and sid not in out:
                out.append(sid)
        return out
    w = week.assign(move=week["p_higher"] + week["p_lower"], name=[_name(x) for x in week["series_id"]])
    top = spread(w.sort_values(["move", "name"], ascending=[False, True], kind="mergesort"), set())
    calm = spread(w.sort_values(["p_same", "name"], ascending=[False, True], kind="mergesort"), set(top))
    return top, calm


def movers_record(df: pd.DataFrame, n: int = MOVERS) -> dict | None:
    """Movers and sleepers checked against what happened, week by week: of the series it would have
    named most likely to move, how many made a real move; of those named most likely to stay put, how
    many stayed about the same; each beside how often any series did that in the same weeks."""
    moved = stayed = named_move = named_stay = weeks = 0
    base_move = base_n = 0
    for _, week in df.groupby("made"):
        if len(week) < 2 * n:
            continue
        top, calm = pick_movers(week, n)
        happened = dict(zip(week["series_id"], week["happened"]))
        moved += sum(happened[x] != "same" for x in top)
        stayed += sum(happened[x] == "same" for x in calm)
        named_move += len(top)
        named_stay += len(calm)
        base_move += int((week["happened"] != "same").sum())
        base_n += len(week)
        weeks += 1
    if not weeks:
        return None
    return {"weeks": weeks, "move": [moved, named_move], "stay": [stayed, named_stay],
            "base_move": round(base_move / base_n, 4), "base_stay": round(1 - base_move / base_n, 4)}


def describe(rec: dict | None) -> str:
    if not rec:
        return "Higher, about the same or lower: no three-way call has settled yet."
    lines = [f"Higher, about the same or lower: the likeliest of the three happened {rec['hit']} of {rec['n']} times ({rec['share']:.0%}; a blind pick is about 33%)."]
    h = rec.get("habit")
    if h:
        lines.append(f"  Against habit (what the series did most often before): habit {h['share']:.0%}, forecast {h['model']:.0%} on the same {h['n']} calls")
    for k, word in zip(OUTCOMES, ("Higher", "About the same", "Lower")):
        lines.append(f"  {word:<15} said {rec['said'][k]:.0%} on average, happened {rec['happened'][k]:.0%}")
    return "\n".join(lines)
