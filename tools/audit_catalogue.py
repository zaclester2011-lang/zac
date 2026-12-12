#!/usr/bin/env python3
"""Cross-check place names in the old /30 catalogue against the /20 catalogue.

A name counts as SCORED only if it appears on a line that also carries a /20
score (a bolded number 10-20, or a markdown table cell holding one). Prose that
merely discusses a place -- including a pass write-up explaining that it is
missing -- does not count, which is the trap the first version of this fell into.

    python3 -I tools/audit_catalogue.py
"""
import re, sys

OLD = 'expeditions/indonesia-2027.md'
NEW = 'expeditions/indonesia-scored-20.md'

STOP = {'the','lake','danau','pulau','pantai','gua','goa','air','terjun','gili','teluk',
        'of','and','kepulauan','desa','kampung','pulo','tanjung','bay','beach','island',
        'islands','reef','riam','laguna','lagoon','sungai','telaga','permandian','padang',
        'bukit','cagar','taman','nusa','selat','mata','five','lagoons','overall','off',
        'unscored','opposite','sites','adjacent','east','west','north','south','coast',
        'besar','kecil','pink','blue','rock','bio','tides','neap','bioluminescence'}

# a line that states a /20 score
# a line that states a /20 score. Deliberately broad: score cells in this file
# appear as "**16**", "**18 · 18 · 18**", "| 15.5 |", "17 \u2192 16" and "16/20".
SCORE = re.compile(r'\*\*\s*1[0-9](?:\.5)?\b|\|\s*1[0-9](?:\.5)?\s*\||\b1[0-9](?:\.5)?\s*/\s*20\b')

def is_score_line(line):
    if SCORE.search(line):
        return True
    # a table row carrying a bare 10-20 in its own cell
    if line.lstrip().startswith('|'):
        return any(re.fullmatch(r'1[0-9](?:\.5)?', c.strip()) for c in line.split('|'))
    return False

def names(text):
    out = set()
    for m in re.finditer(r'^\|[^|]*\|\s*\*{0,2}([^|*()]+?)\*{0,2}\s*(?:\([^)]*\))?\s*\|', text, re.M):
        out.add(m.group(1).strip())
    for line in text.split('\n'):
        if '·' not in line:
            continue
        for chunk in line.split('·'):
            c = re.sub(r'\*|_|`|✓|⚠|✗|††|†|\\', '', chunk)
            c = re.sub(r'\([^)]*\)|\[[^\]]*\]|\d+', '', c).strip(' |—->#:;,.')
            if 2 < len(c) < 40:
                out.add(c)
    return out

def tokens(name):
    return [t for t in re.findall(r"[A-Za-z'-]{4,}", name) if t.lower() not in STOP]

def main():
    old = open(OLD).read()
    new_lines = open(NEW).read().split('\n')
    scored = [l.lower() for l in new_lines if is_score_line(l)]
    allnew = '\n'.join(new_lines).lower()

    unscored, discussed = [], []
    for n in sorted(names(old)):
        toks = tokens(n)
        if not toks:
            continue
        if any(t.lower() in l for t in toks for l in scored):
            continue
        (discussed if any(t.lower() in allnew for t in toks) else unscored).append(n)

    print(f"names in {OLD}: {len(names(old))}")
    print(f"scored lines in {NEW}: {len(scored)}\n")
    print(f"=== ABSENT: no score, never mentioned ({len(unscored)}) ===")
    for n in unscored:
        print(f"  {n}")
    print(f"\n=== MENTIONED BUT NEVER SCORED ({len(discussed)}) ===")
    for n in discussed:
        print(f"  {n}")
    return 0

if __name__ == '__main__':
    sys.exit(main())
