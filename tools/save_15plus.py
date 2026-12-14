#!/usr/bin/env python3
"""Extract the master index into standalone, durable files.

The catalogue is a 7,000-line narrative. The list of what actually scored 15+
must not live only inside it -- pass 70 showed that a total with no list behind
it cannot be checked, and a list buried in prose is only slightly better.

Reads THE MASTER INDEX section of expeditions/indonesia-scored-20.md and writes:

    expeditions/INDONESIA-15PLUS.md   human-readable, standalone
    data/indonesia-15plus.csv         machine-readable (name, score)

Both are generated. Edit the master index, then re-run this -- never the other
way round, or the two drift and there is no way to tell which is right.

    python3 -I tools/save_15plus.py
"""
import re, csv, os, datetime

SRC = 'expeditions/indonesia-scored-20.md'
MD  = 'expeditions/INDONESIA-15PLUS.md'
CSV = 'data/indonesia-15plus.csv'

text = open(SRC).read()
m = re.search(r'## 📋 THE MASTER INDEX.*?(?=\n## PASS |\Z)', text, re.S)
if not m:
    raise SystemExit('MASTER INDEX section not found in ' + SRC)
block = m.group(0)

bands, total = [], None
for h in re.finditer(r'^### (\d[\d.]*) — (\d+)\s*$\n\n(.+?)(?=\n\n|\Z)',
                     block, re.S | re.M):
    score, claimed, body = h.group(1), int(h.group(2)), h.group(3)
    raw = [n.strip() for n in body.split('·') if n.strip()]
    names = []
    for n in raw:
        flagged = '⚠️' in n
        blocked = '⛔' in n
        rm = re.search(r'\*\(([^)]*)\)\*', n)
        region = rm.group(1).strip() if rm else ''
        clean = re.sub(r'\s*\*\([^)]*\)\*', '', n)
        clean = re.sub(r'\*|⚠️|⭐|⛔', '', clean).strip()
        if clean:
            names.append((clean, flagged, blocked, region))
    bands.append((score, claimed, names))
tm = re.search(r'### \*\*TOTAL: (\d+)\*\*', block)
if tm: total = int(tm.group(1))

counted = sum(len(n) for _, _, n in bands)

# A place must appear in exactly one band. Telaga Nirwana was in two (17.5 and
# 16) for four passes before anyone noticed, inflating the total by one.
seen = {}
dupes = []
for score, _, names in bands:
    for n, _fl, _bl, _rg in names:
        k = re.sub(r'\s+', ' ', n).strip().lower()
        if k in seen:
            dupes.append((n, seen[k], score))
        else:
            seen[k] = score
mismatch = [(s, c, len(n)) for s, c, n in bands if c != len(n)]

os.makedirs('data', exist_ok=True)
with open(CSV, 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['score', 'place', 'region', 'flagged', 'blocked'])
    for score, _, names in bands:
        for n, fl, bl, rg in names:
            w.writerow([score, n, rg, 'FLAG' if fl else '', 'BLOCKED' if bl else ''])

with open(MD, 'w') as f:
    f.write('# Indonesia — every place scored 15+\n\n')
    f.write(f'**{counted} places.** Generated from `{SRC}` by '
            f'`tools/save_15plus.py` on {datetime.date.today()}.\n\n')
    f.write('> This file is **generated**. To change it, edit THE MASTER INDEX\n'
            '> in the catalogue and re-run the script. Editing this file directly\n'
            '> makes the two drift with no way to tell which is right.\n\n')
    f.write('The scale is **Discovery /10 + Colour /10 = 20**, and the bar is\n'
            '**15**. Water is a gate, not a column. Entries marked ⚠️ in the\n'
            f'catalogue carry a flag, and are marked below and in the CSV\'s\n'
            '`flagged` column. Entries marked ⛔ are scored but NOT reachable or\n'
            'not wanted: the score stands, the trip does not. Pass 97.\n\n')
    f.write('| Score | Count |\n|---|---|\n')
    for score, _, names in bands:
        f.write(f'| **{score}** | {len(names)} |\n')
    f.write(f'| **TOTAL** | **{counted}** |\n\n---\n\n')
    for score, _, names in bands:
        f.write(f'## {score} — {len(names)}\n\n')
        for n, fl, bl, rg in sorted(names):
            f.write(f'- {n}' + (f'  —  *{rg}*' if rg else '')
                    + ('  ⚠️ **flagged — see the pass that scored it**' if fl else '')
                    + ('  ⛔ **scored but not in the buildable set**' if bl else '') + '\n')
        f.write('\n')

print(f'wrote {MD} and {CSV}')
print(f'counted {counted} places across {len(bands)} bands')
print(f'index TOTAL line says: {total}')
if dupes:
    print('DUPLICATES ACROSS BANDS -- the total is inflated:')
    for n, a, b in dupes:
        print(f'   {n}: in both {a} and {b}')
else:
    print('no place appears in more than one band')
if mismatch:
    print('BAND HEADING MISMATCHES (heading count vs actual names):')
    for s, c, a in mismatch:
        print(f'   {s}: heading says {c}, {a} names listed')
else:
    print('all band headings match their name counts')
