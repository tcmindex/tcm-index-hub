#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
inject_doi.py — One-shot DOI backfill for the TCM Index Hub.

Workflow
--------
1. Fill the five keys in `doi_registry.json` with real DOIs from Zenodo / Figshare.
2. `python inject_doi.py --check` to validate the registry.
3. `python inject_doi.py` (or `--dry-run` to preview).

What it updates
---------------
* every `README*.md` — the 5 DOI badges (anchor-based, idempotent), the DOI status
  table and the BibTeX `doi = {PENDING_DOI}` field;
* `CITATION.cff` — top-level `doi`, `preferred-citation.doi` and the 4
  `references[].doi` placeholders;
* `.zenodo.json` — `doi` and the 4 `related_identifiers[].identifier` placeholders;
* `repo_naming_manifest.json` — each repo's `platforms.zenodo.url`;
* generates `doi_export_for_website.json` for the `www.tcmindex.top` D1 paper-index table.

Idempotency: badge lines are rebuilt from `doi_registry.json` on every run, so
re-running with new DOIs (or after adding old values to `previous_dois`) is safe.
Pending keys are left untouched and reported as `pending` in the export.

No third-party dependencies — standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REGISTRY = ROOT / "doi_registry.json"
MANIFEST = ROOT / "repo_naming_manifest.json"
STATS_FILE = ROOT / "hub_stats.json"
EXPORT = ROOT / "doi_export_for_website.json"

DOI_RE = re.compile(r"^10\.\d{4,9}/\S+$")
BADGE_RE = re.compile(r"(<!-- DOI_BADGE:([A-Z_]+) -->\r?\n)([^\r\n]*)")

KEY_ORDER = ["hub_doi", "formula_doi", "disease_doi", "syndrome_doi", "herb_doi"]
KEY_TO_ANCHOR = {
    "hub_doi": "HUB",
    "formula_doi": "FORMULA",
    "disease_doi": "DISEASE",
    "syndrome_doi": "SYNDROME",
    "herb_doi": "HERB",
}
ANCHOR_TO_KEY = {v: k for k, v in KEY_TO_ANCHOR.items()}
BADGE_LABEL = {
    "HUB": "Concept DOI",
    "FORMULA": "Formulas DOI",
    "DISEASE": "Diseases DOI",
    "SYNDROME": "Syndromes DOI",
    "HERB": "Herbs DOI",
}
PLACEHOLDER = {
    "hub_doi": "10.5281/zenodo.PENDING_HUB_DOI",
    "formula_doi": "10.5281/zenodo.PENDING_FORMULA_DOI",
    "disease_doi": "10.5281/zenodo.PENDING_DISEASE_DOI",
    "syndrome_doi": "10.5281/zenodo.PENDING_SYNDROME_DOI",
    "herb_doi": "10.5281/zenodo.PENDING_HERB_DOI",
}
SLUG = {
    "hub_doi": "tcm-index-hub",
    "formula_doi": "tcm-index-formulas",
    "disease_doi": "tcm-index-diseases",
    "syndrome_doi": "tcm-index-syndromes",
    "herb_doi": "tcm-index-herbs",
}
DEFAULT_PREVIOUS = {k: [] for k in KEY_ORDER}
WEBSITE = "https://www.tcmindex.top"
OPERATOR = "TRANSCEND DATA LLC (Wyoming, USA)"


# --------------------------------------------------------------------------- I/O
def read_text(p: Path) -> str:
    return p.read_text(encoding="utf-8")


def write_text(p: Path, text: str, dry_run: bool, backup: bool, changes: list) -> bool:
    old = read_text(p) if p.exists() else ""
    if old == text:
        return False
    changes.append(f"{p.name}: updated ({len(text) - len(old):+d} chars)")
    if dry_run:
        return True
    if backup and p.exists():
        p.with_suffix(p.suffix + ".bak").write_text(old, encoding="utf-8", newline="\n")
    p.write_text(text, encoding="utf-8", newline="\n")
    return True


def load_json(p: Path):
    return json.loads(read_text(p))


def now_iso() -> str:
    return datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds")


# ------------------------------------------------------------------- registry
def is_real_doi(v) -> bool:
    return isinstance(v, str) and bool(DOI_RE.match(v.strip())) and "PENDING" not in v


def load_registry(path: Path):
    reg = load_json(path)
    values, problems = {}, []
    for k in KEY_ORDER:
        raw = reg.get(k, PLACEHOLDER[k])
        if isinstance(raw, str):
            raw = raw.strip()
        if is_real_doi(raw):
            values[k] = raw
        elif raw == PLACEHOLDER[k] or "PENDING" in str(raw):
            values[k] = ""
        else:
            problems.append(f"{k}: invalid DOI string -> {raw!r} (expected 10.<registrant>/<suffix>)")
            values[k] = ""
    prev = reg.get("previous_dois", DEFAULT_PREVIOUS) or {}
    return reg, values, problems


