"""Check the collection before a release.

py -3 tools/check_release.py [name ...]      (from the repository's root; the names are private ones that must not appear)

- every translation file has the expected shape, the AI label, and a licence its source allows, and marks a term kept in
  the original language with stars, as FORMAT.md says, not with tags;
- catalogue.csv lists exactly the files there are, with their licences, lines and words, and the README gives
  their totals of files and lines;
- no file holds a local path or a private detail, and nothing comes from a source that is non-commercial or marked
  not for distribution;
- every file in testimonia/passages has the expected shape, the AI label and CC BY-SA 4.0, and its catalogue and README match it.
Prints PASS, or every problem found and exits 1.
"""
import csv, glob, itertools, json, os, re, sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
problems = []
KEYS = ["work_urn", "edition_urn", "source_edition", "language", "translator", "model", "made", "updated", "header", "notes", "nodes"]
HEADER = ["title", "author", "publisher", "date", "source", "statement", "availability"]
# Geste marks these transcriptions "Fichier de travail, à ne pas diffuser"
NOT_FOR_DISTRIBUTION = ("urn:geste:transcr-otin-a", "urn:geste:transcr-otin-b", "urn:geste:transcr-otin-m")
TAG = re.compile(r"</?(?:i|em|b|strong|sup|sub|span|p|br)(?:\s+[\w-]+=[^<>]*)?\s*/?>")

files = {}
for path in sorted(glob.glob(os.path.join(ROOT, "translations", "*.json"))):
    name = "translations/" + os.path.basename(path)
    try:
        d = json.load(open(path, encoding="utf-8"))
    except ValueError as ex:
        problems.append(f"{name}: not valid JSON ({ex})")
        continue
    files[name] = d
    missing = [k for k in KEYS if k not in d] + [f"header.{k}" for k in HEADER if k not in d.get("header", {})]
    if missing:
        problems.append(f"{name}: missing {missing}")
        continue
    if d["translator"] != "Claude (AI-generated)" or d["edition_urn"] != d["work_urn"] + ".ai-claude":
        problems.append(f"{name}: translator or edition identifier is not the collection's")
    if "AI-generated" not in d["header"]["statement"] or "No specialist has reviewed it" not in d["header"]["statement"]:
        problems.append(f"{name}: the header does not carry the AI label")
    if "whole_work" in d and (d["whole_work"] is not True or not any(x in d["header"]["statement"] for x in ("only in samples", "read all of it against the original"))):
        problems.append(f"{name}: a whole work whose header does not say how far it was checked")
    av = d["header"]["availability"]
    if not (av.startswith("CC BY-SA 4.0") or av.startswith("CC BY 4.0")):
        problems.append(f"{name}: licence is neither CC BY-SA 4.0 nor CC BY 4.0")
    if "BY-SA" in d["header"]["source"] and not av.startswith("CC BY-SA 4.0"):
        problems.append(f"{name}: the source is share-alike but the translation is not")
    if re.search(r"\bNC\b|non-?commercial", d["header"]["source"] + av, re.I):
        problems.append(f"{name}: a non-commercial source")
    if d["source_edition"].startswith(NOT_FOR_DISTRIBUTION):
        problems.append(f"{name}: a source marked not for distribution")
    refs = [n.get("ref") for n in d["nodes"]]
    if not refs or len(set(refs)) != len(refs) or any(not (n.get("text") or "").strip() for n in d["nodes"]):
        problems.append(f"{name}: lines missing, repeated or empty")
    # Only these tags: an editor's supplement may also stand in angle brackets.
    tagged = [r for r, x in [(n.get("ref"), n.get("text") or "") for n in d["nodes"]] + list(d["notes"].items()) if TAG.search(x)]
    if tagged:
        problems.append(f"{name}: tags in the text at {tagged[:3]}")

with open(os.path.join(ROOT, "catalogue.csv"), encoding="utf-8", newline="") as fh:
    rows = {r["file"]: r for r in csv.DictReader(fh)}
if set(rows) != set(files):
    problems.append(f"catalogue.csv and translations/ differ: {sorted(set(rows) ^ set(files))[:5]}")
