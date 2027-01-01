#!/usr/bin/env python3
"""Make skills/ui-terminology/references/terms.tsv from tools/concepts.txt and the sources.

Every word gets its evidence: how many places each source uses it, and its
Danish text. Prints words that fewer than two sources know, and avoided words
that a source does use, so both can be judged by hand.
"""
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills/ui-terminology/scripts"))
from lookup import SOURCES, load, plain

index = {source: {} for source in SOURCES}
for source in SOURCES:
    for row in load(source):
        index[source].setdefault(plain(row[0]), []).append(row)


def count(source, word):
    return sum(row[2] for row in index[source].get(plain(word), []))


def danish(word):
    best = []
    for source in SOURCES:
        texts = Counter()
        for _, da, n, *_ in index[source].get(plain(word), []):
            if da and plain(da) != plain(word) or da and source != "microsoft":
                texts[da] += n
        best.append(texts.most_common(1)[0][0] if texts else "")
    return best


out = ["area\tmeaning\tword\tavoid\tapple\tgoogle\tmicrosoft\tdanish_apple\tdanish_google\tdanish_microsoft"]
area = ""
for line in (ROOT / "tools/concepts.txt").read_text("utf-8").splitlines():
    if line.startswith("["):
        area = line.strip("[]")
    elif line and not line.startswith("#"):
        meaning, word, avoid = line.split("|")
        counts = [count(source, word) for source in SOURCES]
        if sum(n > 0 for n in counts) < 2:
            print(f"few sources: {word} {counts}")
        for other in avoid.split(", "):
            used = [count(source, other) for source in SOURCES]
            if sum(used[:2]) > 2:
                print(f"in use: {other} {used} (avoided for {word} {counts})")
        out.append("\t".join([area, meaning, word, avoid, *map(str, counts), *danish(word)]))
path = ROOT / "skills/ui-terminology/references/terms.tsv"
path.write_text("\n".join(out) + "\n", "utf-8")
print(f"{len(out) - 1} words")
