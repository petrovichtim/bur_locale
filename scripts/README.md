# Скрипты воспроизведения

Эти скрипты позволяют перегенерировать весь проект из исходных данных.

## Требования

```bash
pip install openpyxl
```

## Скрипты

### `merge_glossary.py`

Объединяет Microsoft IT Glossary (бурятский) в `data/vocabulary.json` и создаёт `data/en_bua_dict.json`.

**Использование:**
```bash
python3 merge_glossary.py [путь_к_glossary.xlsx]
```

Если путь не указан, ищет `IT-Glossary_En_Rus_Mn_Bur.xlsx` в корне репозитория.

**Что делает:**
- Берёт все одобренные переводы из колонки `Translation` (где `TranslationApproved=True`).
- Добавляет уникальные пары `(русское, бурятское)` в `vocabulary.json` → `words`.
- Добавляет короткие термины (1–3 слова) в категорию `«Компьютер и интернет»` → `phrases`.
- Извлекает английские термины из колонки `Description` и создаёт `en_bua_dict.json` для генерации `.po`.

**Файл MS Glossary не распространяется в этом репозитории.** Его нужно получить отдельно — например, на Microsoft Language Portal.

---

### `generate_po.py`

Генерирует `.po`-файлы для KDE, GNOME и XFCE из `data/en_bua_dict.json`.

**Использование:**
```bash
python3 generate_po.py
```

**Что делает:**
- Объединяет ручной набор UI-терминов (≈120 пар из Microsoft Buryat Style Guide) с автоматически извлечёнными парами из глоссария.
- Для каждого компонента KDE/GNOME/XFCE создаёт `.po` со списком актуальных строк.
- Создаёт мастер-файл `<de>-bua-master.po` со всеми 2 600+ парами — для подстановки через `msgmerge` в реальные KDE/GNOME `.pot` шаблоны.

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
sudo ./kde-bua/install.sh    # или gnome-bua / xfce-bua
```

---

## Расширение

Если хотите добавить ещё одно DE (например, Cinnamon, MATE, LXQt):

1. Создайте папку `cinnamon-bua/` со структурой `po/`, `locale/`.
2. В `generate_po.py` добавьте словарь `CINNAMON_COMPONENTS = {…}`.
3. В функции `main()` добавьте кортеж `("cinnamon-bua", CINNAMON_COMPONENTS)`.
4. Запустите скрипт.

---

### `fix_po.py`

Техническая нормализация переводов перед отправкой в upstream. Запускать после любой перегенерации `.po` и после `translators/merge_results.py`.

```bash
pip install polib
python3 fix_po.py            # исправить
python3 fix_po.py --check    # только отчёт
```

**Что делает:**
- заменяет буквы-двойники (греческие `γ θ`, латинские `h y` и др.) внутри бурятских слов на `ү ө һ` — в `.po` и в словарях;
- возвращает акселераторы (`&` для KDE, `_` для GTK), потерянные при переводе;
- переносит из оригинала концевые `…`, `...`, `:` и перевод строки;
- выставляет в заголовках `Language: bua` и `Plural-Forms: nplurals=1; plural=0;`;
- печатает строки, где не совпадают плейсхолдеры.
