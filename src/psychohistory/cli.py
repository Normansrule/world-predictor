"""Command line interface: ``psychohistory run | fetch | backtest | predict | ask | desk | monitor | vol | events | bets | follow | hype | health | wire | verify | score | report | simulate | export | site | app``."""

from __future__ import annotations

import argparse
import json
import logging
import os
import time
from datetime import date, datetime, timezone
from pathlib import Path

import pandas as pd

from . import ask, backtest, bets, brief, catalog, fastlane, follow, health, hype, offline, dashboard, race, data, desk, events, ledger, monitor, radiant, report, seldon, simulate, spikes, story, tally, volatility, web, wire, yearbook
from .models import BASELINES, LAWS, classical_available, load_model, anchor_market

log = logging.getLogger("psychohistory")


def _load(specs, cache: Path, refresh: bool = False, status: Path | None = None, stage: str | None = None) -> dict[str, pd.Series]:
    loaded, skipped, stale = {}, {}, {}
    for spec in specs:
        try:
            loaded[spec.id] = data.fetch(spec, cache, refresh=refresh)
            if loaded[spec.id].attrs.get("stale"):
                stale[spec.id] = f"{loaded[spec.id].attrs['stale']} (used the copy through {loaded[spec.id].index[-1].date()})"[:300]
        except Exception as exc:  # one broken source should not stop the whole run
            log.warning("skipping %s: %s", spec.id, exc)
            skipped[spec.id] = f"{type(exc).__name__}: {exc}"[:300]
    if status is not None and stage:
        record_status(status, stage, loaded, skipped, stale)
    return loaded


def record_status(path: Path, stage: str, loaded: dict, skipped: dict[str, str], stale: dict[str, str] | None = None) -> None:
    """Note which series got through a stage and why the others did not, for the app's
    "Follow one result" view. A skipped series is a visible gap, never silently filled in; a
    stale one (its download failed, an earlier copy was used) is named too."""
    current = json.loads(path.read_text()) if path.exists() else {}
    current.setdefault("stages", {})[stage] = {
        "at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "ok": sorted(loaded), "skipped": dict(sorted(skipped.items())),
        **({"stale": dict(sorted(stale.items()))} if stale else {}),
    }
    if os.environ.get("GITHUB_RUN_ID"):
        current["run_id"] = os.environ["GITHUB_RUN_ID"]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(current, indent=1) + "\n")
    if stage == "fetch":  # the downloads themselves: kept run after run in source_health.json
        st = current["stages"]["fetch"]
        health.update(path.parent / health.HEALTH.name, st["at"], st["ok"], st["skipped"], st.get("stale"))


def fetch_order(specs, health_file: Path):
    """GDELT answers the first requests of a run and refuses the later ones once it is busy, so
    the GDELT series that have gone longest without a fresh download go first (a series that has
    never downloaded goes first of all); everything else keeps the catalog's order, and composites
    come last, after their members."""
    record = health.read(health_file)["series"]
    def wait(spec):
        s = record.get(spec.id, {})
        return (s.get("last_ok") is not None, s.get("last_ok") or "", spec.id)
    others = [s for s in specs if s.source not in ("gdelt", "composite")]
    news = sorted((s for s in specs if s.source == "gdelt"), key=wait)
    return others + news + [s for s in specs if s.source == "composite"]


def ensemble_members(args) -> list[str]:
    """Models averaged by --ensemble: the model under test, its rivals and AutoETS if available."""
    members = list(dict.fromkeys([args.model, *args.compare]))
    if classical_available() and "auto-ets" not in members:
        members.append("auto-ets")
    return members


def cmd_fetch(args) -> None:
    specs = fetch_order(catalog.select(args.domain, args.series), args.out_dir / health.HEALTH.name)
    loaded = _load(specs, args.data_dir, refresh=True, status=args.out_dir / "run_status.json", stage="fetch")
    stale = [k for k, v in loaded.items() if v.attrs.get("stale")]
    note = f" ({len(stale)} from the cache because their download failed: {', '.join(stale)})" if stale else ""
    print(f"Fetched {len(loaded) - len(stale)}/{len(specs)} series into {args.data_dir}/{note}")
    if not loaded:
        raise SystemExit("No series could be downloaded and none is cached, so there is nothing to forecast. Check the connection and try again.")


def cmd_backtest(args) -> None:
    specs = catalog.select(args.domain, args.series)
    series = _load(specs, args.data_dir, status=args.out_dir / "run_status.json", stage="backtest")
    names = [args.model] + [m for m in args.compare if m != args.model]
    names += [m for m in (LAWS, radiant.CORE, *BASELINES) if m not in names]  # Seldon and Radiant face every model on the same windows
    if classical_available() and "auto-ets" not in names:
        names.append("auto-ets")  # the strongest classical baseline, when statsforecast is installed
    models = [load_model(name) for name in names]
    members = ensemble_members(args) if args.ensemble else None
    frames, step_rows, path_rows, kept = [], [], [], []
    for spec in specs:
        if spec.id in series:
            log.info("backtesting %s", spec.id)
            frames.append(
                backtest.backtest_series(
                    spec, series[spec.id], models, windows=args.windows, step_rows=step_rows, ensemble_of=members,
                    path_rows=path_rows, paths_for=(args.model, seldon.NAME, LAWS, radiant.CORE, radiant.RIVAL), keep=kept,
                )
            )
    # The full Seldon learns across series (per area), so it is scored once every series is in.
    frames.append(backtest.add_seldon(kept, args.model, step_rows, path_rows, paths_for=(seldon.NAME,)))
    frames.append(backtest.add_radiant(kept, args.model, step_rows, path_rows, paths_for=(radiant.NAME,)))
    frames = [f for f in frames if not f.empty]
    if not frames:
        print("No series had enough data to backtest. Try `psychohistory fetch` first.")
        return
    results = pd.concat(frames, ignore_index=True)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    results.to_csv(args.out_dir / "backtest_windows.csv", index=False)
    summary = backtest.summarize(results)
    summary.to_csv(args.out_dir / "backtest_summary.csv", index=False)
    # Each backtest overwrites the last, so its verdict is also kept by date: how the record evolves over the years.
    (args.out_dir / "history").mkdir(parents=True, exist_ok=True)
    summary.assign(run=date.today().isoformat()).to_csv(args.out_dir / "history" / f"backtest-{date.today().isoformat()}.csv", index=False)
    by_step = backtest.skill_by_step(pd.DataFrame(step_rows))
    by_step.to_csv(args.out_dir / "skill_by_step.csv", index=False)
    pd.DataFrame(path_rows).to_csv(args.out_dir / "backtest_paths.csv", index=False)
    print(backtest.domain_table(summary).to_string(index=False))
    _write_report(args, results, summary)


