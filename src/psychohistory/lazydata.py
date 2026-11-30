"""Split the web app's data file so the first screen loads less.

``app/data/data.js`` holds everything every page shows. Two parts are large and used by one page
each: the Year ledger (``year``, about a third of the file) and the Replay (``replay``). This moves
them to ``app/data/lazy/<key>.json`` and leaves a note in ``data.js`` (``"_lazy": {key: path}``) so
the app fetches each part the first time its page opens, and the service worker keeps a copy for
offline use. Nothing else changes: an unsplit ``data.js`` still works, because the app only fetches
what is missing.

Run it on an assembled site after the one-file offline copy is made (that copy keeps everything
inline):

    python3 src/psychohistory/lazydata.py _site

Standard library only, so the Pages workflow can run it without installing the package.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

LAZY = ("year", "replay")  # key -> the one page that reads it: Year, Replay
PREFIX, SUFFIX = "window.WP_DATA=", ";"


def split(site: Path, keys: tuple[str, ...] = LAZY) -> dict[str, int]:
    """Move ``keys`` out of ``site/app/data/data.js``; returns the bytes moved per key."""
    data_js = Path(site) / "app" / "data" / "data.js"
    if not data_js.is_file():
        return {}
    text = data_js.read_text(encoding="utf-8").strip()
    if not (text.startswith(PREFIX) and text.endswith(SUFFIX)):
        return {}
    payload = json.loads(text[len(PREFIX):-len(SUFFIX)])
    lazy_dir = data_js.parent / "lazy"
    moved, note = {}, dict(payload.get("_lazy") or {})
    for key in keys:
        if key not in payload or payload[key] is None:
            continue
        body = json.dumps(payload.pop(key), separators=(",", ":"), allow_nan=False)
        lazy_dir.mkdir(parents=True, exist_ok=True)
        (lazy_dir / f"{key}.json").write_text(body, encoding="utf-8")
        note[key] = f"lazy/{key}.json"
        moved[key] = len(body)
    if moved:
        payload["_lazy"] = note
        data_js.write_text(PREFIX + json.dumps(payload, separators=(",", ":"), allow_nan=False) + SUFFIX + "\n", encoding="utf-8")
    return moved


if __name__ == "__main__":
    for site in sys.argv[1:] or ["_site"]:
        moved = split(Path(site))
        print(f"{site}: " + (", ".join(f"{k} ({v / 1024:.0f} KB)" for k, v in moved.items()) + " now load when their page opens" if moved else "nothing to split"))
