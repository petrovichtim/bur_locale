# Скрипты воспроизведения

Эти скрипты позволяют перегенерировать весь проект из исходных данных.

## Требования

```bash
pip install openpyxl
```

## Скрипты

### `merge_glossary.py`

Объединяет Microsoft IT Glossary (бурятский) в `data/vocabulary.json` и создаёт `data/en_bxr_dict.json`.

**Использование:**
```bash
python3 merge_glossary.py [путь_к_glossary.xlsx]
```

Если путь не указан, ищет `IT-Glossary_En_Rus_Mn_Bur.xlsx` в корне репозитория.

**Что делает:**
- Берёт все одобренные переводы из колонки `Translation` (где `TranslationApproved=True`).
- Добавляет уникальные пары `(русское, бурятское)` в `vocabulary.json` → `words`.
- Добавляет короткие термины (1–3 слова) в категорию `«Компьютер и интернет»` → `phrases`.
- Извлекает английские термины из колонки `Description` и создаёт `en_bxr_dict.json` для генерации `.po`.

**Файл MS Glossary не распространяется в этом репозитории.** Его нужно получить отдельно — например, на Microsoft Language Portal.

---

### `generate_po.py`

Генерирует `.po`-файлы для KDE, GNOME и XFCE из `data/en_bxr_dict.json`.

**Использование:**
```bash
python3 generate_po.py
```

**Что делает:**
- Объединяет ручной набор UI-терминов (≈120 пар из Microsoft Buryat Style Guide) с автоматически извлечёнными парами из глоссария.
- Для каждого компонента KDE/GNOME/XFCE создаёт `.po` со списком актуальных строк.
- Создаёт мастер-файл `<de>-bxr-master.po` со всеми 2 600+ парами — для подстановки через `msgmerge` в реальные KDE/GNOME `.pot` шаблоны.

Все ручные UI-термины захардкожены в самом скрипте (словарь `UI_TERMS`).
Чтобы добавить новые — отредактируйте этот словарь.

---

## Полный цикл

```bash
# 1. Положить IT-Glossary_En_Rus_Mn_Bur.xlsx в корень репо
# 2. Обновить словарь:
python3 scripts/merge_glossary.py

# 3. Перегенерировать все .po:
python3 scripts/generate_po.py

# 4. Скомпилировать .po → .mo и установить:
sudo ./kde-bxr/install.sh    # или gnome-bxr / xfce-bxr
```

---

## Расширение

Если хотите добавить ещё одно DE (например, Cinnamon, MATE, LXQt):

1. Создайте папку `cinnamon-bxr/` со структурой `po/`, `locale/`.
2. В `generate_po.py` добавьте словарь `CINNAMON_COMPONENTS = {…}`.
3. В функции `main()` добавьте кортеж `("cinnamon-bxr", CINNAMON_COMPONENTS)`.
4. Запустите скрипт.