def seldon_shares(args, data: dict[str, pd.Series]) -> list:
    """The finished windows Seldon's own council learns its per-area weights from: every voter's
    middle path on the model under test's saved backtest windows (``radiant.Window``)."""
    paths_file = args.out_dir / "backtest_paths.csv"
    paths = pd.read_csv(paths_file) if paths_file.exists() and paths_file.stat().st_size > 1 else None
    return radiant.windows_from_paths(paths, data, args.model, radiant.domains_of(catalog.CATALOG))


def seldon_builder(args, data: dict[str, pd.Series]):
    """For ``ledger.predict``: Seldon from its own council on the same context (the model under test
    is not one of its voters), with Chronos-Bolt when this run has it."""
    windows = seldon_shares(args, data)
    rival = _rival(args)

    def build(spec, base, context):
        h = len(base.point)
        other = None
        if rival is not None:
            try:
                other = rival.forecast([context], h)[0]
            except Exception as exc:  # the rival is optional: the council votes without it
                log.warning("Seldon's Chronos voter failed on %s: %s", spec.id, exc)
        return seldon.own_forecast(context, h, windows, radiant.area(spec), rival=other)[0]
    return build


def radiant_builder(args, data: dict[str, pd.Series]):
    """For ``ledger.predict``: the full Radiant from the model's forecast and the same context,
    mixed with the weights its area's finished backtest windows earned."""
    paths_file = args.out_dir / "backtest_paths.csv"
    paths = pd.read_csv(paths_file) if paths_file.exists() and paths_file.stat().st_size > 1 else None
    windows = radiant.windows_from_paths(paths, data, args.model, radiant.domains_of(catalog.CATALOG))
    scales = radiant.scales_from_paths(paths, args.model, radiant.domains_of(catalog.CATALOG))
    rival = _rival(args)

    def build(spec, base, context):
        h = len(base.point)
        experts = {"model": base, "laws": seldon.predict(context, h)[0], "core": radiant.core_predict(context, h)[0],
                   "naive": radiant.naive_forecast(context, h)}
        if rival is not None:
            try:
                experts["rival"] = rival.forecast([context], h)[0]
            except Exception as exc:  # the rival is optional: Radiant mixes without it
                log.warning("Radiant's rival %s failed on %s: %s", radiant.RIVAL, spec.id, exc)
        mixed = radiant.mix(experts, radiant.weights(windows, radiant.area(spec), rival="rival" in experts))
        return anchor_market(radiant.NAME, radiant.widen(mixed, scales.get(radiant.area(spec), 1.0)), context, radiant.area(spec))
    return build


_RIVAL_CACHE: dict = {}


def _rival(args):
    """Radiant's (and Seldon's) rival model, when this run compares against it and it is installed.
    Loaded once per run."""
    if radiant.RIVAL not in getattr(args, "compare", ()) or args.model == radiant.RIVAL:
        return None
    if radiant.RIVAL not in _RIVAL_CACHE:
        try:
            _RIVAL_CACHE[radiant.RIVAL] = load_model(radiant.RIVAL)
        except Exception as exc:
            log.warning("Radiant and Seldon run without their rival: %s", exc)
            _RIVAL_CACHE[radiant.RIVAL] = None
    return _RIVAL_CACHE[radiant.RIVAL]


def cmd_predict(args) -> None:
    specs = catalog.select(args.domain, args.series)
    series = _load(specs, args.data_dir, refresh=args.refresh, status=args.out_dir / "run_status.json", stage="predict")
    # The model under test, both Seldons and any --compare rivals, so the ledger becomes a head-to-head record.
    names = list(dict.fromkeys([args.model, LAWS, radiant.CORE, *args.compare]))
    if args.ensemble:
        names = list(dict.fromkeys(names + ensemble_members(args)))
    full = {seldon.NAME: seldon_builder(args, series), radiant.NAME: radiant_builder(args, series)}
    rows = pd.concat([ledger.predict(specs, series, load_model(name), extras=full if name == args.model else None)
                      for name in names], ignore_index=True)
    if args.ensemble:
        rows = pd.concat([rows, ledger.ensemble_rows(rows, ensemble_members(args))], ignore_index=True)
    entries = ledger.append(rows, args.ledger)
    ledger.write_seals(entries, args.ledger.parent / ledger.SEALS.name)
    print(f"Recorded {len(rows)} predictions for {rows['series_id'].nunique()} series in {args.ledger}")
    # Volatility: GARCH, EWMA, last month's and what each model's fresh range implies, sealed beside it.
    vol_rows = volatility.forecast_rows(specs, series, rows)
    if not vol_rows.empty:
        vol_entries = volatility.append(vol_rows, _vol_path(args, "ledger"))
        ledger.write_seals(vol_entries, _vol_path(args, "seals"), **volatility.LAYOUT)
        print(f"Recorded {len(vol_rows)} volatility forecasts for {vol_rows['series_id'].nunique()} markets in {_vol_path(args, 'ledger')}")
    # Event odds: the chance of a spike or a lull four weeks ahead, read off the same sealed ranges.
    event_rows = events.forecast_rows(specs, series, rows)
    if not event_rows.empty:
        event_entries = events.append(event_rows, _event_path(args, "ledger"))
        ledger.write_seals(event_entries, _event_path(args, "seals"), **events.LAYOUT)
        print(f"Recorded {len(event_rows)} event odds for {event_rows['series_id'].nunique()} series in {_event_path(args, 'ledger')}")
    for series_id, group in rows[rows["model"] == args.model].groupby("series_id"):
        spec = catalog.by_id(series_id)
        report.plot_fan(series[series_id], group, spec.description, args.out_dir)
    story.plot_outlook(series, rows, args.model, args.out_dir,
                       titles={s.id: s.description for s in specs})


