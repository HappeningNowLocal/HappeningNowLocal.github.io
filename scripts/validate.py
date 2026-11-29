#!/usr/bin/env python3
"""Validate (and optionally clean) Happening Now Local event data.

Usage:
  python3 scripts/validate.py            # check only; exit 1 on any error
  python3 scripts/validate.py --fix      # prune past events/dates, drop exact dupes, then check
  python3 scripts/validate.py --today 2026-12-02

Run before every push. Never push if it exits non-zero.
"""
import json, glob, os, re, sys, math, datetime, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "data")
CATS = {"Holiday", "Market", "Outdoors & Nature", "Shows & Expos", "Family", "Festival",
        "Art & Craft", "Movies & Music", "Food"}
RULE_KEYS = {"dow", "dates", "from", "until", "nth", "skip"}
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
# Personal terms that must never appear on this site. Kept outside the repo
# (one regex per line) so the list itself is not published.
_BP = os.environ.get("HNL_BANNED", "/workspace/happeningnow-private/banned.txt")
_BT = [l.strip() for l in open(_BP)] if os.path.exists(_BP) else []
_BT = [t for t in _BT if t and not t.startswith("#")]
if not _BT:
    print(f"WARNING: banned-terms file {_BP} missing; personal-info check skipped")
BANNED = re.compile("|".join(_BT), re.I) if _BT else re.compile(r"(?!x)x")
MAX_FEATURED = 6   # per city

args = sys.argv[1:]
FIX = "--fix" in args
TODAY = args[args.index("--today") + 1] if "--today" in args else datetime.date.today().isoformat()

def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()

def last(e):
    if e.get("date"):
        return e.get("end") or e["date"]
    r = e.get("rule", {})
    if r.get("dates"):
        return max(r["dates"])
    return r.get("until", "9999-12-31")

def first(e):
    if e.get("date"):
        return e["date"]
    r = e.get("rule", {})
    return (r.get("dates") or [r.get("from", "")])[0]

def km(a, b):
    return math.hypot((a[0] - b[0]) * 111, (a[1] - b[1]) * 111 * math.cos(math.radians(a[0])))

errors, warns = [], []
def err(f, e, m): errors.append(f"{f}: {e.get('id', e.get('name', '?')) if isinstance(e, dict) else e}: {m}")
def warn(f, e, m): warns.append(f"{f}: {e.get('id', '?')}: {m}")

try:
    cities = json.load(open(os.path.join(D, "cities.json")))
    city_ids = [c["id"] for c in cities["cities"]]
except Exception as x:
    print("FATAL cities.json:", x); sys.exit(1)

all_ids = {}
stats = {}
for cid in city_ids:
    fn = os.path.join(D, cid + ".json")
    if not os.path.exists(fn):
        errors.append(f"{cid}: missing data file"); continue
    raw = open(fn, encoding="utf-8").read()
    try:
        j = json.loads(raw)
    except Exception as x:
        errors.append(f"{cid}.json: broken JSON: {x}"); continue
    if BANNED.search(raw):
        errors.append(f"{cid}.json: contains banned personal text ({BANNED.search(raw).group(0)})")
    evs = j.get("events")
    if not isinstance(evs, list):
        errors.append(f"{cid}.json: no events list"); continue
    center = j.get("center")
    removed = 0
    if FIX:
        keep, seen = [], {}
        for e in evs:
            r = e.get("rule")
            if r and r.get("dates"):
                r["dates"] = sorted(d for d in set(r["dates"]) if d >= TODAY)
                if not r["dates"]:
                    removed += 1; continue
            if r and r.get("skip"):
                r["skip"] = [d for d in r["skip"] if d >= TODAY]
                if not r["skip"]: del r["skip"]
            if last(e) < TODAY:
                removed += 1; continue
            k = (slug(e.get("name", "")), first(e))
            if k in seen:
                removed += 1; continue
            seen[k] = 1
            keep.append(e)
        if removed or keep != evs:
            j["events"] = keep
            json.dump(j, open(fn, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
            open(fn, "a").write("\n")
        evs = keep
    nfeat = 0
    for e in evs:
        for k in ("name", "category", "place", "time", "source", "description", "id"):
            if not isinstance(e.get(k), str) or not e[k].strip():
                err(cid, e, f"missing {k}")
        if not isinstance(e.get("free"), bool):
            err(cid, e, "free must be true/false")
        if e.get("category") not in CATS:
            err(cid, e, f"unknown category {e.get('category')!r}")
        if not str(e.get("source", "")).startswith(("http://", "https://")):
            err(cid, e, "source must be a link")
        i = e.get("id")
        if i in all_ids:
            err(cid, e, f"duplicate id (also in {all_ids[i]})")
        all_ids[i] = cid
        if "date" in e:
            if not DATE.match(str(e["date"])): err(cid, e, "bad date")
            if e.get("end") and (not DATE.match(str(e["end"])) or e["end"] < e["date"]): err(cid, e, "bad end")
        elif "rule" in e:
            r = e["rule"]
            if set(r) - RULE_KEYS: err(cid, e, f"unknown rule keys {set(r) - RULE_KEYS}")
            for d in r.get("dates", []) + r.get("skip", []) + [r[k] for k in ("from", "until") if k in r]:
                if not DATE.match(str(d)): err(cid, e, f"bad rule date {d}")
            if "dow" not in r and "dates" not in r: err(cid, e, "rule needs dow or dates")
        else:
            err(cid, e, "needs date or rule")
        if last(e) < TODAY:
            err(cid, e, f"past event (ends {last(e)}); run with --fix")
        lat, lng = e.get("lat"), e.get("lng")
        if lat is None or lng is None:
            warn(cid, e, "no coordinates (won't show on map)")
        elif not (isinstance(lat, (int, float)) and isinstance(lng, (int, float))):
            err(cid, e, "lat/lng must be numbers")
        elif center and km(center, [lat, lng]) > 250:
            err(cid, e, f"coordinates {lat},{lng} are {km(center, [lat, lng]):.0f} km from city center")
        if e.get("featured"):
            nfeat += 1
            if not isinstance(e.get("why"), str) or not e["why"].strip():
                err(cid, e, "featured events need a short 'why'")
            elif len(e["why"]) > 40:
                warn(cid, e, "'why' should be short (<= 40 chars)")
    if nfeat > MAX_FEATURED:
        errors.append(f"{cid}: {nfeat} featured events (max {MAX_FEATURED})")
    stats[cid] = (len(evs), removed, nfeat, sum(1 for e in evs if e.get("lat") is None))

for cid, (n, rm, nf, nc) in stats.items():
    print(f"{cid:18} events {n:4}  pruned {rm:3}  featured {nf}  no-coords {nc}")
for w in warns: print("WARN ", w)
for x in errors: print("ERROR", x)
print(f"\n{len(errors)} errors, {len(warns)} warnings (today={TODAY})")
sys.exit(1 if errors else 0)
