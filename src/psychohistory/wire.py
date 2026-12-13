"""The world wire: what the news says right now about every topic the project forecasts.

The forecasts are numbers; the wire puts words beside them. Once a week (``psychohistory wire``,
run by the weekly workflow) the newest English-language headlines for each topic are taken from
the GDELT Project's article list and written to ``results/wire.json``, which the app's World
terminal shows beside each series. Headlines are context, not inputs: no model reads them.
"""

from __future__ import annotations

import json
import logging
import time
from datetime import datetime, timezone
from pathlib import Path

from . import catalog
from .data import gdelt

WIRE = Path("results/wire.json")
RECORDS = 6

# What to ask GDELT for each series that is not itself a news query.
QUERIES = {
    "sp500": '"S&P 500"', "msci_world": '"global stocks"', "nasdaq100": "Nasdaq", "aapl": '("Apple Inc" OR iPhone)',
    "nvda": "Nvidia", "tsla": "Tesla", "xom": '"Exxon Mobil"', "gold": '"gold price"', "silver": '"silver price"',
    "oil_wti": '"oil prices"', "copper": '"copper price"', "bitcoin": "bitcoin",
    "us10y": '"Treasury yields"', "tlt": '"bond market"', "vix": '"stock market" fear',
    "wiki_llm": '"language model"', "wiki_ai": '"artificial intelligence"', "wiki_quantum": '"quantum computing"',
    "wiki_crispr": "CRISPR", "wiki_ev": '"electric vehicles"', "wiki_fusion": '"fusion energy"',
    "wiki_humanoid": '"humanoid robot"', "adoption_solar": '"solar power"', "adoption_wind": '"wind power"',
    "wiki_battery": '"battery technology"', "wiki_gene_therapy": '"gene therapy"', "wiki_self_driving": '("self-driving" OR robotaxi)',
    "wiki_starship": "Starship SpaceX", "msft": "Microsoft", "amzn": "Amazon", "googl": "(Google OR Alphabet)",
    "ethereum": "(ethereum OR ether)", "natgas": '"natural gas"', "eurusd": '(euro dollar OR "exchange rate")',
    "wiki_smr": '"small modular reactor"', "wiki_ar": '"augmented reality"', "meta": '("Meta Platforms" OR Zuckerberg)',
    "nikkei": "Nikkei", "ftse": '"FTSE 100"', "dax": "DAX", "wheat": '"wheat prices"', "solana": "Solana",
    "jpm": "JPMorgan", "amd": "AMD chips", "corn": '"corn prices"', "usdjpy": '(yen dollar OR "Bank of Japan")',
    "wiki_drones": "drones", "wiki_neuralink": "Neuralink",
    "nflx": "Netflix", "brk": '"Berkshire Hathaway"', "gbpusd": '(pound sterling OR "Bank of England")', "platinum": '"platinum price"',
    "xrp": "XRP", "wiki_vr": '"virtual reality"',
    "visa": '"Visa Inc"', "wmt": "Walmart", "hsi": '"Hang Seng"', "soybeans": "soybeans", "wiki_6g": '"6G"', "wiki_mrna": '"mRNA"',
    "intc": "Intel chips", "ko": "Coca-Cola", "cocoa": '"cocoa prices"', "audusd": '("Australian dollar" OR "Reserve Bank of Australia")',
    "wiki_cultured_meat": '"lab-grown meat"', "wiki_semaglutide": '(Ozempic OR Wegovy OR semaglutide)',
    "dis": "Disney", "pfe": "Pfizer", "coffee": '"coffee prices"', "usdcad": '("Canadian dollar" OR "Bank of Canada")',
    "wiki_heat_pump": '"heat pumps"', "wiki_space_tourism": '"space tourism"',
    "ba": "Boeing", "crm": "Salesforce", "sugar": '"sugar prices"', "usdinr": '("Indian rupee" OR "Reserve Bank of India")',
    "wiki_agi": '"artificial general intelligence"', "wiki_carbon_capture": '"carbon capture"',
    "cost": "Costco", "lly": '("Eli Lilly" OR Mounjaro OR Zepbound)', "palladium": '"palladium prices"', "usdchf": '("Swiss franc" OR "Swiss National Bank")',
    "wiki_vertical_farming": '"vertical farming"', "wiki_hydrogen": '("hydrogen cars" OR "hydrogen vehicles")',
    "orcl": "Oracle", "mcd": "McDonald's", "oil_brent": '("Brent crude" OR OPEC)', "usdmxn": '("Mexican peso" OR "Banxico")',
    "wiki_perovskite": '"perovskite"', "wiki_desalination": '"desalination"',
    "nke": "Nike", "adbe": "Adobe", "usdbrl": '("Brazilian real" OR "Banco Central do Brasil")', "cattle": '"cattle prices"',
    "wiki_exoskeleton": '"exoskeleton"', "wiki_microplastics": '"microplastics"',
    "unh": "UnitedHealth", "avgo": "Broadcom", "usdkrw": '("Korean won" OR "Bank of Korea")', "cotton": '"cotton prices"',
    "wiki_solid_state_battery": '"solid-state battery"', "wiki_synthetic_diamond": '("lab-grown diamond" OR "lab-grown diamonds")',
    "pep": "PepsiCo", "tsm": '(TSMC OR "Taiwan Semiconductor")', "usdzar": '("South African rand" OR "South African Reserve Bank")', "orange_juice": '"orange juice prices"',
    "hd": '"Home Depot"', "ma": "Mastercard", "asml": "ASML", "pg": '"Procter & Gamble"', "cvx": "Chevron", "usdtry": '("Turkish lira" OR "Turkey central bank")', "oats": '"oat prices"',
    "wiki_lidar": "lidar", "ibm": "IBM", "cat": "Caterpillar", "sbux": "Starbucks", "qcom": "Qualcomm", "nvo": "Novo Nordisk", "ge": "GE Aerospace", "shop": "Shopify", "sony": "Sony", "ups": "UPS", "uber": "Uber", "abnb": "Airbnb", "pltr": "Palantir", "spot": "Spotify", "toyota": "Toyota", "sap": '"SAP SE"', "mrk": "Merck", "bac": '"Bank of America"', "lmt": '"Lockheed Martin"', "arm": '"Arm Holdings"', "mu": "Micron", "amat": '"Applied Materials"', "servicenow": "ServiceNow", "rtx": '"RTX Corp"', "unp": '"Union Pacific"', "hsbc": "HSBC", "usdsgd": '"Singapore dollar"', "usdsek": '"Swedish krona"', "usdpln": '"Polish zloty"', "usdcny": '"Chinese yuan"', "usdnok": '"Norwegian krone"', "rice": '"rice prices"', "heating_oil": '"heating oil"', "aluminum": '"aluminium prices"', "lean_hogs": '"hog prices"', "gasoline": '"gasoline prices"', "wiki_starlink": "Starlink", "wiki_ebike": '"e-bike"', "wiki_3d_printing": '"3D printing"', "wiki_sodium_battery": '"sodium-ion"', "wiki_data_center": '"data center"',
    "wiki_digital_twin": '"digital twin"', "wiki_geothermal": '"geothermal"',
}
FIRST = ("news", "politics", "tech")  # the world event predictor's topics come before markets