def cmd_ask(args) -> None:
    """Run the model live on one series (from the catalog or your own CSV) and print its forecast."""
    if bool(args.target) == bool(args.csv):
        raise SystemExit("Name one catalog series (e.g. `psychohistory ask sp500`) or pass --csv FILE.")
    if args.csv:
        series, series_id, spec = ask.read_csv(args.csv), args.csv.stem, None
        freq, horizon = args.freq or ask.guess_freq(series), args.horizon or 28
    else:
        try:
            spec = catalog.by_id(args.target)
        except KeyError:
            raise SystemExit(f"No series called {args.target!r}. Known ids: " + ", ".join(s.id for s in catalog.CATALOG)) from None
        try:
            series = data.fetch(spec, args.data_dir, refresh=args.refresh)
        except Exception as exc:  # no cache and no network: say so instead of a traceback
            raise SystemExit(f"Could not load {spec.id}: {exc}. Run `psychohistory fetch` with a network connection first.") from None
        series_id, freq, horizon = spec.id, args.freq or spec.freq, args.horizon or spec.horizon
    model = load_model(args.model)
    windows = seldon_shares(args, {spec.id: series}) if spec is not None else []
    area = radiant.area(spec) if spec is not None else None
    table, council, used = ask.ask(series, model, horizon, freq, windows=windows, area=area, above=args.above)
    name = "TimesFM" if args.model.startswith("timesfm") else args.model
    print(f"{spec.description if spec else series_id}: {len(series)} values up to {series.index[-1].date()}\n")
    print(ask.describe(table, float(series.iloc[-1]), name, args.above))
    print("\n" + seldon.explain_own(used) + " " + seldon.explain(council))
    if args.save:
        args.save.parent.mkdir(parents=True, exist_ok=True)
        table.to_csv(args.save, index=False)
        print(f"\nSaved every step to {args.save}")
    if args.seal:
        if spec is None:
            raise SystemExit("--seal needs a catalog series: the scorer re-downloads it to check the forecast.")
        rows = ask.ledger_rows(table, series, spec.id, spec.domain, spec.scale, args.model, date.today().isoformat())
        ledger.append(rows, args.ledger)
        print(f"Sealed {len(rows)} rows in {args.ledger}; `psychohistory score` checks them as the dates pass.")


def cmd_desk(args) -> None:
    """A forecast desk note for each named market: catalog ids, Yahoo tickers or --csv files."""
    targets = [(t, None) for t in args.targets] + [(p.stem, p) for p in args.csv or []]
    if not targets:
        raise SystemExit("Name at least one market, e.g. `psychohistory desk gold MSFT ETH-USD`, or pass --csv FILE.")
    model = load_model(args.model)
    others = [load_model(name) for name in dict.fromkeys([LAWS, "naive", "drift", *args.compare]) if name != args.model]
    for target, path in targets:
        if path is not None:
            series = ask.read_csv(path)
            spec = catalog.SeriesSpec(f"desk_{target}", "markets", "csv", {"ticker": path.name},
                                      ask.guess_freq(series), args.horizon or 20, "individual", path.stem)
        else:
            spec = desk.spec_for(target, args.horizon)
            cached = data.cache_path(spec, args.data_dir)
            stale = cached.exists() and time.time() - cached.stat().st_mtime > 12 * 3600  # a desk wants today's prices
            try:
                series = data.fetch(spec, args.data_dir, refresh=args.refresh or stale)
            except Exception as exc:  # no cache and no network, or an unknown ticker
                print(f"Could not load {target}: {exc}")
                continue
        note = desk.build(spec, series, model, others, levels=args.level, windows=args.windows)
        files = desk.write(note, args.desk_dir)
        print(desk.note(note))
        print("Wrote " + ", ".join(str(f) for f in files) + "\n")


def cmd_monitor(args) -> None:
    """The long-term record: every sealed forecast that came due, by model and area, the test
    against "no change" and the drift alarms."""
    scored = ledger.read(args.scored)
    results, _ = _results(args)
    summary = backtest.summarize(results) if results is not None else None
    print(monitor.describe(scored, args.model, summary))
    if args.save and scored is not None:
        args.save.parent.mkdir(parents=True, exist_ok=True)
        monitor.by_month(scored).to_csv(args.save, index=False)
        print(f"\nSaved the month-by-month record to {args.save}")


def cmd_brief(args) -> None:
    """What changed since the last run: forecasts that came due, changes of mind, streaks."""
    out = brief.build(ledger.read(args.ledger), ledger.read(args.scored), args.model, web._title)
    print(brief.text(out))
    if args.write:
        print(f"Saved to {brief.write(out, args.out_dir / brief.BRIEF.name)}")


def _vol_path(args, kind: str) -> Path:
    """The volatility ledger's files sit beside the main ledger."""
    name = {"ledger": volatility.VOL_LEDGER, "scored": volatility.VOL_SCORED, "seals": volatility.VOL_SEALS}[kind].name
    return args.ledger.parent / name


def _vol_seals(args) -> pd.DataFrame | None:
    entries = volatility.read(_vol_path(args, "ledger"))
    return ledger.verify(entries, _vol_path(args, "seals"), **volatility.LAYOUT) if entries is not None else None


def cmd_vol(args) -> None:
    """Volatility forecasts: the backtest across markets (``--backtest`` reruns it from the data and
    the saved paths) and the sealed volatility record so far."""
    if args.backtest:
        specs = [s for s in catalog.select(args.domain, args.series) if volatility.horizons(s.freq) and s.domain == "markets"]
        series = _load(specs, args.data_dir)
        paths = _results(args)[1]
        frames = volatility.backtest_all(specs, series, paths)
        rows = pd.concat(full, ignore_index=True) if (full := [f for f in frames if not f.empty]) else pd.DataFrame()
        if rows.empty:
            print("No market had enough data for a volatility backtest. Try `psychohistory fetch` first.")
            return
        args.out_dir.mkdir(parents=True, exist_ok=True)
        rows.to_csv(args.out_dir / "vol_backtest.csv", index=False)
        volatility.summarize(rows).to_csv(args.out_dir / "vol_summary.csv", index=False)
    summary_file = args.out_dir / "vol_summary.csv"
    summary = pd.read_csv(summary_file) if summary_file.exists() else None
    print(volatility.describe(summary, volatility.live_record(volatility.read(_vol_path(args, "scored")))))


def _event_path(args, kind: str) -> Path:
    """The event ledger's files sit beside the main ledger."""
    name = {"ledger": events.EVENT_LEDGER, "scored": events.EVENT_SCORED, "seals": events.EVENT_SEALS}[kind].name
    return args.ledger.parent / name


def _event_seals(args) -> pd.DataFrame | None:
    entries = events.read(_event_path(args, "ledger"))
    return ledger.verify(entries, _event_path(args, "seals"), **events.LAYOUT) if entries is not None else None


def _bet_path(args, kind: str) -> Path:
    """The betting ledger's files sit beside the main ledger too."""
    name = {"ledger": bets.BET_LEDGER, "scored": bets.BET_SCORED, "seals": bets.BET_SEALS}[kind].name
    return args.ledger.parent / name


def _bets(args) -> dict | None:
    entries = bets.read(_bet_path(args, "ledger"))
    if entries is None:
        return None
    return {"entries": entries, "scored": bets.read(_bet_path(args, "scored")),
            "seals": bets.verify(entries, _bet_path(args, "seals"))}


