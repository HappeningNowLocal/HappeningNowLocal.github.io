# Refresh notes (scheduled run: Sundays and Wednesdays ~6:45am PT)

Read this before every scheduled refresh. Sources live in `SOURCES.md`.

## Run order
1. `cd` into the repo and `git pull`. If `git status` shows leftover edits from a failed run, review them, then finish and publish them (don't throw them away).
2. Hunt new events about 8 weeks ahead in every city in `data/cities.json`. Only add **real events checked on a source page**, with that page as `source`. Never invent events, dates, prices or addresses. Scope: free and paid community events (markets, festivals, fairs, parades, tree lightings, holiday and New Year's events, food/BBQ fests, expos). Skip paid concerts at regular venues, pro sports and typical Strip shows. Mark convention-center trade shows `"convention": true` (and `"industry": true` if not open to the public).
3. Every new event needs `lat`/`lng`. Run `python3 scripts/geocode.py` (free Nominatim, 1 request/sec, cached). If it can't find a place, look up the real street address on the source page and set coordinates from that address.
4. Update featured flags (rules below).
5. Add any good new sources to `SOURCES.md` under a dated heading.
6. Publish: `scripts/publish.sh "Mon DD refresh: ..."`. It runs the validator with `--fix`, commits, switches gh to **HappeningNowLocal**, pushes, then switches gh back to the previous account. Never push with a failing validator.

## Validation step (`scripts/validate.py`)
- `python3 scripts/validate.py` checks only, and exits 1 on any error.
- `python3 scripts/validate.py --fix` first drops past events and past `rule.dates`/`skip` dates and exact duplicates (same name and first date), then checks.
- Checks: JSON parses; every city in `cities.json` has a file; required fields (`name`, `category`, `place`, `time`, `free`, `source`, `description`, `id`); category is one of the site's categories; `source` is a link; ids are unique across all cities; dates are `YYYY-MM-DD` with `end` >= `date`; rules use only `dow/dates/from/until/nth/skip`; no past events; coordinates are numbers within 250 km of the city center; featured events have a short `why`; at most 6 featured per city; and no personal/owner text in the data.
- Warnings (not failures): events with no coordinates (they don't show on the map).

## Featured / "Don't miss" rules
Add `"featured": true` and a short `"why"` (40 characters or fewer) to **3–6 events per city**. Base them only on real signals:
- Big annual or signature events (long-running, "Nth annual", city calendar headliners)
- Large expected attendance (major parades, big festivals, citywide celebrations)
- City flagship events (official tree lightings, the city's own festival or parade)
- Major holiday events (big light shows, boat parades, New Year's fireworks)
- BBQ and food festivals (always worth flagging)
- Big free family events can use "Free and family-friendly"

Example `why` values: "Big annual festival", "City flagship holiday event", "Big annual parade", "Free and family-friendly", "BBQ festival", "Food festival", "Downtown New Year's fireworks".

Each run, take the flag off events that are over (the validator removes past events anyway) and add new upcoming ones so every city keeps a handful. The site shows featured events from the next 30 days in the "Don't miss" row at the top of the List view, with a badge on their cards and star pins on the map.

## Why the Nov 22 refresh failed (fixed Nov 29)
The Nov 20 refresh edited the data but never published. gh's active account was a different (non-HappeningNowLocal) account, so `git push` to the HappeningNowLocal repo returned 403. The run stopped with a dirty working tree, and the next scheduled run (Nov 22) couldn't publish on top of it. Past events built up, and about 76 events had no coordinates. `scripts/publish.sh` now switches accounts on its own and always switches back.
- The personal-info check reads banned terms from `/workspace/happeningnow-private/banned.txt` (outside the repo, one regex per line). Keep that file; the validator warns if it is missing.
