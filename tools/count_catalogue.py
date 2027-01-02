#!/usr/bin/env python3
"""Count the distinct places scored 15+ in expeditions/indonesia-scored-20.md.

Written after pass 66 found three counting defects that a strict row-based
extraction cannot see:

  1. HEADED-SCORE TABLES.  "## THE NINE AT 18" puts the score in the section
     heading; its rows carry no number at all.  Jaco Island read as unscored
     because of this despite being an 18.
  2. SUPERSEDED VALUES.  A correction row holds both scores -- "| Gua Allo |
     **18** | **17** |".  Taking the maximum reads the old one.  Take the LAST
     number on the line, which is the current value.
  3. PROVINCE ENTRY-COUNTS.  "| Southeast Sulawesi | 20 |" means twenty
     entries, not a score of 20.  Province tables must be skipped.

Plus two formats that are entries but are not table rows:
  4. PROSE SCORES -- "**Pulau Kokoya** 16.5 ... **Dodola** 16".
  5. CLUSTER CELLS -- "| **Misool · Karawapop · Balbulol** | ... | 17.5 |".

    python3 -I tools/count_catalogue.py [--list]
"""
import re, sys, collections

FILE = 'expeditions/indonesia-scored-20.md'
SC = r'(?:1[0-9](?:\.5)?|20)'

# Sections whose numbers are entry-counts or errors, not scores.
# 'seasons|every season' was in here and cost eighteen entries (pass 96): the
# season tables are not commentary, they carry real scores. Do not put it back.
SKIP_SECTION = re.compile(r'(?i)province|by province|coverage|scorecard|what the whole sweep|'
                          r'error|the anchors|crete|sorrento|colour runs|ladder|band|'
                          r'holes|pipeline|calibrat')
# Headings that declare a score for the rows beneath them.
HEADED = re.compile(r'(?i)^#+\s*(?:the\s+\w+\s+)?(?:at|place[s]?\s+at)\s+(' + SC + r')\b|'
                    r'^#+\s*.*\bat\s+(' + SC + r')\b\s*$')
NOISE = re.compile(r'(?i)^(pass|rule|score|place|total|at 15|the |a |an |and |not |added|cut|'
                   r'still|what|where|how|why|five|six|three|four|two|one|all |nothing|'
                   r'region|note|d$|c$|/20|corrected|confirmed|absent|mentioned)')
ALIAS = {'baer':'bair','ayu':'ayau','ajoe':'ayau'}
# A name written as "A / B / C" is one place under several spellings.
PLACEY = re.compile(r'^[A-Z][^\s]*(?:\s+(?:[A-Z\d][^\s]*|di|de|da|van|of|the))*$')

def clean(n):
    n = re.sub(r'\*|~~|_|`|⚠️|❌|✅|⛔|🔴|⭐|📌|⬇️|⬆|⬇|→', '', n)
    n = re.sub(r'\(.*?\)|\[.*?\]', '', n)
    n = re.sub(r'\s+', ' ', n)
    return n.strip(' .,:;·—–-')

def canon(n):
    k = n.lower()
    if '/' in k: k = k.split('/')[0].strip()
    k = re.sub(r'^(pulau|pantai|danau|teluk|air terjun|gua|goa|kepulauan|laguna|mata air)\s+', '', k)
    return ALIAS.get(k, k)

def last_score(cells):
    """The current score on a row: the last standalone score-looking cell."""
    out = None
    for c in cells[1:]:
        if re.fullmatch(r'[\*~\s]*' + SC + r'[\*~\s]*(?:✅|❌|⛔|⚠️|🔴|📌)?[\*\s]*', c):
            m = re.search(SC, c)
            if m: out = m.group(0)
    return out