def _event_now(args, data: dict[str, pd.Series] | None = None) -> pd.DataFrame | None:
    """The newest sealed event odds; before the first sealed batch, the odds the newest sealed
    forecasts imply (computed from the same sealed quantiles and the history up to their last day)."""
    entries = events.read(_event_path(args, "ledger"))
    if entries is not None and not entries.empty:
        return entries[entries["made_on"] == entries["made_on"].max()]
    main = ledger.read(args.ledger)
    if main is None or main.empty:
        return None
    latest = main[main["made_on"] == main["made_on"].max()]
    specs = [s for s in catalog.CATALOG if events.eligible(s) and s.id in set(latest["series_id"])]
    data = data if data is not None else _load(specs, args.data_dir)
    return events.forecast_rows(specs, data, latest)


def cmd_events(args) -> None:
    """Event odds: the chance of a spike or a lull in world news and technology attention four weeks
    ahead, the backtest (``--backtest`` reruns it from the data and the saved paths) and the sealed
    record so far."""
    specs = [s for s in catalog.select(args.domain, args.series) if events.eligible(s)]
    series = _load(specs, args.data_dir)
    if args.backtest:
        paths = _results(args)[1]
        frames = [events.backtest(spec, series[spec.id], paths) for spec in specs if spec.id in series]
        rows = pd.concat(full, ignore_index=True) if (full := [f for f in frames if not f.empty]) else pd.DataFrame()
        if rows.empty:
            print("No series had enough data and saved backtest paths for event odds. Run `psychohistory backtest` first.")
        else:
            args.out_dir.mkdir(parents=True, exist_ok=True)
            rows.to_csv(args.out_dir / "event_backtest.csv", index=False)
            events.summarize(rows).to_csv(args.out_dir / "event_summary.csv", index=False)
    summary_file = args.out_dir / "event_summary.csv"
    summary = pd.read_csv(summary_file) if summary_file.exists() else None
    print(events.describe(summary, events.live_record(events.read(_event_path(args, "scored"))), _event_now(args, series)))


def cmd_bets(args) -> None:
    """Betting odds: seal today's Polymarket prices on the most-traded real-world questions and
    score the ones that have settled (``--show`` only prints what is already sealed)."""
    paths = [_bet_path(args, k) for k in ("ledger", "scored", "seals")]
    if not args.show:
        done = bets.run(*paths)
        print(f"Sealed the betting odds on {done['sealed']} questions in {paths[0]}; {done['settled']} questions settled so far.")
    print(bets.describe(bets.read(paths[0]), bets.read(paths[1])))


def cmd_follow(args) -> None:
    """Would following the forecasts have made money? Replays the backtest's market windows as
    trades, with costs, against simply holding the markets."""
    paths = _results(args)[1]
    print(follow.describe(follow.replay(follow.windows(paths), cost=args.cost) if paths is not None else None))


def cmd_health(args) -> None:
    """Source health: every series' download record across runs, worst first."""
    titles = {s.id: s.description for s in catalog.CATALOG}
    print(health.describe(health.payload(health.read(args.out_dir / health.HEALTH.name), titles)))


def cmd_hype(args) -> None:
    """The hype cycle: each technology's phase from its Wikipedia views since 2015, adoption beside
    it, and the monthly backtest of what the phases foretold for the next 90 days."""
    ids = {sid for sid, _, adopt in hype.TECH} | {adopt for _, _, adopt in hype.TECH if adopt}
    series = _load([s for s in catalog.CATALOG if s.id in ids], args.data_dir)
    rows = hype.backtest(series)
    if args.save and not rows.empty:
        args.save.parent.mkdir(parents=True, exist_ok=True)
        rows.to_csv(args.save, index=False)
    print(hype.describe(hype.payload(series, rows)))
    if args.save and not rows.empty:
        print(f"\nEvery monthly call written to {args.save}")


def _spike_path(args) -> Path:
    """The spike ledger sits beside the main ledger."""
    return args.ledger.parent / spikes.SPIKE_LEDGER.name


def cmd_spikes(args) -> None:
    """Spike watch: news, politics and technology attention that jumped to twice its usual level or
    more, where each rule and TimesFM say it will be four weeks on, the backtest over every spike in
    the history, and (``--seal``) the live calls sealed once each, on the first weekly forecast
    after the peak."""
    specs = [s for s in catalog.CATALOG if spikes.eligible(s)]
    series = _load(specs + [catalog.by_id(m) for m, _ in spikes.MARKETS], args.data_dir)
    entries, path = ledger.read(args.ledger), _spike_path(args)
    if args.seal:
        rows = spikes.seal_rows(series, entries, specs, spikes.read(path))
        if not rows.empty:
            spikes.append(rows, path)
        print(f"Sealed {len(rows)} new spike call{'s' if len(rows) != 1 else ''} in {path}.\n")
    paths = _results(args)[1]
    if args.save:
        rows = spikes.backtest(series, paths, specs)
        args.save.parent.mkdir(parents=True, exist_ok=True)
        rows.to_csv(args.save, index=False)
    print(spikes.describe(spikes.payload(series, specs, paths, entries, spikes.read(path), {s.id: s.description for s in catalog.CATALOG})))


def cmd_tally(args) -> None:
    """The track record in plain words: every sealed call (higher or lower, more or less in the news,
    warmer or cooler) against what happened, the running tally since the first forecast, and what it
    says now for about a week ahead."""
    scored = pd.read_csv(args.scored) if args.scored.exists() else None
    entries = pd.read_csv(args.ledger) if args.ledger.exists() else None
    p = tally.payload(scored, entries, {s.id: s.freq for s in catalog.CATALOG})
    print(tally.describe(p))
    if args.save and p and p.get("days"):
        rows = [dict(zip(["series_id", "area", "call", "chance", "right", "change", "made_on", "from", "what_happened"], c), day=d["date"])
                for d in p["days"] for c in d["calls"]]
        args.save.parent.mkdir(parents=True, exist_ok=True)
        pd.DataFrame(rows).to_csv(args.save, index=False)
        print(f"\nEvery call written to {args.save}")


def cmd_wire(args) -> None:
    """The world wire: the newest headlines for every topic, for the app's World terminal."""
    specs = wire.prioritize(catalog.select(args.domain, args.series), wire.read(args.out_dir / wire.WIRE.name))
    news = wire.fetch(specs, records=args.records)
    path = wire.write(news, args.out_dir / wire.WIRE.name)
    count = sum(len(t["articles"]) for t in news["topics"].values())
    print(f"Wrote {count} headlines for {len(news['topics'])} topics to {path}" + (f"; {len(news['failed'])} topics failed" if news["failed"] else ""))


