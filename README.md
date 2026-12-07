# Бурятская локализация Linux

[![Language: bua](https://img.shields.io/badge/language-bua-blue)](https://iso639-3.sil.org/code/bua)
[![License: MIT + CC-BY-SA](https://img.shields.io/badge/license-MIT_%2B_CC--BY--SA-green)](LICENSE)
[![Сайт: android-tools.ru](https://img.shields.io/badge/site-android--tools.ru-orange)](https://android-tools.ru)

Полноценный комплект локализации рабочих окружений Linux на бурятский язык (`bua`).

> **Код языка.** С декабря 2026 года проект использует `bua` (макроязык «Buriat», ISO 639-2/639-3) вместо `bxr` («Russia Buriat»): именно под этим кодом бурятский заведён в Unicode CLDR и в таблице языков glibc, а `bxr` в CLDR — алиас `bua`. Установщики сами убирают старую установку `bxr`.
>
> **Куда и что писать, чтобы язык попал в дистрибутивы** — в [`docs/upstream-contacts.md`](docs/upstream-contacts.md).

Покрывает **7 окружений**: KDE Plasma, GNOME, XFCE, Cinnamon, MATE, LXQt и Budgie. Включает системный locale `bua_RU.UTF-8`, переводы основных компонентов (файловый менеджер, панель, параметры, терминал и т.д.) и инструкции по установке.

Базируется на словаре [Бурдик](https://android-tools.ru/app/) (16 357 слов + 2 990 фраз), IT-глоссарии Microsoft (2 626 одобренных терминов) и официальном Microsoft Buryat Style Guide.

**Сайт проекта:** [android-tools.ru](https://android-tools.ru)
**Репозиторий:** https://gitverse.ru/petrovichtim/bur_locale

---

## Клонирование

```bash
git clone https://gitverse.ru/petrovichtim/bur_locale.git
cd bur_locale
```

---

## Содержимое репозитория

```
.
├── data/                          ← словари (исходные данные)
│   ├── vocabulary.json            ← основной словарь Бурдик (16 357 слов)
│   └── en_bua_dict.json           ← English → Buryat словарь (2 467 IT-терминов)
│
├── locale/bua_RU                  ← локаль в формате glibc (для отправки в upstream)
│
├── kde-bua/                       ← локализация для KDE Plasma
│   ├── locale/bua_RU              ← определение системного locale
│   ├── po/                        ← 11 файлов перевода (.po)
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
│   └── ui-installation-guide.md        ← подробная инструкция по UI (со скриншотами шагов)
│
├── README.md                      ← этот файл
├── CONTRIBUTING.md                ← как помочь проекту
├── LICENSE                        ← лицензия
└── .gitignore
```

---

## Быстрый старт

Выбрать своё окружение и запустить установщик:

### KDE Plasma

```bash
cd kde-bua
sudo ./install.sh
```

### GNOME

```bash
cd gnome-bua
sudo ./install.sh
```

### XFCE

```bash
cd xfce-bua
sudo ./install.sh
```

### Cinnamon (Linux Mint)

```bash
cd cinnamon-bua
sudo ./install.sh
```

### MATE

```bash
cd mate-bua
sudo ./install.sh
```

### LXQt (Lubuntu)

```bash
cd lxqt-bua
sudo ./install.sh
```

### Budgie (Solus, Ubuntu Budgie)

```bash
cd budgie-bua
sudo ./install.sh
```

Каждый `install.sh` делает три вещи:

1. Регистрирует системный locale `bua_RU.UTF-8` (`/usr/share/i18n/locales/bua_RU` → `locale-gen`).
2. Компилирует все `.po` в `.mo` и кладёт их в `/usr/share/locale/bua/LC_MESSAGES/`.
3. Создаёт `/usr/share/locale/bua/entry.desktop` для отображения языка в настройках.

Подробные инструкции по активации и откату — в `README.md` каждой папки.

---

## Что покрыто

### KDE Plasma (11 компонентов)
`plasma-desktop`, `kwin`, `kdelibs4`, `dolphin`, `konsole`, `systemsettings`, `kio`, `kscreenlocker`, `powerdevil`, `kglobalaccel` + мастер-словарь на 2 588 пар.

### GNOME (11 компонентов)
`gnome-shell`, `nautilus`, `gnome-control-center`, `gnome-terminal`, `mutter`, `gnome-session`, `gedit`, `gtk30`, `gtk40`, `glib20` + мастер-словарь.

### XFCE (11 компонентов)
`xfce4-panel`, `xfwm4`, `thunar`, `xfce4-settings`, `xfce4-terminal`, `xfce4-session`, `xfce4-appfinder`, `xfce4-power-manager`, `mousepad`, `xfdesktop` + мастер-словарь.

### Cinnamon (9 компонентов)
`cinnamon`, `nemo`, `cinnamon-control-center`, `cinnamon-settings-daemon`, `cinnamon-session`, `cinnamon-screensaver`, `muffin`, `xed` + мастер-словарь. Используется в Linux Mint.

### MATE (11 компонентов)
`mate-panel`, `marco`, `caja`, `mate-control-center`, `mate-terminal`, `mate-session-manager`, `mate-screensaver`, `mate-power-manager`, `pluma`, `mate-desktop` + мастер-словарь. Классический GNOME 2.

### LXQt (11 компонентов)
`lxqt-panel`, `lxqt-config`, `pcmanfm-qt`, `qterminal`, `lxqt-session`, `lxqt-runner`, `lxqt-powermanagement`, `lxqt-notificationd`, `lxqt-openssh-askpass`, `lxqt-policykit` + мастер-словарь. Lubuntu.

### Budgie (7 компонентов)
`budgie-desktop`, `budgie-control-center`, `budgie-screensaver`, `raven`, `budgie-mutter`, `gnome-terminal` + мастер-словарь. Solus, Ubuntu Budgie.

### Системный locale
- `LC_TIME` — названия дней недели и месяцев по Unicode CLDR (`нима`, `дабаа`, …; `нэгэдүгээр һара`, …)
- `LC_MESSAGES` — `yesstr`/`nostr` на бурятском (`тиимэ` / `үгы`)
- `LC_ADDRESS` — название языка `буряад`, код `bua`
- Остальные категории — наследуются от `ru_RU`

---

## Принципы перевода

Соблюдаются правила **Microsoft Buryat Style Guide**:

| Тип элемента | Правило | Пример |
|---|---|---|
| Меню, вкладки | существительное в именительном падеже | `Файл`, `Заһалга`, `Үзүүлгэ` |
| Кнопки-действия | глагол в инфинитиве | `Хадагалха`, `Хайшалха` |
| Кнопка «OK» | кириллицей | `ОК`, не `OK` |
| Дни недели, месяцы | со строчной буквы | `пүрэб үдэр` |
| Аббревиатуры (рус.) | без изменений | `ООН`, `США` |
| Технические (англ.) | без перевода + дескриптор | `DNS-нэрэ`, `IP-хаяг` |

---

## Воспроизведение

Если у вас есть оригинальные файлы Microsoft (`IT-Glossary_En_Rus_Mn_Bur.xlsx` и `bur-bur-StyleGuide.docx`), вы можете перегенерировать всё с нуля:

```bash
# 1. Положить исходники Microsoft рядом со скриптами
# 2. Запустить:
cd scripts
python3 merge_glossary.py        # обновит ../data/vocabulary.json
python3 generate_po.py           # перегенерирует все .po файлы
```

Скрипты подробно прокомментированы. См. `scripts/README.md`.

---

## Активация языка после установки

> Полная пошаговая инструкция с UI-навигацией для каждого окружения — в [`docs/ui-installation-guide.md`](docs/ui-installation-guide.md). Ниже — краткая версия.

### KDE Plasma
**Параметры системы → Региональные параметры → Язык** → добавить «Buryat / Буряад хэлэн».

Или в `~/.config/plasma-localerc`:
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
- **Microsoft Buryat Style Guide** — правила перевода UI на бурятский
- **Microsoft IT Glossary (Buryat)** — 2 626 одобренных IT-терминов
- **iso-codes** — стандартная база языков (`bua` и `bxr` уже зарегистрированы)
- **Unicode CLDR 49** — названия дней и месяцев, форматы дат в локали `bua_RU`

### Авторство переводов Microsoft Glossary

Переводы бурятских IT-терминов в Microsoft Glossary выполнены:

- **Тагарова Татьяна Бороевна** — перевод
- **Шаракшинова Елена Константиновна** — проверка и редактура

Огромная благодарность за многолетний труд по созданию IT-терминологии на бурятском языке.

Файлы Microsoft в репозитории **не распространяются** (вопрос лицензирования). Извлечённые из них пары переводов (`data/en_bua_dict.json`) являются производным результатом обработки.

---

## Статья

Подробный разбор того, как устроена локализация Linux и как сделана эта локализация — в `docs/article-linux-localization.md`.

Опубликована на [android-tools.ru](https://android-tools.ru).

---

## Что осталось сделать

- [ ] Полные `.pot` шаблоны от upstream-проектов KDE/GNOME (через `msgmerge`)
- [ ] Раскладка клавиатуры с буквами `ү ө һ`
- [ ] Отправить локаль `bua_RU` в glibc и дорастить данные `bua` в CLDR
- [ ] Запросить включение Buriat в Qt (`QLocale`)
- [ ] Регистрация команды переводчиков на l10n.kde.org и l10n.gnome.org
- [ ] Расширение словаря современными IT-терминами (kubernetes, container, webhook…)
- [ ] Бурятский язык для Android и iOS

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
- **Репозиторий:** https://gitverse.ru/petrovichtim/bur_locale
- **Email:** help.atools@gmail.com