for name, d in files.items():
    r = rows.get(name)
    if not r:
        continue
    words = sum(len(n["text"].split()) for n in d["nodes"])
    if (r["source_edition"] != d["source_edition"] or int(r["lines"]) != len(d["nodes"]) or int(r["english_words"]) != words
            or not d["header"]["availability"].startswith(r["licence"]) or r["credit"] != d["header"]["availability"]):
        problems.append(f"catalogue.csv: the row for {name} does not match the file")
whole_works = [d for d in files.values() if d.get("whole_work")]
readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
for figure in (f"has {len(files):,} files", f"**{len(files) - len(whole_works):,} hold cited passages**", f"**{len(whole_works):,} are whole works**",
               f"on {sum(len(d['nodes']) for d in whole_works):,} lines", f"on {sum(len(d['nodes']) for d in files.values() if not d.get('whole_work')):,} lines"):
    if figure not in readme:
        problems.append(f"README.md does not say {figure!r}")

# The Testimonia folder
PROJECTS = ("perseus-greek", "perseus-latin", "first1k-greek", "csel", "patrologia-latina")
TKEYS = ["source_edition", "source_urn", "title", "author", "language", "source_project", "translator", "model", "made", "source", "statement", "availability", "passages"]
PKEYS = ["id", "ref", "original", "english", "notes", "reviewed", "corrected"]
tfiles, ids = {}, set()
for path in sorted(glob.glob(os.path.join(ROOT, "testimonia", "passages", "*.json"))):
    name = "testimonia/passages/" + os.path.basename(path)
    try:
        d = json.load(open(path, encoding="utf-8"))
    except ValueError as ex:
        problems.append(f"{name}: not valid JSON ({ex})")
        continue
    tfiles[name] = d
    missing = [k for k in TKEYS if k not in d]
    if missing:
        problems.append(f"{name}: missing {missing}")
        continue
    if os.path.basename(path) != d["source_edition"] + ".json" or d["source_project"] not in PROJECTS or d["language"] not in ("Greek", "Latin"):
        problems.append(f"{name}: file name, source project or language is not the folder's")
    if d["translator"] != "Claude (AI-generated)" or "AI-generated" not in d["statement"] or "No specialist has reviewed it" not in d["statement"]:
        problems.append(f"{name}: the file does not carry the AI label")
    if not d["availability"].startswith("CC BY-SA 4.0") or re.search(r"\bNC\b|non-?commercial", d["source"] + d["availability"], re.I):
        problems.append(f"{name}: licence is not CC BY-SA 4.0")
    if not d["passages"]:
        problems.append(f"{name}: no passages")
    for p in d["passages"]:
        if [k for k in PKEYS if k not in p] or not (p["original"] or "").strip() or not (p["english"] or "").strip():
            problems.append(f"{name}: passage {p.get('id')} is missing a field or is empty")
        elif p["id"] in ids:
            problems.append(f"{name}: passage {p['id']} is repeated")
        elif not (isinstance(p["reviewed"], bool) and isinstance(p["corrected"], bool)):
            problems.append(f"{name}: passage {p['id']} has a reviewed or corrected flag that is not true or false")
        elif "context_before" in p["notes"] or "context_after" in p["notes"]:
            problems.append(f"{name}: passage {p['id']} has a note using the translators' field names")
        ids.add(p.get("id"))

with open(os.path.join(ROOT, "testimonia", "catalogue.csv"), encoding="utf-8", newline="") as fh:
    trows = {r["file"]: r for r in csv.DictReader(fh)}
if set(trows) != set(tfiles):
    problems.append(f"testimonia/catalogue.csv and testimonia/passages differ: {sorted(set(trows) ^ set(tfiles))[:5]}")
for name, d in tfiles.items():
    r = trows.get(name)
    if r and "passages" in d and (r["source_edition"] != d["source_edition"] or int(r["passages"]) != len(d["passages"]) or r["credit"] != d["availability"]
                                  or int(r["reviewed"]) != sum(p["reviewed"] for p in d["passages"])
                                  or int(r["corrected"]) != sum(p["corrected"] for p in d["passages"])
                                  or int(r["english_words"]) != sum(len(p["english"].split()) for p in d["passages"])):
        problems.append(f"testimonia/catalogue.csv: the row for {name} does not match the file")