def cmd_verify(args) -> None:
    """Check every fingerprinted batch of the ledgers is exactly as it was sealed."""
    entries = ledger.read(args.ledger)
    seals = args.ledger.parent / ledger.SEALS.name
    if entries is None:
        raise SystemExit(f"No ledger at {args.ledger}.")
    raw = ledger.load(args.ledger)  # the file as written, not renamed for display
    checks = [("forecast", ledger.verify(raw, seals), seals), ("volatility", _vol_seals(args), _vol_path(args, "seals")),
              ("event", _event_seals(args), _event_path(args, "seals")),
              ("betting", (_bets(args) or {}).get("seals"), _bet_path(args, "seals"))]
    failed = False
    for kind, checked, path in checks:
        if checked is None or checked.empty:
            print(f"No {kind} fingerprints yet in {path}; `psychohistory {'bets' if kind == 'betting' else 'predict'}` writes them with every batch.")
            continue
        bad = checked[checked["status"] != "ok"]
        print(f"{len(checked) - len(bad)} of {len(checked)} sealed {kind} batches match their fingerprints ({checked['rows'].sum()} rows).")
        for r in bad.itertuples():
            print(f"  {r.made_on} {r.model}: {r.status}")
        failed |= not bad.empty
    if failed:
        raise SystemExit(1)


def cmd_record(args) -> None:
    """Print one series' track record: every backtest window and every opened sealed forecast."""
    windows, _ = _results(args)
    scored = ledger.read(args.scored)
    known = set(windows["series_id"]) if windows is not None else set()
    if scored is not None:
        known |= set(scored["series_id"])
    if args.target not in known:
        hint = ", ".join(sorted(known)) if known else "none yet; run `psychohistory run` first"
        raise SystemExit(f"No record for {args.target!r}. Series with a record: {hint}")
    print(story.series_record(args.target, windows, scored, args.model))


def cmd_score(args) -> None:
    if not args.ledger.exists():
        print(f"No ledger at {args.ledger}; run `psychohistory predict` first.")
        return
    entries = ledger.read(args.ledger)
    specs = [s for s in catalog.CATALOG if s.id in set(entries["series_id"])]
    series = _load(specs, args.data_dir, refresh=args.refresh)
    scored = ledger.score(entries, series)
    args.scored.parent.mkdir(parents=True, exist_ok=True)
    scored.to_csv(args.scored, index=False)
    story.plot_track_record(scored, args.model, args.out_dir)
    table = ledger.ledger_summary(scored)
    print(table.to_string(index=False) if not table.empty else "No predictions have reached their target date yet.")
    vol_entries = volatility.read(_vol_path(args, "ledger"))
    if vol_entries is not None:
        vol_specs = [s for s in catalog.CATALOG if s.id in set(vol_entries["series_id"])]
        vol_data = {**series, **_load([s for s in vol_specs if s.id not in series], args.data_dir)}
        vol_scored = volatility.score(vol_entries, vol_data, {s.id: s.freq for s in vol_specs})
        vol_scored.to_csv(_vol_path(args, "scored"), index=False)
        print(f"Scored {len(vol_scored)} sealed volatility forecasts.")
    event_entries = events.read(_event_path(args, "ledger"))
    if event_entries is not None:
        event_specs = [s for s in catalog.CATALOG if s.id in set(event_entries["series_id"])]
        event_data = {**series, **_load([s for s in event_specs if s.id not in series], args.data_dir)}
        event_scored = events.score(event_entries, event_data, {s.id: s.domain for s in event_specs})
        event_scored.to_csv(_event_path(args, "scored"), index=False)
        print(f"Scored {len(event_scored)} sealed event odds.")


def cmd_run(args) -> None:
    """Everything in order: fetch fresh data, record forecasts, score old ones, backtest."""
    cmd_fetch(args)
    cmd_predict(args)
    cmd_score(args)
    if args.skip_backtest:
        if (args.out_dir / "backtest_windows.csv").exists():
            cmd_report(args)
    else:
        cmd_backtest(args)
    args.backtest = True
    cmd_vol(args)
    cmd_events(args)
    args.show = False
    try:  # betting odds need Polymarket; a run without it still finishes
        cmd_bets(args)
    except Exception as exc:
        log.warning("betting odds skipped: %s", exc)
    args.records = wire.RECORDS
    cmd_wire(args)
    args.demo = False
    cmd_export(args)


def _results(args) -> tuple[pd.DataFrame | None, pd.DataFrame | None]:
    """The saved backtest windows and paths, a run from before the full Seldon brought up to date
    (``backtest.upgrade_run``)."""
    read = lambda p: pd.read_csv(p) if p.exists() and p.stat().st_size > 1 else None  # noqa: E731
    results, paths = read(args.out_dir / "backtest_windows.csv"), read(args.out_dir / "backtest_paths.csv")
    if results is not None and paths is not None:
        results, paths, upgraded = backtest.upgrade_run(results, paths, args.model)
        if upgraded:
            log.info("this run's Seldon was the crowd laws alone: renamed seldon-laws, full Seldon replayed from its paths")
    return results, paths


def cmd_report(args) -> None:
    results, _ = _results(args)
    if results is None:
        print(f"No backtest results in {args.out_dir}; run `psychohistory backtest` first.")
        return
    summary = backtest.summarize(results)
    _write_report(args, results, summary)


def _write_report(args, results: pd.DataFrame, summary: pd.DataFrame) -> None:
    ledger_table = None
    scored, entries = ledger.read(args.scored), ledger.read(args.ledger)
    if scored is not None:
        ledger_table = ledger.ledger_summary(scored)
    latest = ledger.latest(entries) if entries is not None else None
    steps_path = args.out_dir / "skill_by_step.csv"
    by_step = pd.read_csv(steps_path) if steps_path.exists() else None
    report.plot_skill(summary, args.out_dir, args.model)
    story.write_scorecards(
        args.out_dir, story.scorecard(summary, args.model, by_step, results), args.model, date.today().isoformat()
    )
    paths = _results(args)[1]
    paths = pd.DataFrame() if paths is None else paths
    headline = story.pick_headline_series(paths)
    headline_data = _load([catalog.by_id(headline)], args.data_dir) if headline else {}
    if headline in headline_data:
        story.replay_gif(
            headline_data[headline], paths[paths["series_id"] == headline], catalog.by_id(headline).description,
            args.out_dir / "plots" / "replay.gif",
        )
    if by_step is not None:
        report.plot_horizon(by_step, args.model, args.out_dir)
    path = report.write_report(results, summary, args.model, ledger_table, args.out_dir, latest, by_step, scored)
    print(f"Report written to {path}")
    data_for_fans = {}
    if latest is not None and not latest.empty:
        specs = [s for s in catalog.CATALOG if s.id in set(latest["series_id"])]
        data_for_fans = _load(specs, args.data_dir)
    if headline in headline_data:
        data_for_fans.setdefault(headline, headline_data[headline])
    board = dashboard.write_dashboard(
        results, summary, args.model, args.out_dir, by_step, latest, entries, data_for_fans,
        paths=paths[paths["series_id"] == headline] if headline else None, headline=headline,
        scored=scored,
    )
    if board:
        print(f"Dashboard written to {board}")


