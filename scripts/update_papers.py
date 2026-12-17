#!/usr/bin/env python3
"""
Update _data/papers.yml from INSPIRE-HEP.

    python3 scripts/update_papers.py            # fetch from INSPIRE and merge
    python3 scripts/update_papers.py --dry-run  # show what would be added

Rules
-----
* Entries already in _data/papers.yml are NEVER rewritten: your tags, notes
  flags and any hand-edited titles are safe. The only change made to an
  existing entry is to fill in `journal` / `doi` once a preprint is published
  (and only if you have left those fields empty).
* New papers are added with *suggested* tags (from title keywords) and
  `check: true`, so you can find them, fix the tags, and delete the flag.
* Anything listed in EXCLUDE below is ignored (e.g. misattributed records).

Needs PyYAML:  pip3 install pyyaml
"""
import argparse
import json
import re
import sys
import urllib.request
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "_data" / "papers.yml"

INSPIRE_BAI = "J.M.Figueroa.O.Farrill.1"
SELF = "Figueroa-O'Farrill"

# arXiv ids or "inspire:<control number>" to ignore
EXCLUDE = {
    "2411.17641",  # optical-fibre paper by a different 'Miguel Figueroa'
}

FIELDS = ",".join([
    "titles.title", "arxiv_eprints", "publication_info", "dois",
    "authors.full_name", "document_type", "earliest_date", "control_number",
])

# --------------------------------------------------------------------------
# Tag suggestions for NEW papers (first matching keywords win; several tags
# may apply). Tag slugs must match those in _data/tags.yml.
# --------------------------------------------------------------------------
RULES = [
    ("kla", ["kinematical", "homogeneous spacetime", "spatially isotropic",
             "coisotropy", "via deformation theory", "galilean algebra",
             "lifshitz symmetry", "symplectic actions", "mielke"]),
    ("nonlorentzian", ["carroll", "galile", "lifshitz", "fracton", "planon",
                       "non-lorentzian", "torsional", "intrinsic torsion",
                       "galilean algebra"]),
    ("bms", ["bms", "celestial", "at infinity", "bosonic strings",
             "quantum strings", "ambitwistor"]),
    ("killing", ["killing superalgebra", "spencer", "filtered subdeformation",
                 "maximal superalgebra", "conformal supergravity backgrounds",
                 "exceptional lie algebras"]),
    ("backgrounds", ["homogeneity", "maximally supersymmetric",
                     "maximal supersymmetry", "penrose limit", "quotient",
                     "kaluza", "symmetric backgrounds", "symmetric m-theory",
                     "supergravity vacua", "parallelizable", "fluxbrane",
                     "preon", "plane-wave", "symmetric spaces in supergravity",
                     "supersymmetric solutions", "iib superstring",
                     "homogeneous fluxes", "m2 duals", "sasakian",
                     "anti-de sitter", "orbifold", "half-bps", "spin structures",
                     "m waves", "hyperbolic monopoles"]),
    ("branes", ["brane", "calibrated", "instanton", "gauge theory",
                "near horizon", "holography", "division algebras",
                "calabi-yau", "kahler", "f theory", "flux quantization"]),
    ("3algebras", ["3-algebra", "n-algebra", "lie 3", "bagger", "triple system",
                   "chern-simons", "faulkner"]),
    ("wzw", ["wzw", "wznw", "n=2", "sugawara", "selfdual lie", "self-dual lie",
             "tcft", "topological field theories", "w(3) strings", "w strings",
             "embeddings of string theories", "universal string",
             "equivariant cohomology", "wess-zumino", "wz terms",
             "solvable lie algebras", "exceptional holonomy"]),
    ("walgebras", ["w algebra", "w(kp)", "w(infinity)", "w superalgebra",
                   "w transformations", "w(3) from", "kp hierarchy", "kdv",
                   "casimir", "bootstrap", "extended conformal algebra",
                   "extended superconformal algebras", "lax operators",
                   "gelfand-dickey", "bihamiltonian", "w(3)"]),
    ("brst", ["brst"]),
]
# Some phrases mean different things in different eras.
LATE_ONLY = {"bms"}             # only suggest for 2010+
EARLY_ONLY = {"wzw", "brst"}    # only suggest for pre-2010


def suggest_tags(title, year):
    t = title.lower()
    tags = []
    for tag, words in RULES:
        if tag in LATE_ONLY and year and year < 2010:
            continue
        if tag in EARLY_ONLY and year and year >= 2010:
            continue
        if any(w in t for w in words) and tag not in tags:
            tags.append(tag)
    # "M2-branes ... triple systems" is about 3-algebras, not brane geometry
    if "3algebras" in tags and "branes" in tags:
        tags.remove("branes")
    return tags