all_p = [p for d in tfiles.values() for p in d.get("passages", [])]
readme = open(os.path.join(ROOT, "testimonia", "README.md"), encoding="utf-8").read()
for figure in (f"{len(tfiles):,}", f"{len(all_p):,}", f"{sum(p['reviewed'] for p in all_p):,}", f"{sum(not p['reviewed'] for p in all_p):,}",
               f"{sum(len(p['english'].split()) for p in all_p):,}"):
    if figure not in readme:
        problems.append(f"testimonia/README.md does not give {figure}")

PRIVATE = [r"[A-Za-z]:[\\/]{1,2}(?:Users|Projects)\b", r"/[a-z]/(?:Users|Projects)/", r"AppData", r"scratchpad", r"_Backup", r"publish-antikythera", r"passphrase"]
EMAIL = r"[\w.+-]{1,64}@[\w-]+\.[\w.]+"
# Names are given when the check is run, so that this file does not hold them. An ancient text, a header that names translators, or a
# record that discusses either may name someone else who is called the same; there only two of the names together count.
NAMES = sys.argv[1:]
SINGLE = [rf"\b{re.escape(n)}\b" for n in NAMES]
PAIRS = [rf"\b{re.escape(a)}\b\W+(?:\w+\W+)?{re.escape(b)}\b" for a, b in itertools.permutations(NAMES, 2)]
QUOTED = ("before", "after", "original", "english", "why")   # what the whole-works reviews say of the texts, line by line


def unquoted(x):
    if isinstance(x, dict):
        return {k: unquoted(v) for k, v in x.items() if k not in QUOTED}
    return [unquoted(v) for v in x] if isinstance(x, list) else x


def leak(rel, text, doc=None):
    """The first private detail in a file, or None. doc is the file's content where it is a whole work."""
    for pat in PRIVATE + ([EMAIL] if "@" in text else []):
        m = re.search(pat, text, re.I)
        if m:
            return m.group(0)
    if not any(n.lower() in text.lower() for n in NAMES):
        return None
    if rel.startswith(("testimonia/passages/", "method/reviews/testimonia", "method/searches/")):
        own = ""
    elif doc and doc.get("whole_work") is True:
        own = json.dumps({k: v for k, v in doc.items() if k not in ("nodes", "notes", "header")}, ensure_ascii=False)
    elif rel.startswith("method/reviews/whole-works") and rel.endswith(".json"):
        own = json.dumps(unquoted(json.loads(text)), ensure_ascii=False)
    else:
        own = text
    m = next(filter(None, [re.search(pat, own, re.I) for pat in SINGLE] + [re.search(pat, text, re.I) for pat in PAIRS]), None)
    return m.group(0) if m else None


for path in glob.glob(os.path.join(ROOT, "**", "*"), recursive=True):
    if os.path.isdir(path) or os.sep + ".git" + os.sep in path or path.endswith("check_release.py"):
        continue
    rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
    found = leak(rel, open(path, encoding="utf-8", errors="replace").read(), files.get(rel))
    if found:
        problems.append(f"{rel}: private detail or local path ({found!r})")

if problems:
    print("\n".join(problems))
    print(f"FAIL: {len(problems)} problems")
    sys.exit(1)
by = {}
for r in rows.values():
    by[r["licence"]] = by.get(r["licence"], 0) + 1
print(f"PASS: {len(files)} translations, {sum(len(d['nodes']) for d in files.values()):,} lines, licences {by}; catalogue matches; "
      "nothing private, non-commercial or restricted." + ("" if NAMES else " No names were given to look for."))
print(f"PASS: testimonia: {len(tfiles):,} editions, {len(all_p):,} passages, {sum(p['reviewed'] for p in all_p):,} reviewed, "
      f"{sum(p['corrected'] for p in all_p):,} corrected; catalogue and README match.")
