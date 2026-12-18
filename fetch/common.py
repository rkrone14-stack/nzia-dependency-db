"""Shared helpers: HTTP with retries, JSON-stat 2.0 parsing, metadata."""
from __future__ import annotations

import csv
import itertools
import json
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
CURATED = ROOT / "curated"
PROCESSED = ROOT / "data" / "processed"
HEADERS = {"User-Agent": "nzia-dependency-db (academic, TUM)"}
COMEXT = "https://ec.europa.eu/eurostat/api/comext/dissemination/statistics/1.0/data"


def get_json(url: str, params: dict | list, tries: int = 4) -> dict:
    last = None
    for attempt in range(tries):
        try:
            r = requests.get(url, params=params, headers=HEADERS, timeout=120)
            if r.status_code == 200:
                return r.json()
            last = f"HTTP {r.status_code}: {r.text[:200]}"
            if r.status_code in (400, 404):
                break
        except (requests.RequestException, ValueError) as e:
            last = f"{type(e).__name__}: {e}"
        time.sleep(4 * (attempt + 1))
    raise RuntimeError(last)


def jsonstat_rows(js: dict) -> list[dict]:
    """Flatten a JSON-stat 2.0 dataset into one dict per non-missing cell."""
    ids, sizes = js["id"], js["size"]
    cats = []
    for d in ids:
        idx = js["dimension"][d]["category"]["index"]
        inv = {v: k for k, v in idx.items()} if isinstance(idx, dict) else dict(enumerate(idx))
        cats.append([inv[i] for i in range(len(inv))])
    values = js.get("value", {})
    status = js.get("status", {}) or {}
    if isinstance(values, list):
        values = {str(i): v for i, v in enumerate(values) if v is not None}
    strides = [1] * len(sizes)
    for i in range(len(sizes) - 2, -1, -1):
        strides[i] = strides[i + 1] * sizes[i + 1]
    rows = []
    for k, v in values.items():
        k = int(k)
        row = {}
        for d, s, c in zip(ids, strides, cats):
            row[d] = c[(k // s) % len(c)]
        row["value"] = v
        row["status"] = status.get(str(k), "") if isinstance(status, dict) else ""
        rows.append(row)
    return rows


def read_csv(path: Path) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def split_codes(cell: str) -> list[str]:
    return [c.replace(" ", "") for c in cell.split(";") if c.strip()]


def write_meta(name: str, **info) -> None:
    PROCESSED.mkdir(parents=True, exist_ok=True)
    info["retrieved_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    (PROCESSED / f"{name}.meta.json").write_text(json.dumps(info, indent=2, ensure_ascii=False), encoding="utf-8")


def chunked(seq, n):
    it = iter(seq)
    while chunk := list(itertools.islice(it, n)):
        yield chunk