log = logging.getLogger(__name__)


def prioritize(specs: list[catalog.SeriesSpec], old: dict | None) -> list[catalog.SeriesSpec]:
    """Who asks GDELT first. GDELT throttles hard, so a run seldom reaches every topic before the
    time budget runs out; asking the topics with the oldest headlines first means every topic is
    refreshed within a few runs instead of the same ones each time. Within equally old topics, the
    world event predictor's (news, politics, technology) go before markets."""
    topics = (old or {}).get("topics") or {}

    def key(spec):
        t = topics.get(spec.id) or {}
        when = t.get("fetched") or ("" if t.get("stale") or not t else (old or {}).get("fetched", ""))
        return (when, 0 if spec.domain in FIRST else 1)
    return sorted(specs, key=key)


def query_for(spec: catalog.SeriesSpec) -> str | None:
    if spec.source == "gdelt":
        return spec.params.get("query")
    return QUERIES.get(spec.id)


BUDGET = 600.0  # seconds the whole wire may take: GDELT's back-off can otherwise stall a run for hours


def fetch(specs: list[catalog.SeriesSpec], records: int = RECORDS, fetcher=gdelt.headlines,
          budget: float = BUDGET, clock=time.monotonic) -> dict:
    """Headlines per series; a topic GDELT cannot answer is left out, never filled in. Once
    ``budget`` seconds have gone, the remaining topics are skipped (and keep their last headlines
    when the wire is written with ``keep_old``)."""
    topics, failed = {}, {}
    start = clock()
    for spec in specs:
        query = query_for(spec)
        if not query:
            continue
        if clock() - start > budget:
            failed[spec.id] = "skipped: the wire's time budget ran out"
            continue
        try:
            articles = fetcher(query, records=records)
        except Exception as exc:  # one busy query should not stop the wire
            log.warning("wire: skipping %s: %s", spec.id, exc)
            failed[spec.id] = f"{type(exc).__name__}: {exc}"[:200]
            continue
        if articles:
            topics[spec.id] = {"query": query, "articles": articles,
                               "fetched": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ")}
    return {"fetched": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"), "topics": topics, "failed": failed}


def write(wire: dict, path: Path = WIRE, keep_old: bool = True) -> Path:
    """Save the wire. A topic that failed this time keeps last week's headlines, marked as such."""
    if keep_old and path.exists():
        try:
            old = json.loads(path.read_text())
        except ValueError:
            old = {}
        for sid, topic in (old.get("topics") or {}).items():
            if sid in wire["failed"] and sid not in wire["topics"]:
                wire["topics"][sid] = {**topic, "stale": True}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(wire, indent=1, ensure_ascii=False) + "\n")
    return path


def read(path: Path = WIRE) -> dict | None:
    try:
        return json.loads(path.read_text()) if path.exists() else None
    except ValueError:
        return None
