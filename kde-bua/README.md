# Бурятская локализация KDE

Локализация окружения KDE Plasma на бурятский язык (`bua`) на основе:
- Microsoft IT Glossary (бурятский) — 2626 одобренных терминов
- Microsoft Buryat Style Guide — правила перевода UI
- vocabulary.json — 16 357 слов + 2 990 фраз

---

## Состав

```
kde-bua/
├── locale/
│   └── bua_RU                 ← определение системного locale
├── pot/                       ← upstream .pot Plasma 6 (trunk6)
├── po/
│   ├── kde-bua-master.po      ← мастер-файл
│   ├── kio6.po                ← upstream: файловые операции
│   ├── kxmlgui6.po            ← upstream: меню и панели
│   ├── ki18n6.po              ← upstream: строки KI18n
│   ├── kcoreaddons6_qt.po     ← upstream: KCoreAddons
│   ├── kio._desktop_.po
│   ├── kio._json_.po
│   ├── kioclient.po
│   ├── kde6_xml_mimetypes.po
│   ├── dolphin.po             ← upstream-шаблон Plasma 6
│   ├── konsole.po
│   ├── kwin.po
│   ├── systemsettings.po
│   ├── powerdevil.po
│   ├── kscreenlocker.po
│   ├── plasma_shell_org.kde.plasma.desktop.po
│   └── plasma_applet_org.kde.plasma.kicker.po
├── en_bua_dict.json           ← English → Buryat словарь (2467 IT-терминов)
├── compile.sh                 ← .po → .mo
├── install.sh                 ← полная установка
└── README.md
```

---

## Установка (один скрипт)

```bash
cd kde-bua
sudo ./install.sh
```

Скрипт делает три вещи:
1. Регистрирует locale `bua_RU.UTF-8` в системе
2. Компилирует `.po` → `.mo` и кладёт их в `/usr/share/locale/bua/LC_MESSAGES/`
3. Регистрирует язык в KDE (`/usr/share/locale/bua/entry.desktop`)

---

## Установка пошагово (если хочется контроля)

### 1. Системный locale

```bash
sudo cp locale/bua_RU /usr/share/i18n/locales/bua_RU
echo "bua_RU.UTF-8 UTF-8" | sudo tee -a /etc/locale.gen
sudo locale-gen

# Проверка
locale -a | grep bua
# bua_RU.utf8
```

### 2. Компиляция переводов

```bash
sudo ./compile.sh
```

Файлы появятся в `/usr/share/locale/bua/LC_MESSAGES/`:
```
dolphin.mo
kio6.mo
kwin.mo
konsole.mo
...
kde-bua-master.mo
```

### 3. Регистрация в KDE

```bash
sudo mkdir -p /usr/share/locale/bua
sudo tee /usr/share/locale/bua/entry.desktop <<EOF
[KCM Locale]
Name=Buryat
Name[bua]=Буряад хэлэн
Name[ru]=Бурятский
Language=bua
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
export LANG=bua_RU.UTF-8
export LANGUAGE=bua:ru:en
LANGUAGE=bua dolphin
```

Навсегда (для текущего пользователя) — в `~/.config/plasma-localerc`:
```ini
[Formats]
LANG=bua_RU.UTF-8

[Translations]
LANGUAGE=bua:ru:en
```

После — перелогиниться.

---

## Тестирование

```bash
# Открыть Dolphin с бурятским
LANGUAGE=bua dolphin

# Проверить меню «Файл», «Заһалга», «Үзүүлгэ»…
```

Если строки не переведены — gettext откатится на следующий язык в `LANGUAGE` (`ru`, потом `en`).

---

## Откат

```bash
sudo rm -rf /usr/share/locale/bua
sudo rm /usr/share/i18n/locales/bua_RU
sudo sed -i '/^bua_RU.UTF-8/d' /etc/locale.gen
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
   sudo kde-bua/compile.sh
   ```

---

## Что покрыто

- ~120 ручных UI-терминов из Microsoft Buryat Style Guide (Save → Хадагалха и т.д.)
- ~2467 IT-терминов из Microsoft Glossary (выровнено по правилам стайлгайда)
- 10 базовых компонентов KDE Plasma

## Что НЕ покрыто (нужны дополнительные данные)

- Большая часть строк видимых приложений ещё без перевода. Неточные совпадения помечены `fuzzy` и в `.mo` не компилируются.
- В KDE много отдельных каталогов (настройки KWin, апплеты панели и т.д.) сверх девяти видимых модулей в `kde-bua/pot/`.

Видимые модули уже слиты с шаблонами `trunk6` из
https://invent.kde.org/localization/l10n-templates (`kde-bua/pot/`).
Заголовок этих файлов: `Plural-Forms: nplurals=2; plural=(n != 1);`.

---

## Коды языка

| Стандарт | Код |
|---|---|
| ISO 639-3 | `bua` |
| ISO 639-2 | `bua` |
| BCP 47 | `bua-RU` |
| Locale | `bua_RU.UTF-8` |
