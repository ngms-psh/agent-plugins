#!/usr/bin/env python3
"""Turn the raw texts of each source into data/<source>/terms.tsv.gz.

  build_sources.py google <folder with app.values.xml and app.values-da.xml>
  build_sources.py microsoft <DANISH.tbx>
  build_sources.py apple <rows.tsv: table, group, key, text, language, file, bundle>

Every file has the same five columns: English, Danish, count, where, meaning.
"Count" is the number of places that hold this pair of texts.
"""
import gzip, html, re, sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGUAGE = "da"


def clean(text):
    return re.sub(r"\s+", " ", text).strip()


def write(source, pairs):
    """pairs: {(english, danish): [count, [where, ...], meaning]}"""
    out = ROOT / "data" / source / "terms.tsv.gz"
    out.parent.mkdir(parents=True, exist_ok=True)
    rows = sorted(pairs.items(), key=lambda p: (p[0][0].lower(), p[0][0], -p[1][0], p[0][1]))
    with open(out, "wb") as raw, gzip.GzipFile("", "wb", 9, raw, mtime=0) as gz:
        for (en, da), (count, where, meaning) in rows:
            gz.write(("\t".join([en, da, str(count), "; ".join(where), meaning]) + "\n").encode())
    print(f"{source}: {len(rows)} rows, {out.stat().st_size / 1e6:.1f} MB")


def add(pairs, en, da, where, meaning=""):
    en, da = clean(en), clean(da)
    if not en:
        return
    row = pairs.setdefault((en, da), [0, [], ""])
    row[0] += 1
    meaning = clean(meaning)
    if meaning and meaning not in row[2]:
        row[2] += (" | " if row[2] else "") + meaning
    if len(row[1]) < 3 and where not in row[1]:
        row[1].append(where)


def google(folder):
    def strings(path):
        found = {}
        text = re.sub(r"<!--.*?-->", "", path.read_text("utf-8"), flags=re.S)
        for attributes, value in re.findall(r"<string ([^>]*)>(.*?)</string>", text, re.S):
            key = re.search(r"""name *= *["']([^"']+)""", attributes)[1]
            product = re.search(r'product="([^"]+)"', attributes)
            value = html.unescape(re.sub(r"<[^>]+>", "", value)).strip().strip('"')
            value = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m[1], 16)), value)
            value = value.replace("\\n", " ").replace("\\'", "'").replace('\\"', '"')
            found[key, product and product[1]] = value
        return found

    pairs = {}
    for path in sorted(Path(folder).glob("*.values.xml")):
        app = path.name.split(".")[0]
        other = path.with_name(f"{app}.values-{LANGUAGE}.xml")
        english, danish = strings(path), strings(other) if other.exists() else {}
        for key, value in english.items():
            add(pairs, value, danish.get(key, ""), f"{app}/{key[0]}")
    write("google", pairs)


def microsoft(tbx):
    pairs = {}
    for entry in re.findall(r"<termEntry.*?</termEntry>", Path(tbx).read_text("utf-8"), re.S):
        meaning = re.search(r'<descrip type="definition">(.*?)</descrip>', entry, re.S)
        terms = defaultdict(list)
        for language, body in re.findall(r'<langSet xml:lang="([^"]+)">(.*?)</langSet>', entry, re.S):
            terms[language] += [html.unescape(t) for t in re.findall(r"<term [^>]*>(.*?)</term>", body, re.S)]
        kind = re.search(r'<termNote type="partOfSpeech">(.*?)</termNote>', entry)
        for en in terms["en-US"]:
            for da in terms[LANGUAGE] or [""]:
                add(pairs, en, da, kind[1].lower() if kind else "", html.unescape(meaning[1]) if meaning else "")
    write("microsoft", pairs)


def apple(rows):
    groups = defaultdict(lambda: defaultdict(Counter))
    where = {}
    with open(rows, encoding="utf-8", errors="replace") as lines:
        for line in lines:
            table, group, key, text, language, _, bundle = line.rstrip("\n").split("\t")
            text = text.replace("\\n", " ").replace("\\t", " ").replace("\\\\", "\\")
            groups[table, group][language][text] += 1
            where[table, group] = f"{table} {bundle.rsplit('.', 1)[0]}/{key[:60]}"
    pairs = {}
    for group, languages in groups.items():
        english = languages.get("en") or languages.get("en_US") or languages.get("en_GB") or languages.get("en_AU")
        if not english:
            continue
        en = english.most_common(1)[0][0]
        danish = languages.get(LANGUAGE)
        if len(en) > 300 or en.startswith(("{", "<")):  # data, not text
            continue
        add(pairs, en, danish.most_common(1)[0][0] if danish else "", clean(where[group]))
    write("apple", pairs)


if __name__ == "__main__":
    {"google": google, "microsoft": microsoft, "apple": apple}[sys.argv[1]](sys.argv[2])
