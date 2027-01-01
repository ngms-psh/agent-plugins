#!/usr/bin/env python3
"""List the labels in a UI that Apple, Google and Microsoft do not use.

  check.py web/index.html src/           files or folders
  check.py --danish web/index.html       the UI is in Danish

Reads visible text, buttons, aria-label, title, alt and placeholder in HTML, JSX, TSX,
Vue and Svelte, and the values in JSON and .strings files. Text that code builds
at run time is not seen, so read the code for that.

AVOID    the word list names a better word
UNKNOWN  no source has this label: look it up by what it does
MIXED    one label is written two ways, such as "Save" and "save"
"""
import argparse, html, json, re, sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lookup import SOURCES, load, plain

MARKUP = {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte"}
TEXTS = {".json", ".strings"}
SKIP = {"node_modules", "dist", "build", ".git", "vendor"}
LONGEST = 5  # words; longer texts are sentences and are judged by reading


def labels(path):
    """Yield (line, label)."""
    text = path.read_text("utf-8", "replace")
    if path.suffix == ".json":
        def walk(value):
            if isinstance(value, dict):
                value = value.values()
            if isinstance(value, str):
                yield value
            elif not isinstance(value, (int, float, type(None))):
                for part in value:
                    yield from walk(part)
        try:
            found = list(walk(json.loads(text)))
        except ValueError:
            return
        for value in found:
            at = text.find(json.dumps(value, ensure_ascii=False))
            yield text.count("\n", 0, max(at, 0)) + 1, value
        return
    if path.suffix == ".strings":
        for match in re.finditer(r'=\s*"((?:[^"\\]|\\.)*)"\s*;', text):
            yield text.count("\n", 0, match.start()) + 1, match[1]
        return
    blank = lambda m: "\n" * m[0].count("\n")
    text = re.sub(r"<!--.*?-->|<(style|code|pre|kbd)\b.*?</\1>", blank, text, flags=re.S)
    if path.suffix in {".html", ".htm", ".vue", ".svelte"}:
        text = re.sub(r"<script\b.*?</script>", blank, text, flags=re.S)
    for match in re.finditer(r'\b(?:aria-label|title|placeholder|alt)="([^"{}]+)"', text):
        yield text.count("\n", 0, match.start()) + 1, match[1]
    for match in re.finditer(r"(?<=>)([^<>{}=;]+)(?=</?[a-zA-Z])", text):
        yield text.count("\n", 0, match.start(1) + len(match[1]) - len(match[1].lstrip())) + 1, match[1]


def files(paths):
    for path in map(Path, paths):
        if path.is_file():
            yield path
        else:
            for found in sorted(path.rglob("*")):
                if found.suffix in MARKUP and not SKIP & set(found.parts):
                    yield found


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--danish", action="store_true")
    parser.add_argument("--terms", default="docs/ui-terms.md", help="the project's own words")
    parser.add_argument("paths", nargs="+")
    args = parser.parse_args()

    column = 1 if args.danish else 0
    known = set()
    for source in SOURCES:
        rows = load(source)
        if rows is None:
            sys.exit(f"The copy of {source} could not be read, so nothing was checked.")
        known.update(plain(row[column]) for row in rows)
    own = Path(args.terms)
    if own.exists():
        for line in own.read_text("utf-8").splitlines():
            if line.startswith("|"):
                known.add(plain(line.split("|")[1]))

    better = {}
    table = Path(__file__).resolve().parent.parent / "references/terms.tsv"
    for line in table.read_text("utf-8").splitlines()[1:]:
        _, meaning, *words = line.split("\t")
        word, avoid = words[2:4] if args.danish else words[:2]
        for other in filter(None, avoid.split(", ")):
            better[plain(other)] = f"{word} ({meaning.lower()})"

    found = defaultdict(list)
    for path in files(args.paths):
        for line, label in labels(path):
            label = re.sub(r"\s+", " ", html.unescape(label)).strip()
            if re.search(r"[^\W\d_]{2}", label):
                found[label].append(f"{path}:{line}")

    spellings = defaultdict(set)
    counts = {"AVOID": 0, "UNKNOWN": 0, "MIXED": 0}
    for label, where in found.items():
        word = plain(label)
        spellings[word].add(label.rstrip("…:"))
        if len(label.split()) > LONGEST or label.endswith(".") or not label[0].isalnum():
            continue
        kind = "AVOID" if word in better else "UNKNOWN" if word not in known else None
        if kind:
            counts[kind] += 1
            hint = f"  ->  {better[word]}" if kind == "AVOID" else ""
            print(f"{kind:8} {label}{hint}   {where[0]}" + (f" and {len(where) - 1} more" if len(where) > 1 else ""))
    for ways in spellings.values():
        if len(ways) > 1:
            counts["MIXED"] += 1
            print(f"{'MIXED':8} {' / '.join(sorted(ways))}")
    print(f"{len(found)} texts: " + ", ".join(f"{n} {kind.lower()}" for kind, n in counts.items()))


if __name__ == "__main__":
    main()
