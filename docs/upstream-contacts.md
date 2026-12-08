# Куда и что писать, чтобы бурятский язык попал в Linux

Контакты проверены 7 декабря 2026 года по официальным страницам проектов.
Всё пишется по-английски. Тексты заявок ниже — черновики: перед отправкой
подставьте ссылки на созданные баги. Координатор — Vladimir Timofeev,
burdic.lite@gmail.com.

> **Репозиторий проекта с 2026-12-07 — https://github.com/petrovichtim/bur_locale.** GitVerse без входа отвечает «Доступно после входа» (429), поэтому рецензентам он недоступен. Ссылка заменена в описаниях всех восьми PR в LXQt; в заявке GNOME #645 и в баге glibc 35122 новый адрес дан комментарием. Старый адрес GitVerse остался в первой версии патча glibc (в заголовке локали), в письме в xfce-i18n и в форме CLDR; репозиторий на GitVerse не удалять, пока заявки не приняты.

## Статус заявок

| Дата | Проект | Что сделано | Состояние |
|---|---|---|---|
| 2026-12-07 | glibc | баг [35122](https://sourceware.org/bugzilla/show_bug.cgi?id=35122) «New locale: bua_RU (Buriat, Russian Federation)», локаль во вложении 17352 | подан; патч отправлен в libc-alpha 2026-12-07: [письмо в архиве](https://sourceware.org/pipermail/libc-alpha/2026-December/182782.html); ждём рецензии (ответы придут на burdic.lite@gmail.com) |
| 2026-12-07 | Qt | баг [QTBUG-153057](https://bugreports.qt.io/browse/QTBUG-153057) «Add Buriat (bua) to QLocale::Language» | подан; 2026-12-07 разобран сотрудником Qt, приоритет P2: Important |
| 2026-12-07 | CLDR | форма «Request a CLDR Survey Tool Account» отправлена координатором | ждём ответа на burdic.lite@gmail.com |
| 2026-12-07 | GNOME | заявка [#645](https://gitlab.gnome.org/Teams/Translation/Coordination/-/work_items/645) «New language/team request: Buriat (bua)» | подана; метку «Language teams» ставят координаторы. 2026-12-07 переведён модуль Decibels (60 из 60 строк, `upstream/gnome/decibels-bua.po`) и приложен комментарием к заявке. Merge request подать не удалось: новому аккаунту GNOME GitLab запрещены форки («Limit reached»), в комментарии попросили поднять лимит |
| 2026-12-07 | Xfce | письмо «New language: Buriat (bua)» в рассылку xfce-i18n@xfce.org | первое письмо отклонено (не подписчик); адрес подписан на рассылку, письмо отправлено повторно 2026-12-07 22:40. 2026-12-08 ответил Andre Miranda: язык достаточно запросить в Transifex, либо он пришлёт приглашение; в ответ отправлен логин Transifex `petrovichtim`, ждём приглашения |
| 2026-12-07 | LXQt | просьба добавить язык отправлена через форму translate.lxqt-project.org/contact/ | ответ 2026-12-07 (standreas): добавить язык в их Weblate сейчас некому (нужно обновлять сервер). Единственный путь — прямые PR в репозитории LXQt с файлами `*.ts` и `*.yaml`; Qt Linguist язык тоже пока не знает (зависит от QTBUG-153057). 2026-12-07 открыты PR «Add Buriat (bua) translation» с аккаунта GitHub `petrovichtim` (355 строк, файлы — `upstream/lxqt/`): [liblxqt#399](https://github.com/lxqt/liblxqt/pull/399), [lxqt-about#308](https://github.com/lxqt/lxqt-about/pull/308), [lxqt-notificationd#473](https://github.com/lxqt/lxqt-notificationd/pull/473), [lxqt-openssh-askpass#118](https://github.com/lxqt/lxqt-openssh-askpass/pull/118), [lxqt-policykit#177](https://github.com/lxqt/lxqt-policykit/pull/177), [lxqt-powermanagement#505](https://github.com/lxqt/lxqt-powermanagement/pull/505), [lxqt-runner#356](https://github.com/lxqt/lxqt-runner/pull/356), [lxqt-session#661](https://github.com/lxqt/lxqt-session/pull/661). Не переведены: lxqt-panel, lxqt-config, pcmanfm-qt, qterminal. 2026-12-08 stefonarch в lxqt-runner#356 сослался на [правила LXQt об LLM](https://lxqt-project.org/wiki/Contributing-code.html#usage-of-llms); ответили там же: терминология — из глоссария Microsoft и словаря Бурдик (люди), фразы собраны из неё с машинной помощью, вычитка профессиональными переводчиками — после выхода первых переводов, исправления придут обновлениями; ждём его решения |
| 2026-12-07 | xkeyboard-config | подготовлен патч `upstream/xkeyboard-config/0001-symbols-ru-add-Buriat-layout.patch`: раскладка `ru(bua)` — русская + ү, ө, һ через AltGr на клавишах у, о, х (как в якутской); проверена `xkbcli compile-keymap` | подан 2026-12-08: аккаунт `burdic.lite` на gitlab.freedesktop.org одобрен по заявке [freedesktop#4772](https://gitlab.freedesktop.org/freedesktop/freedesktop/-/issues/4772), форк `burdic.lite/xkeyboard-config`, ветка `add-buriat-layout`, запрос на слияние [!940](https://gitlab.freedesktop.org/xkeyboard-config/xkeyboard-config/-/merge_requests/940). В описании честно сказано, что официального стандарта бурятской раскладки не найдено — рецензенты могут спросить подтверждение от носителей. CI в форке не запускается (раннеры закрыты для новых аккаунтов), проверено локально `xmllint` и `xkbcli` Образец раскладки — клавиатура «Бурятский (Россия)» в Gboard 18.8 (проверено 2026-12-08 на Pixel 3a): русская ЙЦУКЕН, ү, ө, һ — долгим нажатием на у, о, х, то есть те же клавиши, что в патче; комментарий со ссылкой на Gboard и на алфавит из 36 букв (Microsoft Buryat Style Guide) добавлен в !940. На клавише «х» Gboard даёт латинскую `h` вместо `һ` (U+04BB) — в нашей раскладке буква кириллическая. |
| 2026-12-08 | Android | заявка [594492429](https://issuetracker.google.com/issues/594492429) «Feature request: add Buriat (bua) to Android system languages» в Android Public Tracker > Framework; там же вопрос о программах поддержки бурятского, эвенкийского, крымскотатарского и монгольского | подана; 2026-12-08 Google взял заявку в работу: статус Assigned, назначен сотрудник, комментарий №3 — передано продуктовой и инженерной команде, появилась внутренняя связанная задача (blocked by 594640858). Ждём ответа команды. Гранты Google: в условиях найденных программ (Google.org AI for the Global Goals 2022, Google Academic Research Awards) организации из России исключены |

## Патч для glibc

Готовый патч: [`upstream/glibc/0001-localedata-add-bua_RU-locale.patch`](../upstream/glibc/0001-localedata-add-bua_RU-locale.patch)
— новый файл `localedata/locales/bua_RU` и строка `bua_RU/UTF-8` в
`localedata/SUPPORTED`, собран на `master` sourceware от 2026-12-07, подписан
`Signed-off-by`, ссылается на баг 35122.

Отправлять только через `git send-email` (веб-почта переносит длинные строки и
портит патч):

```bash
git send-email --to=libc-alpha@sourceware.org --smtp-server=smtp.gmail.com --smtp-server-port=587 --smtp-encryption=tls --smtp-user=burdic.lite@gmail.com upstream/glibc/0001-localedata-add-bua_RU-locale.patch
```

Пароль — пароль приложения Google (https://myaccount.google.com/apppasswords),
обычный пароль Gmail не подойдёт. После отправки патч появится на
https://patchwork.sourceware.org/project/glibc/list/ .

При изменении `locale/bua_RU` патч нужно пересобрать.

## Код языка: `bua`, а не `bxr`

| Где | Код |
|---|---|
| Unicode CLDR (с версии 48) | `bua`, `bua_RU`; `bxr` — алиас `bua` |
| glibc (`locale/iso-639.def`) | `bua` → локаль `bua_RU` |
| Launchpad, Hosted Weblate (iso-codes) | `bua` |
| LibreOffice Weblate, Mozilla Pontoon | `bxr` (исторически) |

`bua` — макроязык «Buriat» (ISO 639-2 и 639-3), `bxr` — «Russia Buriat»
(только ISO 639-3). Проект переведён на `bua`.

## Порядок

Идти нужно снизу вверх: KDE и установщик Debian не заведут язык, пока локали
нет в glibc, а Qt и Firefox берут данные из CLDR.

| № | Проект | Что получаем | Зависит от |
|---|---|---|---|
| 1 | Unicode CLDR | данные языка для Qt, ICU, Firefox, Android | — |
| 2 | glibc | системная локаль `bua_RU.UTF-8` во всех дистрибутивах | — |
| 3 | Qt | язык виден в настройках KDE Plasma и LXQt | 1 |
| 4 | xkeyboard-config | раскладка с `ү ө һ` | — |
| 5 | KDE | переводы Plasma и приложений | 2 |
| 6 | GNOME | переводы GNOME и GTK | желательно 2 |
| 7 | Xfce, LXQt, MATE, Budgie, Cinnamon | переводы окружений | желательно 2 |
| 8 | Debian, Fedora, openSUSE, ALT | установщик и пакеты | 2 |

Шаги 1, 2 и 4 можно начинать одновременно.

---

## 1. Unicode CLDR

- **Состояние:** `bua` есть, уровень Basic 100 %, Moderate около 9 %. Нет
  сокращённых названий месяцев и дней, правил множественного числа, сортировки.
- **Аккаунт Survey Tool:** форма https://www.unicode.org/reporting.html
  (тип обращения — CLDR / Survey Tool account), сам инструмент — https://st.unicode.org
- **Тикеты** (множественное число, сортировка, всё вне Survey Tool):
  https://unicode-org.atlassian.net/projects/CLDR/
- **Рассылка:** cldr-users@unicode.org
- **Процедура:** https://cldr.unicode.org/requesting_changes
- **Сроки:** окно подачи обычно открывается раз в год, во втором квартале.
  Дата для CLDR 50 не опубликована.

Текст запроса аккаунта:

> Subject: Survey Tool account request for Buriat (bua)
>
> Hello,
>
> I coordinate a community project that localizes Linux desktop environments
> into Buriat (bua, Cyrillic script, Russia). CLDR 49 has Buriat at the Basic
> level. We would like to bring it to Moderate and then Modern coverage:
> abbreviated month and day names, plural rules, collation, more display names.
>
> Could you create a Survey Tool vetter account for the Buriat locale?
> Name: Vladimir Timofeev, e-mail: burdic.lite@gmail.com.
>
> Project: https://github.com/petrovichtim/bur_locale
>
> Thank you.

## 2. glibc — локаль `bua_RU`

- **Состояние:** локали нет, запросов в Bugzilla не было. Файл готов:
  [`locale/bua_RU`](../locale/bua_RU), собирается `localedef` без предупреждений.
- **Баг:** https://sourceware.org/bugzilla — product `glibc`, component
  `localedata`. Аккаунт выдают по письму на admin-requests@sourceware.org.
- **Патч:** `git send-email --to=libc-alpha@sourceware.org`, в коммите строка
  `Signed-off-by:` (DCO). В патче два изменения: новый файл
  `localedata/locales/bua_RU` и строка `bua_RU.UTF-8/UTF-8 \` в
  `localedata/SUPPORTED`.
- **Обсуждение локалей:** libc-locales@sourceware.org; вопросы — libc-help@sourceware.org
- **Мейнтейнеры localedata:** Mike Fabian, Rafał Lużyński
  (https://sourceware.org/glibc/wiki/MAINTAINERS; писать через рассылку).
- **Правила:** https://sourceware.org/glibc/wiki/Locales,
  https://sourceware.org/glibc/wiki/Contribution%20checklist
- **Образец:** баг 11947 «New locale for Meadow Mari language».

Текст бага:

> Summary: New locale: bua_RU (Buriat, Russian Federation)
>
> Please add a locale for the Buriat language (ISO 639-2/639-3 "bua",
> Cyrillic script) as used in the Russian Federation. Buriat is a state
> language of the Republic of Buryatia.
> "bua" is already present in locale/iso-639.def.
>
> The attached locale source compiles with localedef without warnings.
> Data sources:
> - Unicode CLDR 49 common/main/bua.xml: day and month names, date patterns,
>   names of the language and the territory;
> - Microsoft Buryat Style Guide: first day of week, number and currency
>   formats, abbreviated month names (CLDR has none yet), alphabet.
> LC_CTYPE, LC_NUMERIC, LC_MONETARY, LC_PAPER, LC_TELEPHONE, LC_MEASUREMENT
> and LC_NAME are copied from ru_RU. The Buriat alphabet order (Ө after О,
> Ү after У, Һ after Х) is already the default in iso14651_t1.
>
> I will send the patch to libc-alpha with a reference to this bug.

## 3. Qt — язык в `QLocale`

- **Состояние:** в `util/locale_database/enumdata.py` строка `("Buriat", "bua")`
  стоит в списке «известен, но пропущен: слишком мало подтверждённых данных».
  Поэтому Plasma не показывает язык в списке, а `QLocale("bua")` даёт `C`.
- **Баг:** https://bugreports.qt.io — проект QTBUG, компонент
  «Core: Locales (i18n)». Ответственный — Edward Welbourne.
- **Патч (по желанию):** Gerrit, https://codereview.qt-project.org
- **Когда писать:** сразу; довод сильнее после шага 1.

Текст бага:

> Summary: Add Buriat (bua) to QLocale::Language
>
> Buriat (bua) is listed in util/locale_database/enumdata.py among languages
> "known, but omitted because too little that isn't draft=unconfirmed".
> In CLDR 48 and 49 common/main/bua.xml is at Basic coverage (100 % Core and
> Basic) and contains no draft="unconfirmed" items.
>
> Without the enum value QLocale("bua") resolves to the C locale, so KDE
> Plasma and LXQt cannot offer the language in their settings even when
> translations are installed.
>
> Please enable Buriat in the next CLDR data update.

## 4. xkeyboard-config — раскладка

- **Состояние:** бурятской раскладки нет. Буквы `ү ө һ` сейчас дают
  калмыцкая `ru(xal)` и якутская `ru(sah)`. Раскладку ещё надо подготовить:
  носители должны выбрать расположение трёх букв.
- **Куда:** merge request в
  https://gitlab.freedesktop.org/xkeyboard-config/xkeyboard-config
  (вариант в `symbols/ru`, запись в `rules/base.xml`, описание «Buriat»,
  короткое — `bua`). Правила — в `CONTRIBUTING.md` репозитория.
- **Вопросы:** issues того же репозитория.
- **Риск:** спросят число пользователей; малые языки иногда отправляют в
  `base.extras.xml`.

## 5. KDE

- **Условие:** локаль в glibc (шаг 2). Свежий пример — заявка команды
  Hunsrickisch в октябре 2026 ждала именно этого.
- **Что перевести:** `kcoreaddons`, `kio`, `ki18n`, `kxmlgui` — как можно
  ближе к 100 %. Шаблоны: https://invent.kde.org/localization/l10n-templates
  (`trunk6/messages/`). Сейчас у нас по этим пакетам 16–255 строк.
- **Кому:** файлы почтой Альберту Асталсу Сиду — aacid@kde.org
  (так предписывает https://l10n.kde.org/quickfaq.php).
- **Рассылка:** kde-i18n-doc@kde.org
  (https://mail.kde.org/mailman/listinfo/kde-i18n-doc)
- **Чат:** Matrix `#kde-i18n:kde.org`
- **Трекер:** https://invent.kde.org/teams/localization/issues/-/issues

Текст письма в kde-i18n-doc (копия aacid@kde.org):

> Subject: New translation team: Buriat (bua)
>
> Hello,
>
> We would like to start a KDE translation team for Buriat (bua, Cyrillic,
> Russia). Coordinator: Vladimir Timofeev <burdic.lite@gmail.com>.
>
> - glibc locale bua_RU: <ссылка на баг sourceware>
> - CLDR: bua is present since CLDR 48
> - Translations of kcoreaddons, kio, ki18n and kxmlgui are attached.
>
> Terminology follows the Microsoft Buryat Style Guide and IT glossary.
> Project repository: https://github.com/petrovichtim/bur_locale

## 6. GNOME

- **Куда:** issue с меткой «Language teams» в
  https://gitlab.gnome.org/Teams/Translation/Coordination
  (образец — заявка #597, язык брагуи).
- **Нужно заранее:** аккаунт на https://l10n.gnome.org (Damned Lies).
- **Координаторы:** @gbernard, @rafaelff, @ajonsson (GitLab).
- **Чат и форум:** Matrix `#i18n:gnome.org`, https://discourse.gnome.org/tag/i18n

Текст заявки:

> Title: New language team: Buriat (bua)
>
> - Language name: Buriat / буряад хэлэн
> - ISO 639 code: bua (639-2, 639-3 macrolanguage); Russia Buriat is bxr
> - Locale: bua_RU (glibc request: <ссылка>)
> - Script: Cyrillic
> - Plural forms: nplurals=1; plural=0; (CLDR: "other" only)
> - Coordinator: Vladimir Timofeev <burdic.lite@gmail.com>, Damned Lies account: <логин>
>
> We already have partial translations of gtk, glib and core modules.

## 7. Остальные окружения

| Проект | Куда писать | Платформа |
|---|---|---|
| Xfce | сначала Matrix `#xfce-translation:matrix.org` (обязательно), запасной путь — рассылка https://mail.xfce.org/mailman/listinfo/xfce-i18n | Transifex, https://explore.transifex.com/xfce/ |
| LXQt | форма https://translate.lxqt-project.org/contact/ ; вопросы — https://github.com/lxqt/lxqt/discussions | Weblate, https://translate.lxqt-project.org |
| MATE | язык добавляется в Weblate; нужен аккаунт Fedora | https://translate.fedoraproject.org/projects/mate-desktop |
| Budgie | Matrix `#buddies-of-budgie:matrix.org`, форум https://forum.buddiesofbudgie.org | Transifex, https://www.transifex.com/buddiesofbudgie/budgie-10 |
| Cinnamon | сопровождающим через Launchpad; язык там заведён как `bua` | https://translations.launchpad.net/linuxmint |

LXQt использует формат Qt (`.ts`), наши `.po` для него придётся
конвертировать (`lconvert`).

## 8. Дистрибутивы

| Дистрибутив | Контакт | Условие |
|---|---|---|
| Debian (установщик) | debian-i18n@lists.debian.org; координатор — Holger Wansing, hwansing@mailbox.org | локаль в пакете `locales`, имя и адрес координатора языка |
| Fedora | trans@lists.fedoraproject.org, Matrix `#l10n:fedoraproject.org` | аккаунт Fedora |
| openSUSE | opensuse-translation@opensuse.org | название языка, имя и адрес |
| Ubuntu | группа https://translations.launchpad.net/+groups/ubuntu-translators | команда в Launchpad |
| ALT («Базальт СПО») | официального адреса по локализации не найдено; у компании есть опыт татарской локализации с «Белем.ру» | — |

## 9. Прочее

- **GNU Translation Project** (coreutils, bash и др.):
  coordinator@translationproject.org — нужен адрес или рассылка команды.
- **iso-codes** (название языка в списках): https://hosted.weblate.org/projects/iso-codes/
- **LibreOffice:** язык заведён, 0 строк —
  https://translations.documentfoundation.org/languages/bxr/
- **Mozilla:** https://pontoon.mozilla.org/bxr/ ; Firefox откроют только
  после малых проектов и роста данных CLDR.

## Союзники

- Республиканский центр «Бэлиг» — https://belig.ru
- Бурятская Википедия — https://bxr.wikipedia.org
- ИМБТ СО РАН — https://imbt.ru
- Бурятский государственный университет — https://www.bsu.ru
- Словарь Burlang — https://burlang.ru

## Вопросы к носителям до отправки локали

1. **Месяцы.** В CLDR — «нэгэдүгээр һара», «хоёрдугаар һара»…; стайлгайд
   Microsoft предписывает русские названия («январь», с датой — «январиин»).
   В `bua_RU` полные названия взяты из CLDR, сокращения («янв», «фев») — из
   стайлгайда, потому что в CLDR сокращений нет. Нужно выбрать одно и
   привести CLDR и glibc к одному виду.
2. **Дни недели.** В CLDR — «нима, дабаа, мигмар, һарба, пүрбэ, баасан,
   бимба»; в первой версии проекта было «гарагай үдэр, дабаа үдэр, мягмар
   үдэр…». В `bua_RU` стоит вариант CLDR.
3. **Название языка:** в CLDR «буряад», в проекте было «Буряад хэлэн».
4. **Множественное число:** принято `nplurals=1` (как в CLDR). Если после
   числительных нужна особая форма, это надо менять и в CLDR.

## Чего найти не удалось

- Бурятского пакета интерфейса Windows в открытом доступе нет: Microsoft
  публиковала только стайлгайд и терминологический глоссарий (он и есть в
  проекте). Готовых строк интерфейса с сопоставлением там нет.
- Личные адреса мейнтейнеров glibc и xkeyboard-config не публикуются.
- Политики по переводам, сделанным с помощью ИИ, ни у одного из проектов
  не опубликовано.
