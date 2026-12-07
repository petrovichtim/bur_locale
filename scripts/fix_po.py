#!/usr/bin/env python3
"""
fix_po.py — техническая нормализация переводов перед отправкой в upstream.

Запускать после любой перегенерации .po и после merge_results.py:

    pip install polib
    python3 scripts/fix_po.py            # исправить
    python3 scripts/fix_po.py --check    # только отчёт, код возврата 1 при находках

Что делает (все правки идемпотентны):

1. Чужие буквы. В словах с кириллицей греческие γ Γ θ Θ и латинские h H y Y
   (а также a c e o p x) заменяются на бурятские ү Ү ө Ө һ Һ ү Ү и кириллические (наследие наборов без бурятской
   раскладки). Латинские слова и плейсхолдеры (%y, https, Hz) не трогаются.
   Применяется к msgstr во всех .po и к бурятским полям data/*.json и
   */en_bua_dict.json.
2. Акселераторы. Если в msgid есть «&X» (KDE/Qt) или «_X» (GTK), а в msgstr
   маркера нет — маркер ставится перед первой буквой перевода.
3. Концевая пунктуация. «…», «...» и «:» в конце msgid переносятся в msgstr;
   концевой перевод строки приводится к виду msgid (требование msgfmt -c).
4. Обрамление <…>: «<Merge>» → «<…>» в переводе.
5. Заголовок: Language: bua, Plural-Forms: nplurals=1; plural=0; (как в CLDR:
   для bua действует только категория other).
6. Отчёт о строках, где набор плейсхолдеров в msgstr не совпадает с msgid, и
   о словах, где кириллица смешана с прочей латиницей (нужен человек).
"""
import argparse
import json
import re
import sys
from pathlib import Path

try:
    import polib
except ImportError:
    sys.exit("Нужен polib: pip install polib")

ROOT = Path(__file__).resolve().parent.parent

LOOKALIKE = {
    "γ": "ү", "Γ": "Ү", "θ": "ө", "Θ": "Ө",
    "h": "һ", "H": "Һ", "y": "ү", "Y": "Ү",
    "a": "а", "c": "с", "e": "е", "o": "о", "p": "р", "x": "х",
}
WORD = re.compile(r"[^\W\d_]+")
CYR = re.compile(r"[Ѐ-ӿ]")
FOREIGN = re.compile(r"[A-Za-zͰ-Ͽ]")
PLACEHOLDER = re.compile(
    r"%\d+|%[-+ #0]*\d*(?:\.\d+)?l{0,2}[sdiufgcxXp]|%\([a-zA-Z_]+\)[sd]"
    r"|\{[a-zA-Z0-9_]*\}|%%"
)
ENTITY = re.compile(r"&\w+;")
PLURAL_FORMS = "nplurals=1; plural=0;"


def fix_letters(text, mixed=None):
    """Заменяет буквы-двойники внутри кириллических слов."""
    def repl(m):
        w = m.group(0)
        if not CYR.search(w):
            return w
        foreign = FOREIGN.findall(w)
        if not foreign:
            return w
        if all(ch in LOOKALIKE for ch in foreign):
            return "".join(LOOKALIKE.get(ch, ch) for ch in w)
        if mixed is not None:
            mixed.append(w)
        return w
    return WORD.sub(repl, text)


def add_marker(msgstr, marker):
    """Ставит маркер акселератора перед первой буквой перевода."""
    m = re.search(r"[^\W\d_]", msgstr)
    if not m:
        return msgstr
    return msgstr[:m.start()] + marker + msgstr[m.start():]


def fix_accel(msgid, msgstr, gtk):
    src = ENTITY.sub("", msgid)
    dst = ENTITY.sub("", msgstr)
    if re.search(r"&\w", src) and not re.search(r"&\w", dst):
        return add_marker(msgstr, "&")
    if gtk and "_" in src and "_" not in dst and re.search(r"_[A-Za-z]", src) \
            and not re.fullmatch(r"[a-z0-9]+(_[a-z0-9]+)+", src):
        return add_marker(msgstr, "_")
    return msgstr


