# Бурятская локализация KDE

Локализация окружения KDE Plasma на бурятский язык (`bxr`) на основе:
- Microsoft IT Glossary (бурятский) — 2626 одобренных терминов
- Microsoft Buryat Style Guide — правила перевода UI
- vocabulary.json — 16 357 слов + 2 990 фраз

---

## Состав

```
kde-bxr/
├── locale/
│   └── bxr_RU                 ← определение системного locale
├── po/
│   ├── kde-bxr-master.po      ← мастер-файл (2588 строк EN→БУР)
│   ├── kdelibs4.po
│   ├── dolphin.po             ← файловый менеджер
│   ├── kwin.po                ← оконный менеджер
│   ├── plasma-desktop.po      ← рабочий стол
│   ├── systemsettings.po      ← параметры системы
│   ├── konsole.po             ← терминал
│   ├── kio.po                 ← сетевые операции
│   ├── kscreenlocker.po       ← блокировка экрана
│   ├── powerdevil.po          ← питание
│   └── kglobalaccel.po        ← горячие клавиши
├── en_bxr_dict.json           ← English → Buryat словарь (2467 IT-терминов)
├── compile.sh                 ← .po → .mo
├── install.sh                 ← полная установка
└── README.md
```

---

## Установка (один скрипт)

```bash
cd kde-bxr
sudo ./install.sh
```

Скрипт делает три вещи:
1. Регистрирует locale `bxr_RU.UTF-8` в системе
2. Компилирует `.po` → `.mo` и кладёт их в `/usr/share/locale/bxr/LC_MESSAGES/`
3. Регистрирует язык в KDE (`/usr/share/locale/bxr/entry.desktop`)

---

## Установка пошагово (если хочется контроля)

### 1. Системный locale

```bash
sudo cp locale/bxr_RU /usr/share/i18n/locales/bxr_RU
echo "bxr_RU.UTF-8 UTF-8" | sudo tee -a /etc/locale.gen
sudo locale-gen

# Проверка
locale -a | grep bxr
# bxr_RU.utf8
```

### 2. Компиляция переводов

```bash
sudo ./compile.sh
```

Файлы появятся в `/usr/share/locale/bxr/LC_MESSAGES/`:
```
dolphin.mo
kdelibs4.mo
kwin.mo
plasma-desktop.mo
...
kde-bxr-master.mo
```

### 3. Регистрация в KDE

```bash
sudo mkdir -p /usr/share/locale/bxr
sudo tee /usr/share/locale/bxr/entry.desktop <<EOF
[KCM Locale]
Name=Buryat
Name[bxr]=Буряад хэлэн
Name[ru]=Бурятский
Language=bxr
Country=RU
EOF
```

---

## Активация бурятского

### Способ 1 — через GUI

**Параметры системы** → **Региональные параметры** → **Язык** → добавить «Buryat / Буряад хэлэн».

### Способ 2 — переменные окружения

Тест в одной сессии:
```bash
export LANG=bxr_RU.UTF-8
export LANGUAGE=bxr:ru:en
LANGUAGE=bxr dolphin
```

Навсегда (для текущего пользователя) — в `~/.config/plasma-localerc`:
```ini
[Formats]
LANG=bxr_RU.UTF-8

[Translations]
LANGUAGE=bxr:ru:en
```

После — перелогиниться.

---

## Тестирование

```bash
# Открыть Dolphin с бурятским
LANGUAGE=bxr dolphin

# Проверить меню «Файл», «Заһалга», «Үзүүлгэ»…
```

Если строки не переведены — gettext откатится на следующий язык в `LANGUAGE` (`ru`, потом `en`).

---

## Откат

```bash
sudo rm -rf /usr/share/locale/bxr
sudo rm /usr/share/i18n/locales/bxr_RU
sudo sed -i '/^bxr_RU.UTF-8/d' /etc/locale.gen
sudo locale-gen
```

---

## Расширение словаря

Источник всех переводов — `vocabulary.json` в родительской папке (16 357 слов).
Чтобы добавить новые термины:

1. Дописать пары в `vocabulary.json` (в массив `words` или `phrases`)
2. Перезапустить генератор:
   ```bash
   cd ..  # к Бур линукс/
   python3 generate_kde_files.py   # переписывает .po
   sudo kde-bxr/compile.sh
   ```

---

## Что покрыто

- ~120 ручных UI-терминов из Microsoft Buryat Style Guide (Save → Хадагалха и т.д.)
- ~2467 IT-терминов из Microsoft Glossary (выровнено по правилам стайлгайда)
- 10 базовых компонентов KDE Plasma

## Что НЕ покрыто (нужны дополнительные данные)

- Множественные формы (`Plural-Forms`) — сейчас используется упрощённая формула `n != 1`
- Контекстные строки KDE (`msgctxt`) — без точного `.pot` шаблона из исходников KDE некоторые строки не сматчатся
- Help-тексты длиннее одной строки

Для полного покрытия нужно скачать актуальные `.pot` шаблоны KDE с
https://websvn.kde.org/trunk/l10n-kf6/templates/ и пропустить их через
`msgmerge` с нашим `kde-bxr-master.po`.

---

## Коды языка

| Стандарт | Код |
|---|---|
| ISO 639-3 | `bxr` |
| ISO 639-2 | `bua` |
| BCP 47 | `bxr-RU` |
| Locale | `bxr_RU.UTF-8` |