def cmd_simulate(args) -> None:
    """Seldon's law in a toy world: no downloads, runs in seconds."""
    tide, people = simulate.simulate_crowd(seed=args.seed)
    table = simulate.crowd_predictability(tide, people)
    print(table.assign(predictable_share=table["predictable_share"].map("{:.0%}".format)).to_string(index=False))
    gif = simulate.crowd_gif(args.out_dir / "plots" / "seldon_crowd.gif", seed=args.seed)
    if gif:
        print(f"Animation written to {gif}")


def _payload(args, demo: bool = False) -> dict | None:
    """The web app's data from local results, or None when there is nothing to show yet."""
    if demo:
        return web.demo_payload()
    windows = args.out_dir / "backtest_windows.csv"
    if not windows.exists() and not args.ledger.exists():
        return None
    read = lambda p: pd.read_csv(p) if p.exists() and p.stat().st_size > 1 else None  # noqa: E731
    (results, paths), by_step = _results(args), read(args.out_dir / "skill_by_step.csv")
    entries, scored = ledger.read(args.ledger), ledger.read(args.scored)
    ids = set()
    for frame in (paths, entries):
        if frame is not None:
            ids |= set(frame["series_id"])
    specs = [s for s in catalog.CATALOG if s.id in ids]
    status = args.out_dir / "run_status.json"
    run = json.loads(status.read_text()) if status.exists() else None
    seals = ledger.verify(ledger.load(args.ledger), args.ledger.parent / ledger.SEALS.name) if args.ledger.exists() else None
    vol = {"summary": read(args.out_dir / "vol_summary.csv"), "ledger": volatility.read(_vol_path(args, "ledger")),
           "scored": volatility.read(_vol_path(args, "scored")), "seals": _vol_seals(args)}
    data = _load(specs, args.data_dir)
    event = {"summary": read(args.out_dir / "event_summary.csv"), "now": _event_now(args, data), "rows": read(args.out_dir / "event_backtest.csv"),
             "scored": events.read(_event_path(args, "scored")), "seals": _event_seals(args)}
    out = web.build_payload(args.model, results, by_step, paths, entries, scored, data, run_status=run,
                            seals=seals, vol=vol, wire=wire.read(args.out_dir / wire.WIRE.name), events=event,
                            bet_odds=_bets(args), sources=health.read(args.out_dir / health.HEALTH.name),
                            spike_sealed=spikes.read(_spike_path(args)))
    race_index = args.out_dir / "web" / "race" / "index.json"
    if race_index.exists():  # the race chart's scores; the full race loads per series
        out["race"] = json.loads(race_index.read_text())
    return out


def cmd_fastlane(args) -> None:
    """The fast lane: does anything we follow move before markets do? A lead-lag scan, the fear clock
    and next week's move sizes, all scored on years no fit had seen."""
    specs = [s for s in catalog.CATALOG if s.id in set(fastlane.markets()) | set(fastlane.attention())]
    vix = args.out_dir / "web" / "race" / "vix.json"  # the race's replayed TimesFM calls, written by `psychohistory race` just before
    try:
        race_vix = json.loads(vix.read_text()) if vix.exists() else None
    except ValueError:
        race_vix = None
    p = fastlane.payload(_load(specs, args.data_dir), test_from=args.test_from, race=race_vix)
    print(fastlane.describe(p))
    path = fastlane.write(p, args.out_dir / "web" / "fastlane.json")
    if path:
        print(f"\nFast lane written to {path}")


def cmd_race(args) -> None:
    """The race: TimesFM, Radiant and Seldon against what happened, replayed back up to ten years
    (growing by ``--grow`` TimesFM windows per series per run) and sealed from the first forecast on."""
    cache = race.load_cache(args.out_dir / "race")
    if cache.empty:
        bt = args.out_dir / "backtest_paths.csv"
        cache = race.seed(pd.read_csv(bt) if bt.exists() else None)
    series = _load([s for s in catalog.CATALOG if race.eligible(s)], args.data_dir)
    added = 0
    if args.grow > 0:
        cache, added = race.grow(series, load_model(args.stand_in or race.MODEL), cache, limit=args.grow, years=args.years)
    race.save_cache(cache, args.out_dir / "race")
    book = race.build(race.paths(series, cache), ledger.read(args.scored))
    n = race.write(book, args.out_dir / "web" / "race")
    print(race.describe(book))
    print(f"\n{added} new TimesFM windows; {cache.groupby(['series_id', 'origin']).ngroups if len(cache) else 0} kept. "
          f"Race for {n} series written to {args.out_dir / 'web' / 'race'}")


def cmd_stocks(args) -> None:
    """The Stocks desk: quant rules, the crowd-psychology model and our own models calling every market
    up or down for tomorrow, next week, next month and next year, each scored walk-forward."""
    import json
    from . import quant
    series = _load(quant.specs(), args.data_dir)
    table = quant.backtest(series)
    empty = pd.DataFrame(columns=["series_id", "frame", "rule", "n", "hit", "share"])
    scores = quant.score(table) if len(table) else empty
    # The last twelve months on their own: has each method's record held up lately?
    recent, starts = quant.recent_scores(table)
    moods = quant.mood_scores(table)
    since = quant.recent_since(table[table["frame"] == "day"]) if len(table) else None
    cache = race.load_cache(args.out_dir / "race")
    if len(cache):
        mk = {s.id for s in quant.specs()}
        cache = cache[cache["series_id"].isin(mk)]
        paths = race.paths({k: v for k, v in series.items() if k in mk}, cache)
        scores = pd.concat([scores, quant.model_scores(paths, series)], ignore_index=True)
        if since is not None:
            recent = pd.concat([recent, quant.model_scores(paths, series, since)], ignore_index=True)
        for mood in moods:
            moods[mood] = pd.concat([moods[mood], quant.model_scores(paths, series, mood=mood)], ignore_index=True)
    scores.to_csv(args.out_dir / "stocks_scores.csv", index=False)
    led = pd.read_csv(args.ledger) if args.ledger.exists() else None
    book = quant.payload(series, table, scores, led, recent=recent, recent_from=starts, moods=moods)
    path = args.out_dir / "web" / "stocks.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(book, separators=(",", ":"), allow_nan=False))
    print(quant.describe(scores))
    print(f"\nStocks desk for {len(book['markets'])} stocks and indexes written to {path}")