def check_registry(path: Path) -> int:
    _, values, problems = load_registry(path)
    print(f"[check] registry: {path}")
    minted = 0
    for k in KEY_ORDER:
        v = values[k]
        status = "MINTED " if v else "PENDING"
        if v:
            minted += 1
        print(f"  {k:<14} {status}  {v or PLACEHOLDER[k]}")
    print(f"[check] minted={minted} pending={len(KEY_ORDER) - minted}")
    for p in problems:
        print(f"[check] ERROR {p}", file=sys.stderr)
    if problems:
        return 1
    if minted == 0:
        print("[check] No real DOI yet. Fill doi_registry.json, then run `python inject_doi.py`.")
    return 0


# -------------------------------------------------------------- replacements
def build_map(reg: dict, values: dict) -> dict:
    """token -> canonical DOI. Only keys with a real DOI are included."""
    m = {}
    prev = reg.get("previous_dois", {}) or {}
    for k in KEY_ORDER:
        if not values[k]:
            continue
        for old in prev.get(k, []) or []:
            if isinstance(old, str) and old.strip() and old.strip() != values[k]:
                m[old.strip()] = values[k]
        m[PLACEHOLDER[k]] = values[k]
    if values.get("hub_doi"):
        m["PENDING_DOI"] = values["hub_doi"]
    return m


def apply_map(text: str, mapping: dict) -> tuple:
    """Longest-first replacement; returns (new_text, hit_count)."""
    hits = 0
    for token in sorted(mapping, key=len, reverse=True):
        n = text.count(token)
        if n:
            text = text.replace(token, mapping[token])
            hits += n
    return text, hits


def rebuild_badges(text: str, values: dict) -> tuple:
    """Anchor-based, idempotent badge line rewrite."""
    hits = 0

    def repl(m):
        nonlocal hits
        anchor = m.group(2)
        key = ANCHOR_TO_KEY.get(anchor)
        if key is None:
            return m.group(0)
        doi = values.get(key) or PLACEHOLDER[key]
        line = f"[![{BADGE_LABEL[anchor]}](https://zenodo.org/badge/DOI/{doi}.svg)](https://doi.org/{doi})"
        if line != m.group(3):
            hits += 1
        return m.group(1) + line

    return BADGE_RE.sub(repl, text), hits


# ------------------------------------------------------------------- exporters
def build_export(values: dict) -> dict:
    manifest = load_json(MANIFEST) if MANIFEST.exists() else {"repos": []}
    stats = load_json(STATS_FILE) if STATS_FILE.exists() else {"domains": {}, "totals": {}}
    by_slug = {r.get("slug"): r for r in manifest.get("repos", [])}
    records, rows = [], []
    minted = 0
    for k in KEY_ORDER:
        doi = values[k]
        if doi:
            minted += 1
        slug = SLUG[k]
        r = by_slug.get(slug, {})
        platforms = r.get("platforms", {})
        domain_id = r.get("domain_id")
        stat = r.get("stats", {})
        rec = {
            "key": k,
            "record_type": "hub" if k == "hub_doi" else "domain_corpus",
            "slug": slug,
            "domain_id": domain_id,
            "title_en": r.get("title_en", ""),
            "title_zh": r.get("title_zh", ""),
            "doi": doi or None,
            "doi_url": f"https://doi.org/{doi}" if doi else None,
            "status": "minted" if doi else "pending",
            "doi_placeholder": PLACEHOLDER[k],
            "source": "Zenodo / Figshare",
            "paper_count": stat.get("topics", stats.get("totals", {}).get("topics") if k == "hub_doi" else 0),
            "cumulative_N": stat.get("cumulative_N", stats.get("totals", {}).get("cumulative_N") if k == "hub_doi" else 0),
            "urls": {
                "github": platforms.get("github", {}).get("url"),
                "huggingface": platforms.get("huggingface", {}).get("url"),
                "modelscope": platforms.get("modelscope", {}).get("url"),
                "kaggle": platforms.get("kaggle", {}).get("url"),
                "zenodo": f"https://doi.org/{doi}" if doi else platforms.get("zenodo", {}).get("url"),
                "website": WEBSITE,
            },
        }
        records.append(rec)
        rows.append({
            "slug": slug,
            "domain_id": domain_id,
            "doi": doi or None,
            "doi_url": f"https://doi.org/{doi}" if doi else None,
            "status": "minted" if doi else "pending",
            "paper_count": rec["paper_count"],
            "title_en": rec["title_en"],
            "title_zh": rec["title_zh"],
        })
    status = "complete" if minted == len(KEY_ORDER) else ("partial" if minted else "pending")
    return {
        "schema_version": "1.0.0",
        "generated_at": now_iso(),
        "target": {
            "website": WEBSITE,
            "store": "Cloudflare D1",
            "table": "paper_clusters / doi_registry",
            "usage": "Import `rows` into the www.tcmindex.top D1 paper-index table; `doi_url` is the canonical resolver.",
        },
        "operator": OPERATOR,
        "license": "CC-BY-4.0",
        "status": status,
        "summary": {"total": len(KEY_ORDER), "minted": minted, "pending": len(KEY_ORDER) - minted},
        "records": records,
        "rows": rows,
    }


