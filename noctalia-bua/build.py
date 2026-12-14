#!/usr/bin/env python3
"""Build Noctalia bua.json from upstream en/ru catalogs + work/*.tsv translations."""
import json, re, collections, sys
from pathlib import Path
D = Path(__file__).resolve().parent
en = json.load(open(D/'upstream/en.json', encoding='utf-8'))
ru = json.load(open(D/'upstream/ru.json', encoding='utf-8'))
def walk(x, p=""):
    if isinstance(x, dict):
        for k, v in x.items(): yield from walk(v, f"{p}.{k}" if p else k)
    else: yield p, x
E = dict(walk(en)); R = dict(walk(ru))
b = json.load(open(D/'work/batches.json', encoding='utf-8'))
s1 = json.load(open(D/'work/batch_s1.json', encoding='utf-8'))
def load_tsv(path, src):
    out = {}
    for line in open(path, encoding='utf-8'):
        line = line.rstrip('\n')
        if not line: continue
        i, txt = line.split('\t', 1)
        out[src[int(i)]] = json.loads('"' + txt.replace('"', '\\"').replace('\\\\"', '\\"') + '"')
    return out
TR = {}
TR.update(load_tsv(D/'work/ns_0.tsv', b['nonsettings']))
TR.update(load_tsv(D/'work/ns_1.tsv', b['nonsettings']))
TR.update(load_tsv(D/'work/s1.tsv', s1))
s2 = json.load(open(D/'work/batch_s2.json', encoding='utf-8'))
for p in sorted(D.glob('work/s2_*.tsv')):
    TR.update(load_tsv(p, s2))
FIX = [("Товчлол", "Түргэн тобшо"), ("товчлол", "түргэн тобшо"), ("товч", "тобш"), ("Товч", "Тобш"), ("Харах…", "Хараха…")]
def fix(s):
    for a, c in FIX: s = s.replace(a, c)
    s = re.sub(r'(?<=[А-Яа-яЁёҮүӨөҺһ])H|H(?=[А-Яа-яЁёҮүӨөҺһ])', 'Һ', s)
    s = re.sub(r'(?<=[А-Яа-яЁёҮүӨөҺһ])h|h(?=[А-Яа-яЁёҮүӨөҺһ])', 'һ', s)
    return s
TR = {k: fix(v) for k, v in TR.items()}
# The English source string is shared by more than one sense. These keys
# do not follow the string-level glossary entry.
def key_term(kp, src):
    if src == "Clear" and kp.startswith("weather."):
        return "Сэлмэг"  # weather; UI action Clear stays Сэбэрлэхэ
    if kp == "ui.controls.key-names.home":
        return "Гэр"  # Home key; a Home page stays the page wording
    return None
PH = re.compile(r'\{[^{}]*\}|%\d|\n|\$\([^)]*\)')
def ph(s): return collections.Counter(PH.findall(s))
def build(fallback):
    def rec(node, p=""):
        o = {}
        for k, v in node.items():
            kp = f"{p}.{k}" if p else k
            if isinstance(v, dict): o[k] = rec(v, kp)
            elif (term := key_term(kp, v)) is not None: o[k] = term
            elif v in TR: o[k] = TR[v]
            elif fallback: o[k] = R.get(kp, v)
        return {k: v for k, v in o.items() if v != {}}
    return rec(en)
full = build(True); only = build(False)
F = dict(walk(full)); O = dict(walk(only))
errs = [(k, E[k], F[k]) for k in E if ph(E[k]) != ph(F[k])]
missing = [k for k in E if k not in F]
latin = [k for k in O if re.search(r'[A-Za-z]', re.sub(r'\{[^}]*\}|[A-Za-z0-9_.+\-/]*[A-Za-z][A-Za-z0-9_.+\-/()$]*', '', O[k]))]
ru_fb = [k for k in E if k not in O and k in R]
en_fb = [k for k in E if k not in O and k not in R]
json.dump(full, open(D/'bua.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
json.dump(only, open(D/'bua.only.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
with open(D/'untranslated.tsv', 'w', encoding='utf-8') as f:
    f.write("key\ten\tru\n")
    for k in E:
        if k not in O: f.write(f"{k}\t{json.dumps(E[k], ensure_ascii=False)[1:-1]}\t{json.dumps(R.get(k, ''), ensure_ascii=False)[1:-1]}\n")
stats = {"noctalia_version": "5.6.0", "total_keys": len(E), "buryat_keys": len(O), "russian_fallback_keys": len(ru_fb),
         "english_fallback_keys": len(en_fb), "unique_source_strings_translated": len(TR),
         "placeholder_errors": len(errs), "missing_keys": len(missing),
         "coverage_percent": round(100 * len(O) / len(E), 1),
         "by_section": {s: f"{sum(1 for k in O if k.split('.')[0]==s)}/{sum(1 for k in E if k.split('.')[0]==s)}" for s in en}}
json.dump(stats, open(D/'stats.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(json.dumps(stats, ensure_ascii=False, indent=1))
for e in errs[:20]: print("PH-ERR", e)
print("latin-suspect sample:", [(k, O[k]) for k in latin[:8]])
sys.exit(1 if errs or missing else 0)