def cmd_export(args) -> None:
    """Write the web app's data file from local results (run after backtest/predict/score)."""
    payload = _payload(args, args.demo)
    if payload is None:
        print("No results yet; run `psychohistory run` first (or use --demo).")
        return
    path = web.write_data_js(payload, args.out_dir / "web" / "data.js")
    print(f"App data written to {path}")
    if not args.demo and payload.get("year"):
        print(f"Year ledger written to {yearbook.write_csv(payload['year'], args.out_dir)}")


def cmd_site(args) -> None:
    """Build the static app (the same one GitHub Pages serves) into a folder."""
    data_js = args.out_dir / "web" / "data.js"
    payload = web.demo_payload() if args.demo else None
    out = web.build_site(args.site_dir, data_js=None if args.demo else data_js, payload=payload)
    print(f"Site built in {out}/ (open {out / 'app' / 'index.html'})")


def cmd_offline(args) -> None:
    """The whole app and your newest results in one HTML file that opens without internet."""
    import tempfile

    payload = _payload(args, args.demo)
    if payload is None:
        print("No local results yet, so the copy holds demo data. Run `psychohistory run` for real forecasts.")
    with tempfile.TemporaryDirectory() as tmp:
        site = web.build_site(Path(tmp) / "site", payload=payload)
        path = offline.bundle(site, args.out)
    print(f"Offline copy written to {path} ({path.stat().st_size / 1e6:.1f} MB). Double-click it to open; no internet needed.")


