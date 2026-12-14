# Бурятская локализация Linux

[![Language: bua](https://img.shields.io/badge/language-bua-blue)](https://iso639-3.sil.org/code/bua)
[![License: MIT + CC-BY-SA](https://img.shields.io/badge/license-MIT_%2B_CC--BY--SA-green)](LICENSE)
[![Сайт: android-tools.ru](https://img.shields.io/badge/site-android--tools.ru-orange)](https://android-tools.ru)

Полноценный комплект локализации рабочих окружений Linux на бурятский язык (`bua`).

> **Код языка.** С декабря 2026 года проект использует `bua` (макроязык «Buriat», ISO 639-2/639-3) вместо `bxr` («Russia Buriat»): именно под этим кодом бурятский заведён в Unicode CLDR и в таблице языков glibc, а `bxr` в CLDR — алиас `bua`. Установщики сами убирают старую установку `bxr`.
>
> **Куда и что писать, чтобы язык попал в дистрибутивы** — в [`docs/upstream-contacts.md`](docs/upstream-contacts.md).

Покрывает **8 окружений**: KDE Plasma, GNOME, Xfce, Cinnamon, MATE, LXQt, Budgie и **Noctalia Shell**. **COSMIC**, **Pantheon** и Wayland-утилиты записаны в планы. Включает системный locale `bua_RU.UTF-8`, переводы основных компонентов (файловый менеджер, панель, параметры, терминал и т.д.) и инструкции по установке.

Основа перевода — словарь [Бурдик](https://android-tools.ru/app/) (16 357 слов + 2 990 фраз) и [`GLOSSARY.md`](GLOSSARY.md): **348 терминов** интерфейса, одобренных носителем бурятского языка (блоки 1–14 — 13 декабря 2026, блоки 15–19 — 14 декабря 2026). Что уже вычитано и что осталось — в [`PROGRESS.md`](PROGRESS.md).

IT-глоссарий Microsoft сохранён как историческая справка: 2 467 пар в [`data/ms-glossary/`](data/ms-glossary/), портал [microsoft.com/Language](https://www.microsoft.com/Language/).

---

## Дорожная карта

На 13 декабря 2026, Linux и Android.

Порядок такой: сначала базовая локаль, затем шрифты, спецсимволы и раскладка, регистрация языка в тулкитах и системе, переводы рабочих столов и только потом пакеты.  
Каждый этап опирается на предыдущий: без кода и локали нечего регистрировать и переводить, без шрифтов и раскладки буквы `ө`, `ү`, `һ` не видны и не набираются, без регистрации в тулките перевод не появляется в интерфейсе.

### Этап 1 — Базовая локаль

| № | Шаг | Зачем | Статус |
|---|---|---|---|
| 1 | Код языка `bua` в ISO 639-2/639-3 и `iso-codes` (Linux + Android) | Единый код, по которому системы распознают язык | ✅ есть (`bxr` — алиас `bua` в CLDR). [ISO 639-3 `bua`](https://iso639-3.sil.org/code/bua) |
| 2 | Данные языка в Unicode CLDR (`bua`, `bua_RU`) (Linux + Android) | Источник названий дней, месяцев, форматов дат и языка для ICU, Qt и Android | ✅ есть с CLDR 48 (уровень Basic). ⏳ Заявка на аккаунт Survey Tool отправлена 7 декабря, ответа пока нет. [Survey Tool](https://st.unicode.org) |
| 3 | ICU, берёт данные из CLDR (Android + Linux/Qt) | Android и Qt получают форматы и названия именно через ICU/CLDR | ⏳ зависит от уровня данных CLDR |
| 4 | Локаль glibc `bua_RU` (Linux) | Без неё система не знает язык: форматы, `locale-gen`, выбор языка в установщиках | ✅ принята 12 декабря, войдёт в glibc 2.45 (`week 7;19971130;4`). [Баг 35122](https://sourceware.org/bugzilla/show_bug.cgi?id=35122), [коммит 8c860cb](https://sourceware.org/git/gitweb.cgi?p=glibc.git;h=8c860cb2ac88aa9328d4c4969c5846d0c0a04510) |

### Этап 2 — Шрифты, спецсимволы `ө`, `ү`, `һ` и раскладка

| № | Шаг | Зачем | Статус |
|---|---|---|---|
| 5 | Шрифты с бурятскими буквами `ө`, `ү`, `һ` (Linux + Android) | Без поддержки глифов спецсимволы отображаются квадратами | ✅ Noto, DejaVu, Liberation покрывают символы |
| 6 | Раскладка клавиатуры `ru(bua)` в `xkeyboard-config` (Linux) | Набор `ө`, `ү`, `һ` штатной раскладкой (AltGr на `о`, `у`, `х`) | ⏳ MR подан, CI пройден 8 декабря, ждёт ревью. [MR !940](https://gitlab.freedesktop.org/xkeyboard-config/xkeyboard-config/-/merge_requests/940) Пока MR ждёт ревью, раскладку можно поставить вручную: файл [`xkb/symbols/bua`](xkb/symbols/bua); проверено в niri и Noctalia ([инструкция](docs/LANGUAGE_SWITCH.md#бурятская-раскладка-клавиатуры)). |
| 7 | Бурятская клавиатура в Gboard / Android (Android) | Ввод бурятских спецсимволов на телефоне | ✅ есть «Бурятский (Россия)» в Gboard 18.8 (`ү`, `ө`, `һ` долгим нажатием на `у`, `о`, `х`). На `х` сейчас выдаётся латинская `h` вместо `һ` |

### Этап 3 — Регистрация языка в тулкитах и системе

| № | Шаг | Зачем | Статус |
|---|---|---|---|
| 8 | Поддержка `bua` в Qt `QLocale` (Linux: KDE, LXQt) | Иначе `QLocale("bua")` возвращает `C`, и бурятский не появляется в списке языков Plasma 6 | ⏳ [QTBUG-153057](https://qt-project.atlassian.net/browse/QTBUG-153057) открыт, приоритет P2: Important (7 декабря его поднял miikka.heikkinen). Ждём ревью и реализации в upstream. Локальный обход — `~/.config/plasma-localerc` |
| 9 | GTK / gettext, `.mo` в `/usr/share/locale/bua` (Linux: GNOME, Xfce, MATE, Cinnamon, Budgie) | Через gettext приложения подгружают переведённые строки интерфейса | ✅ локально ставится через `install.sh`. ⏳ В upstream GNOME команды пока нет. [GNOME #645](https://gitlab.gnome.org/Teams/Translation/Coordination/-/work_items/645) |
| 10 | Регистрация языка в Android / AOSP (Android) | Чтобы бурятский можно было выбрать в «Настройки → Язык» | ⏳ заявка Assigned (P3/S3), передана команде продукта и разработки, заблокирована задачей `594640858`. [594492429](https://issuetracker.google.com/issues/594492429) |

### Этап 4 — Перевод рабочих столов и приложений

| № | Шаг | Зачем | Статус |
|---|---|---|---|
| 11 | Xfce (Linux) | Самый быстрый путь к рабочему бурятскому столу: чистый gettext, не зависит от Qt | ⏳ доступ переводчика в Transifex получен 10 декабря. В репозитории готовы 7 реальных шаблонов (266 / 3 369 строк). Дальше — запросить `bua` в 2–3 проектах (`thunar`, `xfce4-panel`, `xfce4-settings`). [Команда bua](https://app.transifex.com/xfce/teams/16840/bua/) |
| 12 | KDE Plasma 6 (Linux) | Перевод основного рабочего стола и приложений (Dolphin, Konsole, KWin, System Settings) | ⏳ 2 052 строки библиотек KF6 и 9 реальных upstream-шаблонов Plasma 6 (817 / 3 124 строк, `kde-bua/pot/`). Письмо в `kde-i18n-doc` ещё не отправлено. Выбор языка в настройках ждёт Qt. [l10n-templates](https://invent.kde.org/localization/l10n-templates) |
| 13 | GNOME (Linux) | Покрытие второго крупного рабочего стола | ⏳ заявка открыта, ответа нет. MR пока не подать из-за лимита форков на новом аккаунте. [#645](https://gitlab.gnome.org/Teams/Translation/Coordination/-/work_items/645) |
| 14 | LXQt (Linux) | Лёгкое окружение (Lubuntu) | ⏳ 8 PR открыты, ждут поддержки `bua` в Qt. Weblate новые языки добавить не может. [lxqt-runner#356](https://github.com/lxqt/lxqt-runner/pull/356) |
| 15 | Noctalia Shell (niri, Linux) | Оболочка для композитора niri (CachyOS): панель, центр управления, лаунчер и блокировка | 🟡 3 401 / 3 401 (100 %), [1 797 — черновик, ждут вычитки носителем](noctalia-bua/NEW_STRINGS_FOR_REVIEW.md) |
| 16 | Cinnamon и MATE (Linux) | Cinnamon — рабочий стол Linux Mint; MATE — классический стол, термины близки к Xfce и GNOME | 📋 в планах (главные следующие кандидаты): базовые каталоги cinnamon-bua/ и mate-bua/ уже в репозитории; Cinnamon — через Launchpad, MATE — через Transifex |
| 17 | COSMIC и остальные окружения (Linux) | Покрытие Pop!_OS и панелей для Hyprland и Sway | 📋 в планах: COSMIC (Rust / Fluent .ftl на GitHub), а также нишевые Budgie, Pantheon, Deepin DDE и Wayland-утилиты для Hyprland/Sway (Waybar, Rofi/Wofi, SwayNC) |

### Этап 5 — Упаковка и дистрибутивы

| № | Шаг | Зачем | Статус |
|---|---|---|---|
| 18 | Пакеты для дистрибутивов и метаданные (AppStream, `.desktop`) (Linux) | Чтобы язык устанавливался из репозиториев и пункты меню отображались на бурятском | ❌ не начато |

---

## Скриншоты интерфейсов

[Xfce 4.20](#xfce-420-и-thunar) · [KDE Plasma 6](#kde-plasma-6-и-dolphin) · [Noctalia Shell](#noctalia-shell-niri) · [GNOME](#gnome)

Проверенные снимки рабочего стола на бурятском (`bua`).

**Как переключить язык на бурятский:** пошаговая инструкция со скриншотами для новичков — [`docs/LANGUAGE_SWITCH.md`](docs/LANGUAGE_SWITCH.md).

### Xfce 4.20 и Thunar

Панель, боковая панель и окно Thunar.

![Xfce 4.20: панель и Thunar](docs/screenshots/xfce-desktop-thunar.png)

Меню `Заһалга` с одобренными терминами: `Бусааха`, `Дабтаха`, `Хайшалха`, `Хуулбарилха`, `Оруулха`, `Усадхаха`, `Дабхарлаха`, `Нэрэ һэлгэхэ`.

![Thunar: меню «Заһалга»](docs/screenshots/xfce-thunar-menu.png)

### Mousepad

Текстовый редактор с бурятским меню и корректным отображением букв `Һ`, `ү`, `ө`.

![Mousepad: бурятский текст и меню](docs/screenshots/xfce-mousepad.png)

### KDE Plasma 6 и Dolphin

Боковая панель: `Байрлалнууд`, `Гэр`, `Ажалай шэрээ`, `Документнууд`, `Татагдаһан`, `Хүгжэм`, `Зурагууд`, `Видео`, `Араг`, `Һүлжээн`, `Һаяын`.

![Dolphin: боковая панель](docs/screenshots/kde-dolphin.png)

Меню: `Байгуулха`, `Шүүхэ…`, `Шэнэ Сонхо`, `Шэнэ хабшуулга`, `Илгалга`.

![Dolphin: меню](docs/screenshots/kde-dolphin-menu.png)

### Konsole

Панель вкладок (`Шэнэ хабшуулга`, `Хубааха сонхо`) и вывод `date` по-бурятски.

![Konsole: вкладки и вывод date](docs/screenshots/kde-konsole.png)

### Noctalia Shell (niri)

Центр управления: `Нюур`, ночной свет `Һүниин гэрэл`, «не беспокоить» `Бү һаад хэ`, баланс `Тэнсүүтэй`.

![Noctalia: центр управления](docs/screenshots/noctalia-control-center.png)

Лаунчер: вкладки `Һаяын`, `Бүгэдэ`, `Ангилалнууд`.

![Noctalia: лаунчер](docs/screenshots/noctalia-launcher.png)

Настройки `Тохиргоо`: раздел `Харагдаса`, пункты `Дэбисхэр зураг` и `Тусхай боломжонууд`.

![Noctalia: настройки](docs/screenshots/noctalia-settings.png)

### GNOME

Nautilus (`Файлнууд`): боковая панель `Гэр`, `Ажалай шэрээ`, `Документнууд`, `Татагдаһан`, `Хүгжэм`, `Зурагууд`, `Видео`.

![Nautilus: Файлнууд](docs/screenshots/gnome-nautilus.png)

Меню приложения: `Шэнэ сонхо`, `Бусааха`, `Дабтаха`, `Туһаламжа`.

![Nautilus: меню](docs/screenshots/gnome-nautilus-menu.png)

Контекстное меню: `Нээхэ`, `Хайшалха`, `Хуулбарилха`, `Нэрэ һэлгэхэ…`.

![Nautilus: контекстное меню](docs/screenshots/gnome-nautilus-context.png)

GNOME Text Editor: бурятский текст с буквами `Һ`, `ү`, `ө`.

![GNOME Text Editor: буквы Һ, ү, ө](docs/screenshots/gnome-editor.png)

GNOME Calendar: месяцы и дни недели из локали `bua_RU` — `арбан хоёрдугаар һара`, `ДА МИ ҺА ПҮ БА БИ НИ`, кнопка `Мүнөөдэр`.

![GNOME Calendar: месяцы и дни bua_RU](docs/screenshots/gnome-calendar.png)

---

## Клонирование

```bash
git clone https://github.com/petrovichtim/bur_locale.git
cd bur_locale
```

---

## Содержимое репозитория

```
.
├── data/                          ← словари (исходные данные)
│   ├── vocabulary.json            ← основной словарь Бурдик (16 357 слов)
│   ├── en_bua_dict.json           ← English → Buryat, 2 467 пар (для скриптов)
│   └── ms-glossary/               ← те же пары по буквам: a.json … z.json, other.json, index.json
│
├── locale/bua_RU                  ← локаль glibc (принята в 2.45, week как в ru_RU)
│
├── kde-bua/                       ← локализация для KDE Plasma
│   ├── locale/bua_RU              ← определение системного locale
│   ├── po/                        ← 17 файлов перевода (.po)
│   ├── compile.sh                 ← .po → .mo
│   ├── install.sh                 ← полная установка
│   └── README.md
│
├── gnome-bua/                     ← локализация для GNOME
│   ├── locale/bua_RU
│   ├── po/                        ← 11 файлов
│   ├── compile.sh
│   ├── install.sh
│   └── README.md
│
├── xfce-bua/                      ← локализация для XFCE
│   ├── locale/bua_RU
│   ├── po/                        ← 11 файлов
│   ├── compile.sh
│   ├── install.sh
│   └── README.md
│
├── cinnamon-bua/                  ← локализация для Cinnamon (Linux Mint)
│   ├── locale/bua_RU
│   ├── po/                        ← 9 файлов
│   ├── compile.sh, install.sh, README.md
│
├── mate-bua/                      ← локализация для MATE
│   ├── locale/bua_RU
│   ├── po/                        ← 11 файлов
│   ├── compile.sh, install.sh, README.md
│
├── lxqt-bua/                      ← локализация для LXQt (Lubuntu)
│   ├── locale/bua_RU
│   ├── po/                        ← 11 файлов
│   ├── compile.sh, install.sh, README.md
│
├── budgie-bua/                    ← локализация для Budgie (Solus, Ubuntu Budgie)
│   ├── locale/bua_RU
│   ├── po/                        ← 7 файлов
│   ├── compile.sh, install.sh, README.md
│
├── scripts/                       ← скрипты воспроизведения
│   ├── merge_glossary.py          ← объединить glossary в vocabulary.json
│   ├── generate_po.py             ← сгенерировать .po для всех DE
│   ├── fix_po.py                  ← техническая нормализация .po и словарей
│   └── README.md
│
├── docs/
│   ├── upstream-contacts.md            ← куда и что писать в upstream (контакты, тексты заявок)
│   ├── article-linux-localization.md   ← статья «Локализация Linux на бурятский»
│   ├── ui-installation-guide.md        ← подробная инструкция по UI (со скриншотами шагов)
│   └── screenshots/                    ← снимки Xfce, KDE, Noctalia и GNOME на бурятском
│
├── noctalia-bua/                  ← перевод оболочки Noctalia (niri, CachyOS): bua.json + скрипты
│
├── GLOSSARY.md                    ← 348 терминов UI, одобренных носителем
├── PROGRESS.md                    ← прогресс вычитки и что осталось
├── README.md                      ← этот файл
├── CONTRIBUTING.md                ← как помочь проекту
├── LICENSE                        ← лицензия
└── .gitignore
```

---

## Быстрый старт

Для семи окружений на gettext — один установщик. Каталог берётся из таблицы:

```bash
cd <каталог>
sudo ./install.sh
```

| Каталог | Окружение |
|---|---|
| `kde-bua` | KDE Plasma |
| `gnome-bua` | GNOME |
| `xfce-bua` | Xfce |
| `cinnamon-bua` | Cinnamon (Linux Mint) |
| `mate-bua` | MATE |
| `lxqt-bua` | LXQt (Lubuntu) |
| `budgie-bua` | Budgie (Solus, Ubuntu Budgie) |

Каждый `install.sh` делает три вещи:

1. Регистрирует системный locale `bua_RU.UTF-8` (`/usr/share/i18n/locales/bua_RU` → `locale-gen`).
2. Компилирует все `.po` в `.mo` и кладёт их в `/usr/share/locale/bua/LC_MESSAGES/`.
3. Создаёт `/usr/share/locale/bua/entry.desktop` для отображения языка в настройках.

Подробные инструкции по активации и откату — в `README.md` каждой папки.

### Noctalia Shell

Оболочка niri ставится своим скриптом, не через `install.sh`:

```bash
cd noctalia-bua
bash install-noctalia-bua.sh
./noctalia-lang.sh bua
```

Подробности — в разделе [Noctalia Shell (niri / CachyOS)](#noctalia-shell-niri--cachyos).

---

## Что покрыто

### KDE Plasma

Библиотеки KF6, 2 052 строки: `kio6`, `kxmlgui6`, `ki18n6`, `kcoreaddons6_qt`, `kio._desktop_`, `kio._json_`, `kde6_xml_mimetypes`.

Видимый интерфейс Plasma 6 тоже на шаблонах [l10n-templates](https://invent.kde.org/localization/l10n-templates) (`trunk6`): Dolphin, Konsole, KWin, System Settings, PowerDevil, блокировка экрана, оболочка рабочего стола, меню приложений и `kioclient`. Файлы `.pot` лежат в `kde-bua/pot/`. Из 3 124 строк переведено 817; неточные совпадения помечены `fuzzy` и в `.mo` не попадают.

Мастер-словарь: `kde-bua-master.po`.

### GNOME (11 компонентов)
`gnome-shell`, `nautilus`, `gnome-control-center`, `gnome-terminal`, `mutter`, `gnome-session`, `gedit`, `gtk30`, `gtk40`, `glib20` + мастер-словарь.

### XFCE (11 компонентов)
`xfce4-panel`, `xfwm4`, `thunar`, `xfce4-settings`, `xfce4-terminal`, `xfce4-session`, `xfce4-appfinder`, `xfce4-power-manager`, `mousepad`, `xfdesktop` + мастер-словарь.

Семь основных компонентов (`thunar`, `xfce4-panel`, `xfce4-settings`, `xfwm4`, `xfdesktop`, `xfce4-session`, `mousepad`) выровнены по upstream-каталогам, `.pot` лежат в `xfce-bua/pot/`. В репозиториях Xfce нет готовых `.pot`: каждый `msgid` взят из `po/en_GB.po` ветки master. Из 3 369 строк переведено 266.

### Cinnamon (9 компонентов)
`cinnamon`, `nemo`, `cinnamon-control-center`, `cinnamon-settings-daemon`, `cinnamon-session`, `cinnamon-screensaver`, `muffin`, `xed` + мастер-словарь. Используется в Linux Mint.

### MATE (11 компонентов)
`mate-panel`, `marco`, `caja`, `mate-control-center`, `mate-terminal`, `mate-session-manager`, `mate-screensaver`, `mate-power-manager`, `pluma`, `mate-desktop` + мастер-словарь. Классический GNOME 2.

### LXQt (11 компонентов)
`lxqt-panel`, `lxqt-config`, `pcmanfm-qt`, `qterminal`, `lxqt-session`, `lxqt-runner`, `lxqt-powermanagement`, `lxqt-notificationd`, `lxqt-openssh-askpass`, `lxqt-policykit` + мастер-словарь. Lubuntu.

В upstream открыты 8 PR, например [lxqt-runner#356](https://github.com/lxqt/lxqt-runner/pull/356). Они ждут, пока Qt заведёт язык ([QTBUG-153057](https://qt-project.atlassian.net/browse/QTBUG-153057)). Сервер Weblate новые языки добавить не может, поэтому переводы идут прямыми PR.

### Budgie (7 компонентов)
`budgie-desktop`, `budgie-control-center`, `budgie-screensaver`, `raven`, `budgie-mutter`, `gnome-terminal` + мастер-словарь. Solus, Ubuntu Budgie.

### Системный locale
- `LC_TIME` — названия дней недели и месяцев по Unicode CLDR (`нима`, `дабаа`, …; `нэгэдүгээр һара`, …)
- `LC_MESSAGES` — `yesstr`/`nostr` на бурятском (`тиимэ` / `үгы`)
- `LC_ADDRESS` — название языка `буряад`, код `bua`
- Остальные категории — наследуются от `ru_RU`

---

## Принципы перевода

Короткие подписи кнопок, меню и панели берутся из [`GLOSSARY.md`](GLOSSARY.md) (348 терминов, одобренных носителем: блоки 1–14 — 13 декабря 2026, блоки 15–19 — 14 декабря 2026). Общие слова и фразы — из словаря [Бурдик](https://android-tools.ru/app/).

| Тип элемента | Правило | Пример |
|---|---|---|
| Меню, вкладки | существительное в именительном падеже | `Файл`, `Заһалга`, `Үзүүлгэ` |
| Кнопки-действия | глагол в инфинитиве | `Хадагалха`, `Хайшалха` |
| Кнопка «OK» | кириллицей | `ОК` |
| Дни недели, месяцы | со строчной буквы | `пүрэб үдэр`, `окт` |
| Формы числа | одна форма gettext | `Plural-Forms: nplurals=1; plural=0;` |
| Омонимы | перевод по смыслу строки | `Clear`: `Сэбэрлэхэ` (интерфейс), `Сэлмэг` (погода) |
| Аббревиатуры (рус.) | без изменений | `ООН`, `США` |
| Технические (англ.) | без перевода + дескриптор | `DNS-нэрэ`, `IP-хаяг` |

---

## Воспроизведение

Скрипты в [`scripts/`](scripts/README.md) собирают `.po` из [`data/en_bua_dict.json`](data/en_bua_dict.json):

```bash
cd scripts
python3 generate_po.py
```

`merge_glossary.py` заново наполняет `vocabulary.json` и `en_bua_dict.json`, если рядом лежат исходники Microsoft (`IT-Glossary_En_Rus_Mn_Bur.xlsx`). Буквенные файлы [`data/ms-glossary/`](data/ms-glossary/) — та же выгрузка для чтения; скрипты их не читают. Подробности — в `scripts/README.md` и `data/README.md`.

---

## Noctalia Shell (niri / CachyOS)

Оболочка [Noctalia](https://noctalia.dev) 5.x (панель, центр управления, лаунчер, экран блокировки, уведомления) тоже переведена на бурятский: каталог `noctalia-bua/bua.json`.

- **Покрытие:** 3 401 из 3 401 строки на бурятском (100 %): панель, центр управления, лаунчер, экран блокировки, уведомления, OSD, питание и сеанс, календарь, погода, обои, буфер обмена, виджеты и всё окно настроек (2 400 из 2 400 строк), включая описания. Русских подстановок из `ru.json` больше нет.
- **Статус:** термины повседневного интерфейса выровнены по [`GLOSSARY.md`](GLOSSARY.md) (348 терминов) и проверены на живых скриншотах. 1 797 строк, добавленных 14 декабря 2026 (описания настроек, подсказки, команды, виджеты), — черновик, ждут вычитки носителем: [`noctalia-bua/NEW_STRINGS_FOR_REVIEW.md`](noctalia-bua/NEW_STRINGS_FOR_REVIEW.md). Плейсхолдеры (`{name}`, `{count}`, `\n`) проверены скриптом: 0 расхождений.
- **Установка** (Arch / CachyOS, нужен `sudo`):

```bash
cd noctalia-bua
bash install-noctalia-bua.sh   # кладёт bua.json в /usr/share/noctalia/assets/translations/
./noctalia-lang.sh bua         # [shell] lang = "bua" в ~/.config/noctalia/config.toml
```

  `noctalia-lang.sh` принимает `bua`, `ru`, `en` или `auto` (выбор по локали). При локали `bua_RU.UTF-8` язык выбирается автоматически. Если язык не сменился сразу, перезапустите Noctalia или войдите в сеанс заново.
- **Ограничение:** список языков в окне настроек Noctalia вшит в программу, поэтому «Буряад» появится там только после принятия перевода в upstream. На загрузку перевода это не влияет.
- Подробности, статистика и пересборка: [`noctalia-bua/README.md`](noctalia-bua/README.md).

---

## Активация языка после установки

> Полная пошаговая инструкция с UI-навигацией для каждого окружения — в [`docs/ui-installation-guide.md`](docs/ui-installation-guide.md). Ниже — краткая версия.

### KDE Plasma
Список языков в KCM Plasma 6 заработает, когда Qt закроет [QTBUG-153057](https://qt-project.atlassian.net/browse/QTBUG-153057). До этого язык задаётся в `~/.config/plasma-localerc`:

```ini
[Translations]
LANGUAGE=bua:ru:en
```

### GNOME
```bash
sudo localectl set-locale LANG=bua_RU.UTF-8
```
Или в `~/.profile`:
```bash
export LANGUAGE=bua:ru:en
```

### XFCE
В `~/.xprofile`:
```bash
export LANG=bua_RU.UTF-8
export LANGUAGE=bua:ru:en
```
Затем выйти и зайти заново. Для применения без выхода: `xfce4-panel -r`.

---

## Источники

- **Бурдик** — словарь бурятского языка для Android: https://android-tools.ru/app/
- **[`GLOSSARY.md`](GLOSSARY.md)** — 348 терминов интерфейса, одобренных носителем бурятского языка (блоки 1–14 — 13 декабря 2026, блоки 15–19 — 14 декабря 2026)
- **iso-codes** — стандартная база языков (`bua` и `bxr` уже зарегистрированы)
- **Unicode CLDR 49** — названия дней и месяцев, форматы дат в локали `bua_RU`

### IT-глоссарий Microsoft

Историческая справка по IT-терминам. Короткие подписи интерфейса сверены с [`GLOSSARY.md`](GLOSSARY.md). В репозитории 2 467 пар English → Buryat: [`data/ms-glossary/`](data/ms-glossary/) и [`data/en_bua_dict.json`](data/en_bua_dict.json). Портал: https://www.microsoft.com/Language/

Переводы выполнены:

- **Тагарова Татьяна Бороевна** — перевод
- **Шаракшинова Елена Константиновна** — проверка и редактура

Спасибо за этот труд. Файлы Microsoft в репозитории не распространяются.

---

## Статья

Подробный разбор того, как устроена локализация Linux и как сделана эта локализация, лежит в репозитории: [`docs/article-linux-localization.md`](docs/article-linux-localization.md).

---

## Ближайшие шаги

На 13 декабря 2026. Статусы заявок — в [дорожной карте](#дорожная-карта). Что вычитывать — в [`PROGRESS.md`](PROGRESS.md).

1. **Фидбэк носителей** по 14 скриншотам Xfce, KDE Plasma, Noctalia Shell и GNOME в разделе [«Скриншоты интерфейсов»](#скриншоты-интерфейсов).
2. **Отправить переводы в upstream:** Xfce (Transifex), KDE Plasma (`kde-i18n-doc`), GNOME. Куда писать — [`docs/upstream-contacts.md`](docs/upstream-contacts.md).
3. **Вычитать оставшиеся строки** — описания настроек Noctalia, нечёткие строки KDE и Xfce, новые блоки глоссария. Список — в [`PROGRESS.md`](PROGRESS.md).
4. **Следующие окружения:** **Cinnamon** (аудитория Linux Mint, Launchpad), **MATE** (Transifex), **LXQt** (после поддержки `bua` в Qt `QLocale`), **COSMIC** (PR на GitHub, Fluent `.ftl`). Ниже по приоритету — Budgie, Pantheon и Wayland-утилиты (Waybar, Rofi/Wofi, SwayNC).

---

## Как помочь

См. [CONTRIBUTING.md](CONTRIBUTING.md). Любой вклад приветствуется: новые переводы, исправления, тестирование на разных дистрибутивах, упаковка в `.deb`/`.rpm`/`PKGBUILD`.

---

## Лицензия

- **Код и скрипты** — [MIT](LICENSE)
- **Переводы и словари** — [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

Подробности — в `LICENSE`.

---

## Контакты

- **Сайт проекта:** [android-tools.ru](https://android-tools.ru)
- **Бурдик (Android-словарь):** [android-tools.ru/app](https://android-tools.ru/app/)
- **Репозиторий:** https://github.com/petrovichtim/bur_locale
- **Email:** help.atools@gmail.com