# --------------------------------------------------------------------------
def clean_title(m):
    titles = [t["title"] for t in m.get("titles", [])]
    # prefer a title without MathML
    title = next((t for t in titles if "<math" not in t), titles[0] if titles else "")
    title = re.sub(r"<[^>]+>", "", title).strip()
    title = title.replace("**", "^")
    if title.isupper():  # old SPIRES records are in ALL CAPS
        title = title.capitalize()
        for word in ("BRST", "WZNW", "WZW", "NSR", "GKO", "KP", "KdV", "Galilean"):
            title = re.sub(rf"\b{word}\b", word, title, flags=re.I)
    return title


def coauthors(m):
    out = []
    for a in m.get("authors", []):
        name = a.get("full_name", "")
        if SELF.lower() in name.lower():
            continue
        if ", " in name:
            last, first = name.split(", ", 1)
            name = f"{first} {last}"
        out.append(name)
    return out


def journal(m):
    for p in m.get("publication_info") or []:
        if p.get("journal_title"):
            s = p["journal_title"].replace(".", ". ").replace("  ", " ").strip()
            if p.get("journal_volume"):
                s += f" {p['journal_volume']}"
            if p.get("year"):
                s += f" ({p['year']})"
            page = p.get("artid") or p.get("page_start")
            if page:
                s += f" {page}"
            return s
    return ""


def year_of(m):
    d = m.get("earliest_date") or ""
    return int(d[:4]) if d[:4].isdigit() else None


def record_to_entry(m):
    ax = (m.get("arxiv_eprints") or [{}])[0].get("value")
    doi = (m.get("dois") or [{}])[0].get("value", "")
    y = year_of(m)
    entry = {
        "id": ax or f"inspire:{m['control_number']}",
        "title": clean_title(m),
        "authors": coauthors(m),
        "year": y,
        "journal": journal(m),
        "arxiv": ax or "",
        "doi": doi,
        "inspire": m["control_number"],
        "tags": suggest_tags(clean_title(m), y),
    }
    types = m.get("document_type") or []
    if "thesis" in types:
        entry["type"] = "thesis"
    elif "conference paper" in types:
        entry["type"] = "proceedings"
    return entry


def fetch():
    url = ("https://inspirehep.net/api/literature?sort=mostrecent&size=500"
           f"&q=a%20{INSPIRE_BAI}&fields={FIELDS}")
    with urllib.request.urlopen(url, timeout=60) as r:
        return json.load(r)["hits"]["hits"]


def load():
    if DATA.exists():
        return yaml.safe_load(DATA.read_text(encoding="utf-8")) or []
    return []


def save(papers):
    papers.sort(key=lambda p: (p.get("year") or 0, p.get("arxiv") or ""), reverse=True)
    header = ("# Publications, newest first. Generated by scripts/update_papers.py,\n"
              "# but safe to edit by hand: existing entries are never overwritten.\n"
              "# Tags: see _data/tags.yml.  notes: true  -> also listed under Teaching.\n\n")
    # default_flow_style=None writes short lists inline: tags: [kla, bms]
    text = yaml.safe_dump(papers, allow_unicode=True, sort_keys=False,
                          width=1000, default_flow_style=None)
    text = text.replace("\n- id:", "\n\n- id:")  # blank line between papers
    DATA.write_text(header + text, encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--input", help="use a saved INSPIRE JSON response instead of fetching")
    args = ap.parse_args()

    hits = json.load(open(args.input))["hits"]["hits"] if args.input else fetch()
    papers = load()
    by_id = {p["id"]: p for p in papers}

    first_run = not papers
    added, updated = [], []
    for h in hits:
        e = record_to_entry(h["metadata"])
        if e["id"] in EXCLUDE or f"inspire:{e['inspire']}" in EXCLUDE:
            continue
        old = by_id.get(e["id"])
        if old is None:
            if not first_run:  # flag new papers for review
                e["check"] = True
            papers.append(e)
            by_id[e["id"]] = e
            added.append(e)
        else:
            changed = False
            for k in ("journal", "doi"):
                if not old.get(k) and e[k]:
                    old[k] = e[k]
                    changed = True
            if changed:
                updated.append(old)

    for e in added:
        print(f"+ {e['year']} {e['id']}: {e['title']}  tags={e['tags']}")
    for e in updated:
        print(f"~ {e['id']}: now {e['journal'] or e['doi']}")
    print(f"{len(added)} added, {len(updated)} updated, {len(papers)} total")
    if not args.dry_run and (added or updated):
        save(papers)


if __name__ == "__main__":
    sys.exit(main())