def fix_tail(msgid, msgstr):
    """Переносит концевые «…», «...», «:» и перевод строки из msgid."""
    body = msgstr.rstrip()
    src = msgid.rstrip()
    if src.endswith("…") or src.endswith("..."):
        if not (body.endswith("…") or body.endswith("...")):
            body = body.rstrip(".") + ("…" if src.endswith("…") else "...")
    elif src.endswith(":") and not body.endswith(":"):
        body += ":"
    elif body == msgstr.rstrip() and msgid.endswith("\n") == msgstr.endswith("\n"):
        return msgstr
    return body + ("\n" if msgid.endswith("\n") else msgstr[len(msgstr.rstrip()):].replace("\n", ""))


def fix_brackets(msgid, msgstr):
    if re.fullmatch(r"<[^<>]+>", msgid) and not msgstr.startswith("<"):
        return "<" + msgstr[:1].upper() + msgstr[1:] + ">"
    return msgstr


def process_po(path, check, report):
    po = polib.pofile(str(path), wrapwidth=0)
    gtk = path.parent.parent.name.split("-")[0] not in ("kde", "lxqt")
    changed = 0
    for e in po:
        if e.obsolete or not e.msgstr:
            continue
        mixed = []
        new = fix_letters(e.msgstr, mixed)
        new = fix_brackets(e.msgid, new)
        new = fix_accel(e.msgid, new, gtk)
        new = fix_tail(e.msgid, new)
        for w in mixed:
            report["mixed"].append(f"{path.relative_to(ROOT)}: {w}")
        if sorted(PLACEHOLDER.findall(e.msgid)) != sorted(PLACEHOLDER.findall(new)):
            report["placeholders"].append(
                f"{path.relative_to(ROOT)}: {e.msgid!r} => {new!r}")
        if new != e.msgstr:
            changed += 1
            e.msgstr = new
    meta = dict(po.metadata)
    po.metadata["Language"] = "bua"
    po.metadata["Language-Team"] = "Buriat <burdic.lite@gmail.com>"
    po.metadata["Last-Translator"] = "Vladimir Timofeev <burdic.lite@gmail.com>"
    po.metadata["Plural-Forms"] = PLURAL_FORMS
    if dict(po.metadata) != meta:
        changed += 1
    if changed and not check:
        po.save(str(path))
    return changed


def walk_json(node, keys, counter):
    if isinstance(node, list):
        for x in node:
            walk_json(x, keys, counter)
    elif isinstance(node, dict):
        for k, v in node.items():
            if isinstance(v, str) and k in keys:
                new = fix_letters(v)
                if new != v:
                    node[k] = new
                    counter[0] += 1
            else:
                walk_json(v, keys, counter)


def process_json(path, check):
    data = json.loads(path.read_text(encoding="utf-8"))
    counter = [0]
    walk_json(data, {"b", "tb", "bua"}, counter)
    if counter[0] and not check:
        path.write_text(
            json.dumps(data, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8")
    return counter[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="ничего не менять")
    args = ap.parse_args()

    report = {"mixed": [], "placeholders": []}
    total = 0
    for po in sorted(ROOT.glob("*-bua/po/*.po")):
        n = process_po(po, args.check, report)
        if n:
            print(f"{po.relative_to(ROOT)}: {n}")
            total += n
    for js in sorted(list(ROOT.glob("data/*.json")) + list(ROOT.glob("*-bua/en_bua_dict.json"))):
        n = process_json(js, args.check)
        if n:
            print(f"{js.relative_to(ROOT)}: {n}")
            total += n

    print(f"\nСтрок {'к исправлению' if args.check else 'исправлено'}: {total}")
    for key, title in (("placeholders", "Плейсхолдеры не совпадают"),
                       ("mixed", "Кириллица смешана с латиницей")):
        items = sorted(set(report[key]))
        if items:
            print(f"\n{title} ({len(items)}):")
            for line in items[:40]:
                print("  " + line)
            if len(items) > 40:
                print(f"  … ещё {len(items) - 40}")
    if args.check and total:
        sys.exit(1)


if __name__ == "__main__":
    main()
