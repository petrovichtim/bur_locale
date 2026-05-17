#!/usr/bin/env python3
"""
merge_glossary.py — объединяет Microsoft IT Glossary (бурятский) в vocabulary.json.

Использование:
    python3 merge_glossary.py [путь_к_glossary.xlsx]

По умолчанию ищет файл IT-Glossary_En_Rus_Mn_Bur.xlsx в родительской папке.

Файл MS Glossary не распространяется в этом репозитории по лицензионным
соображениям. Вам нужно получить его отдельно (например, через
Microsoft Language Portal) и положить рядом со скриптами.

Скрипт извлекает:
  - русские термины с одобренным бурятским переводом → words/phrases
  - английские термины с одобренным бурятским переводом → en_bxr_dict.json
  - категория "Компьютер и интернет" для фраз

Требует: openpyxl
    pip install openpyxl
"""
import json
import re
import shutil
import sys
from pathlib import Path

try:
    import openpyxl
except ImportError:
    print("ОШИБКА: требуется openpyxl. Установите: pip install openpyxl")
    sys.exit(1)


SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent

VOCAB_PATH = ROOT / "data" / "vocabulary.json"
DICT_OUT_PATH = ROOT / "data" / "en_bxr_dict.json"


def extract_english(desc: str) -> str | None:
    """Достаёт английский термин из описания формата 'EnglishTerm (English). ...'"""
    if not desc:
        return None
    m = re.match(r"^(.+?)\s*\(English\)\.", desc)
    return m.group(1).strip() if m else None


def main():
    xlsx_path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "IT-Glossary_En_Rus_Mn_Bur.xlsx"
    if not xlsx_path.exists():
        print(f"ОШИБКА: не найден файл {xlsx_path}")
        print("Положите IT-Glossary_En_Rus_Mn_Bur.xlsx в корень репозитория")
        print("или передайте путь аргументом.")
        sys.exit(1)

    if not VOCAB_PATH.exists():
        print(f"ОШИБКА: не найден {VOCAB_PATH}")
        sys.exit(1)

    # Бэкап
    backup = VOCAB_PATH.with_suffix(".json.bak")
    shutil.copy(VOCAB_PATH, backup)
    print(f"Бэкап: {backup}")

    # Загрузка существующего словаря
    with open(VOCAB_PATH, "r", encoding="utf-8") as f:
        vocab = json.load(f)

    existing_r = set(w["r"].strip().lower() for w in vocab["words"])
    existing_r |= set(p["r"].strip().lower() for p in vocab["phrases"])
    existing_phrases = set((p["tr"], p["r"].strip().lower()) for p in vocab["phrases"])
    print(f"Старт: {len(vocab['words'])} words, {len(vocab['phrases'])} phrases")

    # Чтение xlsx
    wb = openpyxl.load_workbook(xlsx_path)
    ws = wb["Comments"]

    rows = []
    for row in ws.iter_rows(min_row=2, values_only=True):
        term = row[1]
        desc = row[2] or ""
        translation = row[3]
        approved = row[7]
        if not approved or not term or not translation:
            continue
        rows.append((str(term).strip(), str(desc).strip(), str(translation).strip()))

    print(f"Одобренных строк в xlsx: {len(rows)}")

    # Добавляем в words (включая англицизмы и латиницу)
    it_topic_ru = "Компьютер и интернет"
    it_topic_bu = "Компьютер ба Интернет"
    added_words = 0
    added_phrases = 0
    en_bxr = {}

    for term, desc, tr in rows:
        if "@" in term or "@" in tr:
            continue
        if len(term) > 80 or len(tr) > 120:
            continue
        key = term.lower()

        # words
        if key not in existing_r:
            vocab["words"].append({"r": term, "b": tr})
            existing_r.add(key)
            added_words += 1

        # phrases (короткие термины как часть категории "Компьютер ба Интернет")
        if len(term.split()) <= 3 and len(term) <= 30:
            pk = (it_topic_ru, key)
            if pk not in existing_phrases:
                vocab["phrases"].append({
                    "tr": it_topic_ru,
                    "tb": it_topic_bu,
                    "r": term,
                    "b": tr,
                })
                existing_phrases.add(pk)
                added_phrases += 1

        # English → Buryat словарь
        eng = extract_english(desc)
        if eng:
            ekey = eng.lower()
            if ekey not in en_bxr:
                en_bxr[ekey] = {"en": eng, "bxr": tr}

    print(f"Добавлено в words: {added_words}")
    print(f"Добавлено в phrases: {added_phrases}")
    print(f"English→Buryat словарь: {len(en_bxr)} записей")

    # Сохранение
    with open(VOCAB_PATH, "w", encoding="utf-8") as f:
        json.dump(vocab, f, ensure_ascii=False, indent=2)
    print(f"Сохранено: {VOCAB_PATH}")

    with open(DICT_OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(list(en_bxr.values()), f, ensure_ascii=False, indent=2)
    print(f"Сохранено: {DICT_OUT_PATH}")

    print(f"\nИтого: {len(vocab['words'])} words, {len(vocab['phrases'])} phrases")


if __name__ == "__main__":
    main()
