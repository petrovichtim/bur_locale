# Чек-лист полной локализации Linux

Что нужно для **полной** интеграции нового языка (`bua`) в Linux — на основе анализа KDE Plasma 6, GNOME, XFCE и других окружений.

Источники: [KDE Community Wiki — ISO Codes](https://community.kde.org/KDE_Core/ISO_Codes), [KDE TechBase — Localization](https://techbase.kde.org/Development/Tutorials/Localization), [ArchWiki — Locale](https://wiki.archlinux.org/title/Locale).

---

## Уровень 1. Минимум — система видит язык

### ✅ Системный locale
- `/usr/share/i18n/locales/bua_RU` — определение локали
- `/etc/locale.gen` — `bua_RU.UTF-8 UTF-8`
- `locale-gen` — генерация в `/usr/lib/locale/`

**Сделано.** Источник: `kde-bua/locale/bua_RU`.

### ✅ ISO codes
- Регистрация языка в `/usr/share/xml/iso-codes/iso_639_3.xml`

**Уже есть в системе.** `bua` — макроязык Buriat (ISO 639-2 и 639-3), `bxr` — Russia Buriat (ISO 639-3). Upstream (CLDR, glibc) использует `bua`.

---

## Уровень 2. KDE Plasma

### ✅ gettext-переводы (`.mo` файлы)
- `/usr/share/locale/bua/LC_MESSAGES/*.mo` для каждого компонента

**Сделано.** Покрытие: 542 строки (~12% от ~4 268 реальных msgid).

### ❌ Метаданные языка для KCM Locale — НЕ работает на Plasma 6
- `/usr/share/locale/bua/kf6_entry.desktop`

**Не работает на Plasma 6 из-за ограничения Qt!**

KCM Region & Language в Plasma 6 (модуль `kcm_regionandlang.so`) получает названия языков через **`QLocale::languageToString(loc.language())`**, а не из `.desktop` файлов.

**Проверка:**
```cpp
QLocale("bua").name()      // = "C"  ❌
QLocale("bua").language()  // = 1 = QLocale::C  ❌
```

В библиотеке `/usr/lib/libQt6Core.so.6` нет ни строки `Buryat`, ни кода `bua`. Список языков **жёстко прописан в исходниках Qt** (`qlocale_data_p.h`), и `bua` туда не включён.

**Побочный эффект:** если положить `kf6_entry.desktop` для bua, в списке Settings → Language появляется фантомный пункт «**C**» (потому что Qt возвращает C-locale для неизвестного `bua`).

### ✅ Обходной путь: ручная правка `plasma-localerc`

Plasma 6 читает `~/.config/plasma-localerc` напрямую, минуя KCM GUI. Если положить туда:
```ini
[Translations]
LANGUAGE=bua:ru:en
```
…переводы применятся при следующем входе в сессию.

**Это работает прямо сейчас** — не нужно ждать пока Qt добавит bua.

### ⏳ Долгосрочное решение: патч в Qt upstream
Чтобы bua появлялся в GUI Plasma, нужно:
1. Баг уже открыт: https://qt-project.atlassian.net/browse/QTBUG-153057. 7 декабря 2026 miikka.heikkinen поднял приоритет до P2: Important. Ждём ревью и реализации в upstream.
2. Включение `("Buriat", "bua")` в `util/locale_database/enumdata.py` (сейчас язык в списке пропущенных); текст запроса — в `upstream-contacts.md`
3. Дождаться нового релиза Qt + Plasma

Альтернатива — добавить в KDE собственный fallback на чтение `kf6_entry.desktop` если Qt вернул C-locale.

### ✅ Пересборка кеша
```bash
rm -rf ~/.cache/ksycoca6*
kbuildsycoca6
```

**Включено в install.sh.**

### ⚠️ Qt-переводы (`.qm`)
- `/usr/share/qt6/translations/qt_bua.qm`
- `/usr/share/qt6/translations/qtbase_bua.qm`
- `/usr/share/qt6/translations/qtdeclarative_bua.qm`

**Не сделано.** Нужен `lconvert` из пакета `qt6-tools` для конвертации `.po` → `.qm`. Без них **не-KDE Qt-приложения** (Telegram, qBittorrent, etc.) не получат бурятского.

```bash
# Установка инструмента:
sudo pacman -S qt6-tools   # Arch / Manjaro
sudo apt install qt6-tools-dev-tools   # Debian / Ubuntu

# Конвертация:
lconvert -i po/kde-bua-master.po -o qtbase_bua.ts
lrelease qtbase_bua.ts -qm qtbase_bua.qm
```

### ⚠️ KDoctools customization
- `/usr/share/kf6/kdoctools/customization/bua/` — для документации KDE

**Не сделано.** Простая копия `ru/` директории даст частичную поддержку.

---

## Уровень 3. GNOME

### ✅ gettext-переводы
- `/usr/share/locale/bua/LC_MESSAGES/*.mo`

**Сделано.**

### ⚠️ AccountsService
- `/var/lib/AccountsService/users/<user>` — `Language=bua_RU.UTF-8`

GNOME хранит выбор языка пользователя в AccountsService. Если язык не подхватывается из переменных, нужно отредактировать файл вручную. **LightDM/GDM** автоматически подхватывают язык отсюда.

### ⚠️ `gnome-desktop` library
- GNOME использует свою библиотеку `gnome-desktop` для отображения списка языков. Без записи в её базе — Buryat может не появиться в GUI.

### ⚠️ `language-selector-gnome` (Ubuntu)
- В Ubuntu/Ubuntu Budgie стандартный `gnome-control-center → Region` **не умеет** добавлять новые языки. Для этого ставят отдельный пакет `language-selector-gnome`.
- Без него — путь только через `/etc/default/locale` или переменные окружения.

### ⚠️ XKEYBOARD / Input Sources
- **Settings → Region → Input Sources → +** — добавление бурятской раскладки. Нужна готовая раскладка в XKB.

---

## Уровень 3a. Cinnamon (Linux Mint)

### ✅ gettext-переводы
Cinnamon использует **тот же** gettext + `.mo` файлы. Наши переводы работают.

### ⚠️ `mintlocale`
- Linux Mint имеет собственный инструмент управления языками — `mintlocale`.
- Чтобы добавить bua в список, нужны метаданные в `/usr/share/locale-langpack/` (Mint-стиль) или просто наличие сгенерированной локали `bua_RU.UTF-8`.

### ⚠️ Cinnamon апплеты
- Каждый апплет на рабочем столе/панели имеет свой `po/`-каталог.
- Эти переводы устанавливаются вместе с самим апплетом, а не системно.

### Перезапуск Cinnamon
- **Ctrl+Alt+Esc** — soft restart Cinnamon без выхода из сессии. Удобно для тестирования переводов.

---

## Уровень 3b. MATE

### ✅ gettext-переводы
MATE — это форк GNOME 2 на GTK, использует тот же стандартный gettext.

### ⚠️ Внешние переводы плохо подцепляются
**Известный баг**: `mate-control-center` показывает в Language Support не все локально установленные переводы — внутренние подцепляются хорошо, внешние (от других пакетов) могут оставаться на английском.

Решение: использовать `~/.dmrc` или `/etc/default/locale`, а не GUI.

### `~/.dmrc` (Display Manager Run Control)
```
[Desktop]
Session=mate
Language=bua_RU.UTF-8
```

---

## Уровень 3c. LXQt

### ❌ **Главное отличие: LXQt использует Qt Linguist, а не gettext**

LXQt-нативные компоненты (`lxqt-panel`, `pcmanfm-qt`, `qterminal`) используют формат **`.ts → .qm`** через Qt Linguist, а не `.po → .mo`.

Наши `.po` файлы для LXQt в `lxqt-bua/po/` **не сработают напрямую** для нативных LXQt-приложений. Нужно:

```bash
# Установить qt6-tools
sudo pacman -S qt6-tools           # Arch / Manjaro
sudo apt install qttools5-dev-tools   # Debian / Ubuntu

# Конвертация .po → .ts → .qm
lconvert lxqt-bua/po/lxqt-panel.po -o lxqt-panel_bua.ts
lrelease lxqt-panel_bua.ts -qm lxqt-panel_bua.qm

# Установка в систему
sudo cp lxqt-panel_bua.qm /usr/share/lxqt-panel/translations/
```

Платформа официального перевода LXQt: [translate.lxqt-project.org](https://translate.lxqt-project.org/).

### Что работает без конверсии
- Сторонние Qt-приложения (Telegram, qBittorrent) загружают `.qm` из `/usr/share/qt6/translations/`. Если положить туда наши `.qm` — будут работать.
- GTK-приложения внутри LXQt (если есть) — работают через стандартный gettext.

---

## Уровень 3d. Budgie

### ✅ Полное наследование от GNOME
Budgie построен на GNOME-стеке: использует gnome-desktop, gnome-settings-daemon, mutter (свой fork). Поэтому **всё что работает в GNOME — работает в Budgie**.

### ⚠️ Budgie Control Center
- `budgie-control-center` — форк `gnome-control-center` с собственными переводами.
- Свой репозиторий: [github.com/getsolus/budgie-translations](https://github.com/getsolus/budgie-translations).

### ⚠️ Ubuntu Budgie + language-selector-gnome
Ubuntu Budgie дополнительно поставляет `language-selector-gnome` для смены языка через GUI.

---

## Уровень 4. XFCE

### ✅ Чистый gettext
XFCE прозрачно использует системный gettext. Никаких дополнительных метаданных не нужно.

**Сделано.**

### ⚠️ xfce4-panel смотрит на `LC_MESSAGES`, не `LANGUAGE`!
**Важный нюанс:** xfce4-panel читает локаль из `LC_MESSAGES`, а не из переменной `LANGUAGE`. Поэтому установка только `export LANGUAGE=bua` для панели не сработает — нужно ещё:
```bash
export LC_MESSAGES=bua_RU.UTF-8
```

### Перезапуск компонентов
- Панель: `xfce4-panel -r`
- Полная перезагрузка XFCE: выход и вход

### `~/.config/xfce4/xinitrc`
XFCE читает этот файл при инициализации сессии — туда удобно класть `export LANG=...`.

---

## Уровень 5. Шрифты и ввод

### ✅ Шрифты с поддержкой `ү ө һ`
- Noto Sans, Noto Serif (Google)
- DejaVu Sans, Serif
- Liberation Sans, Serif

**Скорее всего, уже установлены.** Эти шрифты входят в дефолтную поставку большинства дистрибутивов.

```bash
sudo pacman -S noto-fonts          # Arch / Manjaro
sudo apt install fonts-noto-core   # Debian / Ubuntu
```

### ❌ Раскладка клавиатуры
- `/usr/share/X11/xkb/symbols/bur` — XKB-раскладка с буквами `ү ө һ`
- Регистрация в `/usr/share/X11/xkb/rules/evdev.xml`

**Не сделано.** Это тема отдельной статьи. Без раскладки пользователь не может набирать на бурятском без копипасты.

---

## Уровень 6. Системные пакеты

### ❌ AppStream metadata
- `/usr/share/metainfo/*.metainfo.xml` — для отображения переводов имён приложений в магазинах (Discover, GNOME Software, KDE App Store).
- Добавление `<name xml:lang="bua">...</name>` в metadata.

**Не сделано.** Нужно для каждого приложения отдельно.

### ❌ Desktop-файлы приложений
- `/usr/share/applications/*.desktop` — `Name[bua]=...`, `Comment[bua]=...`
- Бурятские названия программ в меню запуска.

**Не сделано.** Большая работа: ~500-1000 desktop-файлов на средней системе.

### ❌ Пакеты для дистрибутивов
- `PKGBUILD` для Arch / Manjaro
- `.deb` для Debian / Ubuntu
- `.rpm` для Fedora / openSUSE
- Flatpak / Snap

**Не сделано.** Сейчас установка — через `install.sh`. Упаковка позволила бы `pacman -S bua-locale` или `apt install language-pack-bua`.

---

## Уровень 7. Upstream

### ❌ Регистрация команды переводчиков
- **KDE l10n**: создать команду на https://l10n.kde.org/
- **GNOME**: создать Translation Team на https://l10n.gnome.org/
- **Translation Project**: для базовых GNU-утилит на https://translationproject.org/

**Не сделано.** После того как команда создана — все будущие переводы пойдут официальным путём, и язык появится во всех дистрибутивах автоматически.

### ❌ Расширение `iso-codes` на старых системах
- `/usr/share/iso-codes/iso_639_3/bua.po` — переводы названия языка на разные языки
- Pull request в проект iso-codes

**Не сделано.** На современных дистрибутивах не нужно (bua уже есть), но на старых может пригодиться.

---

## Уровень 8. Покрытие словаря

### ⚠️ Расширение vocabulary.json
- Текущее покрытие KDE: **542 / 4 268 строк (~12%)**
- Текущее покрытие словаря: **16 357 слов**, но большая часть — не UI-термины.

**Что нужно:** ручная работа переводчика. Просмотреть `/usr/share/locale/ru/LC_MESSAGES/*.mo`, найти непереведённые строки, добавить их в `vocabulary.json`.

Пример непокрытых строк из скриншота:
- «Точки входа» — нет в словаре
- «Изображения», «Видеофайлы», «Загрузки» — есть в Бурдике как тематические термины, но не как UI-строки
- «Последние файлы», «Последние расположения» — нет
- «Размер», «Тип», «Дата изменения» — для свойств файла

---

## Приоритеты

| Что | Срочность | Сложность | Кому делать |
|---|---|---|---|
| `kf6_entry.desktop` | Высокая | 5 мин | Сделано |
| Раскладка клавиатуры | Высокая | 1-2 часа | Системный администратор |
| Расширить vocabulary.json | Высокая | Дни-недели | Переводчик |
| Qt .qm файлы | Средняя | 1 час | Сделано (требует qt6-tools) |
| AppStream/desktop-файлы | Средняя | Дни | Скрипт + ручная сверка |
| Upstream KDE/GNOME команда | Низкая | Месяцы | Координатор проекта |
| Пакетирование | Низкая | 1-2 дня на дистр | Maintainer |

---

## Что делать прямо сейчас

```bash
cd "/home/user/Android/Projects/Бур линукс/для гита/kde-bua"
sudo ./install.sh

# Перелогиньтесь в Plasma, либо:
LANGUAGE=bua:ru:en dolphin &
```

Если хочется видеть Buryat в **GUI Параметров системы → Язык**:

```bash
# Убедитесь что kf6_entry.desktop установлен:
ls -la /usr/share/locale/bua/kf6_entry.desktop

# Пересоберите кеш KDE:
rm -rf ~/.cache/ksycoca6*
kbuildsycoca6

# Перезапустите Plasma:
# выход → вход, или Alt+F2 → r (на X11)
```

После этого в **System Settings → Region & Language → Language → Add languages** должен появиться **Buryat / Буряад хэлэн**.

---

## Глобальный SUPPORTED файл

`/usr/share/i18n/SUPPORTED` — это системный файл с перечислением **всех известных glibc локалей**. Можно добавить туда:
```
bua_RU.UTF-8 UTF-8
```

Это позволит установщикам дистрибутивов (например, Calamares, Anaconda) показывать бурятский в выборе языка при инсталляции.

**На существующих системах** ничего делать не нужно — наш `install.sh` добавляет локаль через `/etc/locale.gen`. Но **для распространения** в дистрибутивах патч в `SUPPORTED` пригодился бы.

---

## Источники

- [KDE Core/ISO Codes — KDE Community Wiki](https://community.kde.org/KDE_Core/ISO_Codes)
- [Tutorials/Change Plasma Language — KDE UserBase Wiki](https://userbase.kde.org/Tutorials/Change_Plasma_Language)
- [KDE System Administration/Caches — KSycoca](https://userbase.kde.org/KDE_System_Administration/Caches)
- [Locale — ArchWiki](https://wiki.archlinux.org/title/Locale)
- [Glibc locale files — Translate House](http://docs.translatehouse.org/projects/localization-guide/en/latest/guide/locales/glibc.html)
- [GNOME — Localization Guide](http://docs.translatehouse.org/projects/localization-guide/en/latest/guide/gnome_desktop.html)
- [Linux Mint Translation Guide](https://linuxmint-translation-guide.readthedocs.io/en/latest/l10n.html)
- [LXQt Translation Wiki](https://github.com/lxqt/lxqt/wiki/Translation)
- [Qt Localization](https://doc.qt.io/qt-6/localization.html)
- [How to Change UI Language in Xfce — Baeldung](https://www.baeldung.com/linux/xfce-change-ui-language)
- [Budgie Desktop Translations — getsolus](https://github.com/getsolus/budgie-translations)