def update_manifest(values: dict, dry_run: bool, backup: bool, changes: list):
    if not MANIFEST.exists():
        return
    text = read_text(MANIFEST)
    try:
        obj = json.loads(text)
    except json.JSONDecodeError:
        changes.append(f"{MANIFEST.name}: SKIPPED (invalid JSON)")
        return
    touched = 0
    for repo in obj.get("repos", []):
        key = repo.get("doi_key")
        if key in values and values[key]:
            z = repo.setdefault("platforms", {}).setdefault("zenodo", {})
            url = f"https://doi.org/{values[key]}"
            if z.get("url") != url:
                z["url"] = url
                touched += 1
    if not touched:
        return
    new = json.dumps(obj, ensure_ascii=False, indent=2) + "\n"
    write_text(MANIFEST, new, dry_run, backup, changes)


# ------------------------------------------------------------------------ main
def main() -> int:
    ap = argparse.ArgumentParser(description="Backfill minted DOIs across the TCM Index Hub.")
    ap.add_argument("--check", action="store_true", help="Validate doi_registry.json only; write nothing.")
    ap.add_argument("--dry-run", action="store_true", help="Preview changes without writing any file.")
    ap.add_argument("--force", action="store_true", help="Proceed even when no real DOI is registered (writes a pending export).")
    ap.add_argument("--backup", action="store_true", help="Write .bak copies of modified text files.")
    ap.add_argument("--registry", default=str(REGISTRY), help="Path to doi_registry.json.")
    args = ap.parse_args()

    reg_path = Path(args.registry)
    if not reg_path.is_absolute():
        reg_path = (ROOT / reg_path).resolve()
    if not reg_path.exists():
        print(f"ERROR: registry not found: {reg_path}", file=sys.stderr)
        return 2
    if args.check:
        return check_registry(reg_path)

    reg, values, problems = load_registry(reg_path)
    for p in problems:
        print(f"ERROR: {p}", file=sys.stderr)
    if problems:
        return 1
    minted = sum(1 for k in KEY_ORDER if values[k])
    print(f"[info] registry={reg_path.name}  minted={minted}/{len(KEY_ORDER)}  pending={len(KEY_ORDER) - minted}")
    if minted == 0 and not args.force:
        print("[info] Nothing to inject. Fill doi_registry.json first, or pass --force to write a pending export.")
        return 0
    if args.dry_run:
        print("[info] DRY RUN — no files will be written.")

    mapping = build_map(reg, values)
    changes, token_hits, badge_hits = [], 0, 0

    # 1. All README*.md (7 files / 6 languages)
    readmes = sorted(ROOT.glob("README*.md"))
    for p in readmes:
        text = read_text(p)
        text, b = rebuild_badges(text, values)
        badge_hits += b
        text, h = apply_map(text, mapping)
        token_hits += h
        write_text(p, text, args.dry_run, args.backup, changes)

    # 2. CITATION.cff and .zenodo.json (text replacement preserves hand-written formatting)
    for name in ("CITATION.cff", ".zenodo.json"):
        p = ROOT / name
        if not p.exists():
            changes.append(f"{name}: MISSING")
            continue
        text, h = apply_map(read_text(p), mapping)
        token_hits += h
        if text != read_text(p):
            if name.endswith(".json"):
                try:
                    json.loads(text)
                except json.JSONDecodeError as e:
                    print(f"ERROR: {name} would become invalid JSON: {e}", file=sys.stderr)
                    return 1
        write_text(p, text, args.dry_run, args.backup, changes)

    # 3. Manifest zenodo URLs
    update_manifest(values, args.dry_run, args.backup, changes)

    # 4. Website D1 import file (ignore generated_at-only churn on repeated runs)
    export = build_export(values)
    export_text = json.dumps(export, ensure_ascii=False, indent=2) + "\n"
    if EXPORT.exists():
        old = load_json(EXPORT)
        if {k: v for k, v in old.items() if k != "generated_at"} == {
            k: v for k, v in export.items() if k != "generated_at"
        }:
            export_text = read_text(EXPORT)
    write_text(EXPORT, export_text, args.dry_run, args.backup, changes)

    print(f"[info] README files scanned : {len(readmes)}")
    print(f"[info] badge lines rebuilt  : {badge_hits}")
    print(f"[info] token replacements   : {token_hits}")
    print(f"[info] file changes         : {len(changes)}")
    for c in changes:
        print(f"   - {c}")
    if args.dry_run:
        print("[done] DRY RUN complete — no files written.")
    else:
        print(f"[done] Wrote {EXPORT.name} (status={export['status']}, minted={minted}/5).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
