#!/usr/bin/env python3
"""Look up what Apple, Google and Microsoft call something.

  lookup.py "Edit" "Turn Off"        exact label, upper and lower case ignored
  lookup.py --contains "sign in"     every text that holds these words
  lookup.py --danish "Rediger"       start from the Danish text
  lookup.py --meaning "stop access"  Microsoft's definitions, when you lack the word

A copy of the sources is used: the one in this repository when it is there,
otherwise it is downloaded once to ~/.cache/ui-terminology. Nothing you look up
leaves the computer.
"""
import argparse, gzip, os, re, subprocess, sys
from collections import Counter, defaultdict
from pathlib import Path

SOURCES = ("apple", "google", "microsoft")
URL = "https://raw.githubusercontent.com/ngms-psh/agent-plugins/main/data/{}/terms.tsv.gz"
CACHE = Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "ui-terminology"


def load(source):
    """Rows of (english, danish, count, where, meaning), or None when out of reach."""
    for folder in Path(__file__).resolve().parents:
        path = folder / "data" / source / "terms.tsv.gz"
        if path.exists():
            break
    else:
        path = CACHE / f"{source}.tsv.gz"
        if not path.exists():
            CACHE.mkdir(parents=True, exist_ok=True)
            part = path.with_suffix(".part")
            done = subprocess.run(["curl", "-fsSL", "--max-time", "60", "-o", part, URL.format(source)])
            if done.returncode:
                part.unlink(missing_ok=True)
                return None
            part.rename(path)
    with gzip.open(path, "rt", encoding="utf-8") as lines:
        return [(en, da, int(n), where, meaning) for en, da, n, where, meaning in
                (line.rstrip("\n").split("\t") for line in lines)]


def plain(text):
    return re.sub(r"\s+", " ", text).strip().strip("…:›→+ ").replace("’", "'").lower()


def show(source, rows, limit):
    if not rows:
        return print(f"  {source}: not found")
    texts, where, meanings = Counter(), defaultdict(list), {}
    for en, da, n, place, meaning in rows:
        texts[en, da] += n
        where[en, da].append(place)
        meanings[en, da] = meaning
    print(f"  {source}: {sum(texts.values())} places")
    for (en, da), n in texts.most_common(limit):
        print(f"    {n:>4}  {en}" + (f"  =  {da}" if da else ""))
        print(f"          {meanings[en, da][:160] or where[en, da][0][:160]}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    how = parser.add_mutually_exclusive_group()
    how.add_argument("--contains", action="store_true")
    how.add_argument("--meaning", action="store_true")
    parser.add_argument("--danish", action="store_true")
    parser.add_argument("--limit", type=int, default=4)
    parser.add_argument("words", nargs="+")
    args = parser.parse_args()

    data = {source: load(source) for source in SOURCES}
    missing = [source for source, rows in data.items() if rows is None]
    if missing:
        print(f"No copy of {', '.join(missing)} could be read.", file=sys.stderr)
    for word in args.words:
        print(word)
        wanted = plain(word)
        parts = [re.compile(r"\b" + re.escape(part)) for part in wanted.split()]
        column = 1 if args.danish else 0
        for source, rows in data.items():
            if rows is None:
                continue
            if args.meaning:
                if source != "microsoft":
                    continue
                found = [r for r in rows if all(p.search(r[4].lower()) for p in parts)]
                found.sort(key=lambda r: len(r[4]))
            elif args.contains:
                found = [r for r in rows if wanted in plain(r[column])]
            else:
                found = [r for r in rows if plain(r[column]) == wanted]
            show(source, found, args.limit)


if __name__ == "__main__":
    main()
