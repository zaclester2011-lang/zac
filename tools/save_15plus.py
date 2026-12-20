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

# --- The five planning regions, set December 2026 -------------------------
# Kalimantan: dropped pass 104, restored pass 125, dropped again pass 126 - all
# three on Zac's instruction. The rows are ALWAYS kept; only the group label
# changes. Rule 63 cost: while it was hidden, Danau Haji Buang's crocodile flag
# went unnoticed for 21 passes, so any flagged row in a dropped group is printed
# below whatever the label says. The reason for the drop: 8 places in seven
# different corners of the island, none above 16.5, and the only region with
# nothing at 17+. Its rows are KEPT, exactly as Los Angeles's four anchors
# were kept after that destination was dropped. Filter on group, do not delete.
GROUPS = [
    ('Papua', r'papua|raja ampat|misool|waigeo|salawati|batanta|karawapop|balbulol|'
              r'lenmakana|keramat|friwen|kabui|yeben|wayag|kepulauan asia|biak|yapen|'
              r'supiori|padaido|nabire|cenderawasih|jayapura|sarmi|manokwari|arfak|'
              r'wondama|maybrat|kaimana|fakfak|karas|triton|sorong'),
    ('Maluku', r'maluku|halmahera|ternate|tidore|bacan|\bobi\b|\bsula\b|widi|guraici|'
               r'morotai|\bbanda\b|seram|ambon|buru|saparua|haruku|makariki|\bkei\b|tual|'
               r'tanimbar|babar|\bmoa\b|kisar|mdona|mbd|\baru\b'),
    ('Sulawesi', r'sulawesi|gorontalo|boalemo|bone bolango|pohuwato|sangihe|talaud|'
                 r'minahasa|bitung|manado|boltim|bolaang|bolsel|sitaro|bunaken|banggai|'
                 r'peling|peleng|togean|tojo|morowali|sombori|labengki|poso|luwuk|'
                 r'tolitoli|buol|donggala|parigi|wakatobi|buton|muna|wawonii|kendari|'
                 r'konawe|kolaka|selayar|bira|bulukumba|makassar|maros|pangkep|mamuju|'
                 r'jeneponto|enrekang|toraja|\bluwu\b|palopo|pinrang|sidrap|'
                 r'barru|\bbone\b|sinjai|gowa|takalar|soppeng|wajo'),
    ('Nusa Tenggara', r'\bbali\b|penida|ceningan|menjangan|lombok|sumbawa|bima|dompu|'
                      r'moyo|gili|flores|komodo|labuan bajo|ende|sikka|manggarai|ngada|'
                      r'nagekeo|riung|alor|lembata|adonara|pantar|buyasuri|sumba|rote|'
                      r'savu|sabu|kupang|timor tengah|semau|ndana|ntt|ntb|timor-leste|'
                      r'laut[eé]m|atauro|jaco|atecru'),
    ('Kalimantan (dropped — permanent, pass 127)', r'kalimantan|kalbar|berau|kotabaru|derawan|maratua|'
                             r'mempawah|nunukan|malinau|landak|barito|loksado|sebatik|'
                             r'banjar|karimata|kayong'),
    ('Sumatra', r'aceh|simeulue|sabang|banyak|rondo|weh|nias|mentawai|enggano|lahat|'
                r'kampar|toba|samosir|langkat|solok|kuantan|tapanuli|mursala|padang|'
                r'jambi|lampung|bengkulu|sumatra|anambas|natuna|kep\. riau|\briau\b|'
                r'bangka|belitung|jawa|java|banten|yogyakarta|tasikmalaya|pacitan|'
                r'malang|jember|banyuwangi|peucang'),
]


def group_of(place, region):
    # The REGION decides, and only then the place name. "Pantai Ternate" is on
    # Alor; matching the place name first filed it under Maluku. Four substring
    # collisions were found in pass 129 - obi in wakatOBI, banda in BANDAng,
    # moa in MOAle, and ternate as a place name - which is why the short tokens
    # now carry word boundaries.
    for name, pat in GROUPS:
        if re.search(pat, region.lower()):
            return name
    t = (region + ' ' + place).lower()
    for name, pat in GROUPS:
        if re.search(pat, t):
            return name
    return ''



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
_cb = re.search(r'### 🔢 Columns.*?(?=\n## |\n### |\Z)', text, re.S)
COLUMNS = {mm.group(1).strip(): (mm.group(2), mm.group(3), mm.group(4))
           for mm in re.finditer(r'^\|\s*([A-Za-z][^|]{2,44}?)\s*\|\s*(\d[\d.]*)\s*\|'
                                 r'\s*(\d[\d.]*)\s*\|\s*(\d[\d.]*)\s*\|',
                                 _cb.group(0) if _cb else '', re.M)}
bad_sum = []

with open(CSV, 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['score', 'place', 'region', 'group', 'discovery', 'colour',
                'flagged', 'blocked'])
    for score, _, names in bands:
        for n, fl, bl, rg in names:
            d, c, shown = COLUMNS.get(n, ('', '', ''))
            if d and float(d) + float(c) != float(score):
                bad_sum.append(f'{n}: D{d}+C{c} != band {score}')
            elif d and float(shown) != float(score):
                bad_sum.append(f'{n}: table says {shown}, band says {score}')
            w.writerow([score, n, rg, group_of(n, rg), d, c,
                        'FLAG' if fl else '', 'BLOCKED' if bl else ''])