def main():
    lines = open(FILE).read().split('\n')
    found, where = {}, {}
    section, headed = '', None
    for ln, raw in enumerate(lines, 1):
        s = raw.lstrip()
        if s.startswith('#'):
            section = s
            m = HEADED.match(s)
            headed = next((g for g in (m.groups() if m else ()) if g), None)
            # a heading can also BE an entry: "### ✅ Pantai Sembunyi *(..)* — 16.5"
            body = clean(re.sub(r'^#+', '', s))
            m2 = re.search(r'[—–-]\s*\*{0,2}(' + SC + r')\*{0,2}\s*$', s)
            if m2 and not NOISE.match(body):
                nm = clean(re.sub(r'[—–-]\s*\*{0,2}' + SC + r'\*{0,2}\s*$', '', body))
                if nm and len(nm) > 3 and float(m2.group(1)) >= 15:
                    found.setdefault(canon(nm), (nm, m2.group(1))); where.setdefault(canon(nm), f'heading:{ln}')
            continue
        if SKIP_SECTION.search(section):
            continue
        if s.startswith('|'):
            cells = [c.strip() for c in s.strip('|').split('|')]
            if not cells: continue
            sc = last_score(cells) or headed
            rev = re.findall(SC + r'\s*(?:→|->)\s*(' + SC + r')', s)
            if rev: sc = rev[-1]
            if not sc: continue
            nm = clean(cells[0])
            if not nm or len(nm) < 4 or NOISE.match(nm): continue
            for part in (nm.split('·') if '·' in nm else [nm]):
                p = clean(part)
                if not p or len(p) < 4 or NOISE.match(p): continue
                if float(sc) >= 15:
                    found.setdefault(canon(p), (p, sc)); where.setdefault(canon(p), f'row:{ln}')
        else:
            for nm, sc in re.findall(r'\*\*([^*\n|]{4,55}?)\*\*\s*(?:\*\([^)]*\)\*\s*)?(' + SC + r')\b', raw):
                nm = clean(nm)
                if not nm or NOISE.match(nm) or float(sc) < 15: continue
                if not PLACEY.match(nm): continue
                found.setdefault(canon(nm), (nm, sc)); where.setdefault(canon(nm), f'prose:{ln}')

    print(f"distinct places scored 15+ : {len(found)}")
    d = collections.Counter(v[1] for v in found.values())
    for k in sorted(d, key=float, reverse=True):
        print(f"   {k:>5} : {d[k]}")
    if '--list' in sys.argv:
        print()
        for k in sorted(found, key=lambda x: (-float(found[x][1]), x)):
            print(f"   {found[k][1]:>5}  {found[k][0]}   [{where[k]}]")

main()

# ---------------------------------------------------------------------------
# WHAT THIS TOOL ESTABLISHED, and its limits.
#
# Four independent extractions of the same file gave 211, 212, 209 and 199
# distinct places scored 15+, differing only in how strictly they treat
# clusters, aliases, superseded values and prose entries.  The catalogue holds
# roughly 200-215 places at 15+.  It does not hold 291.
#
# The 291 was traced line by line through the file: 168 -> 170 -> 192 -> 222
# (pass 12) -> ... -> 287 (pass 57) -> 291.  The figures 168, 170 and 192 all
# describe the same catalogue within 400 lines of each other, and no itemised
# list sits behind the jump from 192 to 222.  The running total was declared
# at each pass, never derived.
#
# DO NOT tune this script toward 291.  A counter adjusted until it returns a
# wanted number measures nothing.  If the catalogue should hold 291 places,
# the route is to score the 62 names pass 67 found owed a score -- not to
# loosen a regex.
#
# Known under-counting, left in deliberately rather than fixed by loosening:
#   * "The Five Lagoons" is dropped by the NOISE filter, which excludes names
#     starting "The ".  Tightening NOISE to allow it re-admits prose fragments.
#   * The prose PLACEY filter drops real entries written mid-sentence
#     (Dodola 16, Pulau Kokoya 16.5, Pantai Mingar 16, Pulau Meko 15.5).
#     Those five are real and should be rewritten as table rows rather than
#     have the filter widened to catch them.