def cmd_app(args) -> None:
    """The full local version: refresh the app's data from your own results and open it."""
    import functools
    import http.server
    import threading
    import webbrowser

    payload = _payload(args, args.demo)
    out = web.build_site(args.site_dir, payload=payload)
    if payload is None:
        print("No local results yet, so the app shows demo data. Run `psychohistory run` for real forecasts.")
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(out))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", args.port), handler)
    url = f"http://127.0.0.1:{args.port}/app/"
    print(f"World Predictor is running at {url}  (Ctrl+C to stop)")
    print(f"Offline copy (one file, opens without internet): {out / offline.FILE_NAME}")
    if not args.no_browser:
        threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="psychohistory", description=__doc__)
    parser.add_argument("-v", "--verbose", action="store_true")
    sub = parser.add_subparsers(dest="command", required=True)

    def common(p):
        p.add_argument("--domain", action="append", choices=catalog.DOMAINS, help="limit to a domain (repeatable)")
        p.add_argument("--series", action="append", help="limit to a series id (repeatable)")
        p.add_argument("--model", default="timesfm-2.5", help="model under test: timesfm-2.5 (default), timesfm-3, chronos-bolt, chronos-2, seldon-laws, auto-ets, auto-arima, naive, drift, mean (Seldon itself always runs beside it)")
        p.add_argument("--compare", action="append", default=[], metavar="MODEL",
                       help="rival model to run alongside, e.g. --compare chronos-bolt (repeatable)")
        p.add_argument("--ensemble", action="store_true",
                       help="also score the average of the model, its rivals and AutoETS (quantile averaging)")
        p.add_argument("--data-dir", type=Path, default=Path("data"))
        p.add_argument("--out-dir", type=Path, default=Path("results"))
        p.add_argument("--ledger", type=Path, default=ledger.LEDGER)
        p.add_argument("--scored", type=Path, default=ledger.SCORED)
        p.add_argument("--refresh", action="store_true", help="re-download data instead of using the cache")

    p = sub.add_parser("fetch", help="download all series into the data cache")
    common(p)
    p.set_defaults(func=cmd_fetch)

    p = sub.add_parser("backtest", help="rolling-origin backtest against baselines, then write the report")
    common(p)
    p.add_argument("--windows", type=int, default=12, help="forecast origins per series")
    p.set_defaults(func=cmd_backtest)

    p = sub.add_parser("predict", help="forecast the future and record it in the prediction ledger")
    common(p)
    p.set_defaults(func=cmd_predict)

    p = sub.add_parser("ask", help="run the model live on one series or your own CSV and print its forecast")
    common(p)
    p.add_argument("target", nargs="?", help="a catalog series id, e.g. sp500 (see src/psychohistory/catalog.py)")
    p.add_argument("--csv", type=Path, help="your own series instead: a CSV of date,value rows")
    p.add_argument("--horizon", type=int, help="steps ahead (default: the series' own, or 28)")
    p.add_argument("--freq", help='step size for dating the forecast: "D" days, "B" weekdays (default: guessed)')
    p.add_argument("--above", type=float, metavar="LEVEL", help="also give the chance of ending above LEVEL")
    p.add_argument("--save", type=Path, metavar="FILE", help="write every step to a CSV")
    p.add_argument("--seal", action="store_true", help="write the forecast to the prediction ledger to be scored later")
    p.set_defaults(func=cmd_ask)

    p = sub.add_parser("desk", help="forecast desk note for any market: catalog id or Yahoo ticker, with odds, volatility and a track record")
    common(p)
    p.add_argument("targets", nargs="*", help="catalog ids or Yahoo Finance tickers, e.g. gold MSFT ^FTSE ETH-USD EURUSD=X")
    p.add_argument("--csv", type=Path, nargs="+", help="your own price history: CSVs of date,value rows")
    p.add_argument("--horizon", type=int, help="steps ahead (default: the series' own, 20 trading days for a ticker)")
    p.add_argument("--level", type=float, nargs="+", help="price levels to give the chance of ending above")
    p.add_argument("--windows", type=int, default=8, help="past windows to backtest each model on (default 8)")
    p.add_argument("--desk-dir", type=Path, default=Path("results/desk"), help="where the notes go (default results/desk)")
    p.set_defaults(func=cmd_desk)

    p = sub.add_parser("monitor", help="the long-term record of sealed forecasts against reality, with drift alarms")
    common(p)
    p.add_argument("--save", type=Path, metavar="FILE", help="also write the month-by-month record to a CSV")
    p.set_defaults(func=cmd_monitor)

    p = sub.add_parser("brief", help="what changed since the last run: forecasts that came due, changes of mind, streaks")
    common(p)
    p.add_argument("--write", action="store_true", help="also save it to results/BRIEF.md")
    p.set_defaults(func=cmd_brief)

    p = sub.add_parser("vol", help="volatility forecasts (GARCH, EWMA, TimesFM-implied) against what happened")
    common(p)
    p.add_argument("--backtest", action="store_true", help="rerun the volatility backtest from the data and the saved paths")
    p.set_defaults(func=cmd_vol)

    p = sub.add_parser("events", help="event odds: the chance of a spike or a lull in news and tech attention, against climatology")
    common(p)
    p.add_argument("--backtest", action="store_true", help="rerun the event-odds backtest from the data and the saved paths")
    p.set_defaults(func=cmd_events)

    p = sub.add_parser("bets", help="betting odds: seal Polymarket's prices on real-world questions and score them when they settle")
    common(p)
    p.add_argument("--show", action="store_true", help="only print the sealed betting odds and their record (no connection needed)")
    p.set_defaults(func=cmd_bets)

    p = sub.add_parser("follow", help="would following the forecasts have made money? the backtest's market windows as trades, with costs, against holding")
    common(p)
    p.add_argument("--cost", type=float, default=follow.COST, help="cost of each trade, each way (default 0.001 = 0.1%%)")
    p.set_defaults(func=cmd_follow)

    p = sub.add_parser("health", help="source health: which series downloaded fresh, run after run, and which keep failing and why")
    common(p)
    p.set_defaults(func=cmd_health)

    p = sub.add_parser("hype", help="the hype cycle: each technology's phase from its Wikipedia views, adoption beside it, and what the phases foretold")
    common(p)
    p.add_argument("--save", type=Path, default=None, help="also write every monthly backtest call to this CSV")
    p.set_defaults(func=cmd_hype)

    p = sub.add_parser("fastlane", help="the fast lane: does anything move before markets do? lead-lag scan, fear clock, next week's move sizes")
    common(p)
    p.add_argument("--test-from", default=fastlane.TEST_FROM, help=f"first held-out day (default {fastlane.TEST_FROM})")
    p.set_defaults(func=cmd_fastlane)

    p = sub.add_parser("stocks", help="the Stocks desk: quant rules, crowd psychology and our models calling every market for a day, week, month and year, scored walk-forward")
    common(p)
    p.set_defaults(func=cmd_stocks)

    p = sub.add_parser("race", help="the race: TimesFM, Radiant and Seldon against what happened, replayed back up to ten years and sealed since")
    common(p)
    p.add_argument("--grow", type=int, default=race.GROW, help=f"new TimesFM windows per series this run (default {race.GROW}; 0: replay only)")
    p.add_argument("--years", type=int, default=race.YEARS, help=f"how far back the race goes (default {race.YEARS} years)")
    p.add_argument("--stand-in", default=None, help=argparse.SUPPRESS)  # a cheap model in TimesFM's place, for timing rehearsals only
    p.set_defaults(func=cmd_race)

    p = sub.add_parser("spikes", help="spike watch: attention that jumped to twice its usual level, where it will be four weeks on, and the record")
    common(p)
    p.add_argument("--seal", action="store_true", help="seal the live calls in predictions/spike_ledger.csv (once per spike)")
    p.add_argument("--save", type=Path, default=None, help="also write every spike in the backtest to this CSV")
    p.set_defaults(func=cmd_spikes)

    p = sub.add_parser("tally", help="the track record in plain words: every call right or wrong since the first forecast, and what it says now")
    common(p)
    p.add_argument("--save", type=Path, default=None, help="also write every settled call to this CSV")
    p.set_defaults(func=cmd_tally)

    p = sub.add_parser("wire", help="the newest headlines for every topic, from GDELT, for the World terminal")
    common(p)
    p.add_argument("--records", type=int, default=wire.RECORDS, help="headlines per topic (default 6)")
    p.set_defaults(func=cmd_wire)

    p = sub.add_parser("verify", help="check every sealed batch of the ledgers still matches its fingerprint")
    common(p)
    p.set_defaults(func=cmd_verify)

    p = sub.add_parser("record", help="print one series' track record: past windows and opened sealed forecasts")
    common(p)
    p.add_argument("target", help="a series id, e.g. gold")
    p.set_defaults(func=cmd_record)

    p = sub.add_parser("score", help="score ledger predictions whose target dates have passed")
    common(p)
    p.set_defaults(func=cmd_score)

    p = sub.add_parser("run", help="fetch, predict, score and backtest in one go")
    common(p)
    p.add_argument("--windows", type=int, default=12, help="forecast origins per series")
    p.add_argument("--skip-backtest", action="store_true", help="only fetch, predict and score")
    p.set_defaults(func=cmd_run)

    p = sub.add_parser("report", help="rebuild results/REPORT.md from saved backtest results")
    common(p)
    p.set_defaults(func=cmd_report)

    p = sub.add_parser("simulate", help="toy agent-based world showing why crowds are more predictable than people")
    p.add_argument("--out-dir", type=Path, default=Path("results"))
    p.add_argument("--seed", type=int, default=0)
    p.set_defaults(func=cmd_simulate)

    p = sub.add_parser("export", help="write the web app's data file (results/web/data.js) from local results")
    common(p)
    p.add_argument("--demo", action="store_true", help="write illustrative demo data instead")
    p.set_defaults(func=cmd_export)

    p = sub.add_parser("site", help="build the static web app (what GitHub Pages serves) into a folder")
    common(p)
    p.add_argument("--site-dir", type=Path, default=Path("build/site"))
    p.add_argument("--demo", action="store_true", help="use illustrative demo data")
    p.set_defaults(func=cmd_site)

    p = sub.add_parser("offline", help="the whole app and your results in one HTML file that opens without internet")
    common(p)
    p.add_argument("--demo", action="store_true", help="use demo data instead of your results")
    p.add_argument("--out", type=Path, default=Path("build") / offline.FILE_NAME, help=f"where to write it (default build/{offline.FILE_NAME})")
    p.set_defaults(func=cmd_offline)

    p = sub.add_parser("app", help="open the World Predictor app on this computer with your own results")
    common(p)
    p.add_argument("--site-dir", type=Path, default=Path("build/site"))
    p.add_argument("--port", type=int, default=8000)
    p.add_argument("--demo", action="store_true", help="use illustrative demo data")
    p.add_argument("--no-browser", action="store_true", help="do not open a browser window")
    p.set_defaults(func=cmd_app)

    args = parser.parse_args(argv)
    logging.basicConfig(level=logging.INFO if args.verbose else logging.WARNING, format="%(levelname)s %(message)s")
    args.func(args)


if __name__ == "__main__":
    main()