# Carried below the bar on Zac's instruction: a planning decision, not a score.
CARRIED = re.findall(
    r'^\*\*([^*]+)\*\*\s*(?:\*\(([^)]*)\)\*)?\s*—\s*\*\*(\d[\d.]*)\*\*',
    text[text.index('### Below the bar'):] if '### Below the bar' in text else '', re.M)
if CARRIED:
    with open(CSV, 'a', newline='') as f:
        w = csv.writer(f)
        for nm, rg, sc in CARRIED:
            nm = nm.strip()
            w.writerow([sc, nm, rg.strip(), group_of(nm, rg), '', '',
                        'CARRIED-BELOW-BAR', ''])
    print(f'plus {len(CARRIED)} carried below the bar: '
          + ', '.join(f'{n.strip()} {s}' for n, _, s in CARRIED))

# Check 10 (rule 82's family, again): the below-bar heading states a count, so
# assert the parser found that many. Pass 249 added two carries in a format the
# regex above did not match; every other check passed and the run printed "plus
# 6" when the heading said 8. A parser that silently drops a row is worse than
# one that crashes, because the number it prints still looks like an answer.
_hdr = re.search(r'### Below the bar, carried on Zac\'s instruction — (\d+)', text)
if _hdr:
    _said = int(_hdr.group(1))
    assert _said == len(CARRIED), (
        f'below-bar heading says {_said} but the parser found {len(CARRIED)} — '
        'a carry is written in a format the regex does not match. Each one must '
        'read exactly: **Name** *(region)* — **score**  (marks may follow)')
    print(f'below-bar heading agrees with the rows parsed: {_said}')
elif CARRIED:
    raise AssertionError('below-bar rows parsed but the heading is missing')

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
    # The CSV carries the below-bar rows, so this file must too, or the two
    # generated outputs disagree about what the catalogue holds (pass 151).
    if CARRIED:
        f.write(f'## Below the bar, carried on Zac\'s instruction — {len(CARRIED)}\n\n')
        for n, rg, sc in sorted(CARRIED, key=lambda c: -float(c[2])):
            f.write(f'- **{sc}** — {n.strip()}' + (f'  —  *{rg}*' if rg else '')
                    + '  *(below 15; a planning decision, not a re-score)*\n')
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
_miss = sorted(c for c in COLUMNS if c.lower() not in seen)
_hidden = [(r0, p0) for sc0, _, nm0 in bands for n0, fl0, _b0, rg0 in nm0
           for r0, p0 in [(sc0, n0)] if fl0 and 'dropped' in group_of(n0, rg0)]
if _hidden:
    print('WARNING - flagged rows inside a dropped group (rule 63): '
          + '; '.join(f'{p} {r}' for r, p in _hidden))
print(f'columns stored for {len(COLUMNS)} places'
      + (f'; NOT IN INDEX: {_miss}' if _miss else '')
      + ('; SUM MISMATCHES: ' + '; '.join(bad_sum) if bad_sum else '; every stored sum checks out'))
if mismatch:
    print('BAND HEADING MISMATCHES (heading count vs actual names):')
    for s, c, a in mismatch:
        print(f'   {s}: heading says {c}, {a} names listed')
else:
    print('all band headings match their name counts')

# Pass 129: four substring collisions had misfiled five places for ~25 passes.
# Cross-check every row's group against the province its region text names.
PROV = [('Sulawesi', r'sulawesi|gorontalo|wakatobi|banggai|tolitoli|buol|morowali|'
                     r'minahasa|sangihe|sitaro|togean|konawe|kolaka|muna|buton|mamuju'),
        ('Maluku', r'\bmaluku\b|halmahera|seram|\bburu\b|\bbanda\b|\bkei\b|tanimbar|'
                   r'morotai|ternate|tidore|\bsula\b|babar|kisar|mbd'),
        ('Papua', r'papua|raja ampat|misool|waigeo|biak|supiori|yapen|fakfak|kaimana|'
                  r'nabire|sorong|manokwari|arfak|wondama|maybrat|karas|mansuar'),
        ('Nusa Tenggara', r'\bntb\b|\bntt\b|lombok|sumbawa|bima|dompu|flores|sumba|'
                          r'timor|alor|lembata|adonara|savu|rote|komodo|\bbali\b|penida|'
                          r'sikka|ende|ngada|nagekeo|manggarai|labuan bajo'),
        ('Sumatra', r'sumatra|sumatera|aceh|\briau\b|jambi|bengkulu|lampung|nias|'
                    r'simeulue|anambas|enggano|samosir|langkat|padang|kampar|java|'
                    r'banten|kerinci|tapanuli|kuantan'),
        ('Kalimantan', r'kalimantan|kalbar|kotabaru|berau|maratua|landak|barito|sebatik')]
ungrouped = [f'{n0} ({rg0})' for _s, _c, nm0 in bands for n0, _f, _b, rg0 in nm0
             if not group_of(n0, rg0)]
print('every row has a group'
      if not ungrouped else
      'FAIL - rows with NO group (nobody counts them, so nobody checks them): '
      + '; '.join(ungrouped))
assert not ungrouped, ungrouped

wrong = []
for sc0, _, nm0 in bands:
    for n0, _f, _b, rg0 in nm0:
        grp = group_of(n0, rg0).split(' (')[0]
        for pv, pat in PROV:
            if re.search(pat, rg0.lower()) and pv != grp:
                wrong.append(f'{n0} ({rg0}): grouped {grp}, region says {pv}')
print('province cross-check: '
      + (f'{len(wrong)} MISFILED - ' + '; '.join(wrong[:6]) if wrong
         else 'every row\'s group matches the province its region names'))
