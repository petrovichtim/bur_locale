# Глоссарий интерфейса бурятского (`bua`)

Короткие подписи Linux-интерфейса, одобренные носителем бурятского языка 13 декабря 2026 года. Второй раунд в тот же день добавил блоки 10–14 (111 терминов). Это норма для кнопок, пунктов меню, заголовков разделов и таких же однословных подписей в этом репозитории.

В перевод берётся точное совпадение всей строки, в том числе вариант с акселератором (`_Edit`, `&Edit`, `Key_board layout`) и с концевой пунктуацией (`...`, `…`, `:`). Внутрь длинной фразы эти слова не подставляются. Акселератор в бурятской строке стоит перед первой буквой; концевая пунктуация сохраняется. Плейсхолдеры (`{name}`, `%s`, `%1`) не меняются.

Те же пары действуют для вариантов написания `Logout`, `Shutdown` и `Date and Time`.

## Technical Standards

| English | Buryat | Примечание |
|---|---|---|
| `Plural-Forms` | `nplurals=1; plural=0;` | Заголовок gettext. В бурятском одна форма числа (CLDR `other`) |
| `Oct` | `окт` | Сокращённый месяц в `gnome-bua/po/glib20.po`, со строчной, как `май` |

## Core Actions

| English | Buryat |
|---|---|
| Edit | Заһалга |
| Trash | Араг |
| Folder | Хабтаһан |
| New | Шэнэ |
| Keyboard | Тобшолуур |
| Select All | Бултаниие тэмдэглэхэ |
| Quit | Гараха |
| Exit | Гараха |
| Settings | Тохиргоо |
| Search | Бэдэрхэ |
| Cancel | Болихо |
| Save | Хадагалха |
| Delete | Усадхаха |
| Rename | Нэрэ һэлгэхэ |
| Copy | Хуулбарилха |
| Paste | Оруулха |
| Cut | Хайшалха |
| Undo | Бусааха |
| Redo | Дабтаха |
| Open | Нээхэ |
| Close | Хааха |
| Apply | Хэрэглэхэ |
| Add | Нэмэхэ |
| Remove | Абаха |
| Create | Байгуулха |
| Clear | Сэбэрлэхэ |
| Reset | Хаяха |
| Default | Анханай |
| Show | Харуулха |
| Hide | Нюуха |
| Preview | Уридшалан хараха |
| Sort | Илгаха |
| Filter | Шүүхэ |
| Properties | Шэнжэнүүд |
| Details | Дэлгэрэнгы |
| About | Тухай |
| Confirm | Баталха |
| Decline | Татгалзаха |
| Skip | Алгасаха |

**About.** Короткая подпись — `Тухай`. Заголовок «о программе» — `Программа тухай`.

## Power & Session

| English | Buryat |
|---|---|
| Log Out | Сеансһаа гараха |
| Lock | Түгжэхэ |
| Suspend | Унтуулха |
| Reboot | Дахин эхилүүлхэ |
| Shut down | Унтарааха |
| Battery | Батарей |
| Power Saver | Батарей гамнаха |
| Balanced | Тэнсүүтэй |
| Performance | Үндэр бүтээсэ |

**Shut down** переводится тем же словом, что **Off** и **Disable**: `Унтарааха`.

## Panel & Appearance

| English | Buryat |
|---|---|
| Notifications | Мэдээсэлнүүд |
| Do Not Disturb | Бү һаад хэ |
| Volume | Шангадал |
| Brightness | Ялагар |
| Wallpaper | Дэбисхэр зураг |
| Clipboard | Түр һанаан |
| Night Light | Һүниин гэрэл |
| Dark Mode | Харанхы гурим |
| Light Mode | Гэгээн гурим |
| Screenshot | Дэлгэсэй зураг |
| Workspace | Ажалта дайда |
| Pin | Тогтоохо |
| Appearance | Харагдаса |
| Display | Дэлгэс |
| Window | Сонхо |
| Tab | Хабшуулга |
| On | Аһааха |
| Enable | Аһааха |
| Off | Унтарааха |
| Disable | Унтарааха |
| Position | Байрлал |
| Top | Дээрэ |
| Bottom | Дооро |
| Left | Зүүн |
| Right | Баруун |
| Size | Хэмжээ |
| Width | Үргэн |
| Height | Үндэр |
| Opacity | Тунгалаг |
| Color | Үнгэ |
| Theme | Темэ |
| Icon | Тэмдэг |
| Animation | Анимаци |
| Auto | Авто |
| Manual | Гараар |
| Custom | Өөрын |
| Always | Хододоо |
| Never | Хэзээшье үгы |

**Theme.** `Темэ`. Шаблон и стиль (template, style) — `Загбар`, не `Темэ`.

## Audio & Media

| English | Buryat |
|---|---|
| Mute | Абяа унтарааха |
| Unmute | Абяа аһааха |
| Microphone | Микрофон |
| Speakers | Шанга дуугарагша |
| Headphones | Шэхэбшэ |
| Play | Наадуулха |
| Pause | Зогсоохо |
| Next | Удаадахи |
| Previous | Бусаха |

## System, Network, Time & Security

| English | Buryat |
|---|---|
| Network | Һүлжээн |
| Connect | Холбохо |
| Disconnect | Һалгаха |
| Download | Татаха |
| Upload | Сервер дээрэ ашаалха |
| Update | Шэнэлхэ |
| Install | Һуулгаха |
| System | Системэ |
| Applications | Программууд |
| Widgets | Виджетнүүд |
| Shortcuts | Түргэн тобшонууд |
| Memory | Һанамжа |
| RAM | Һанамжа |
| Storage | Хадгаламжа |
| CPU | Процессор |
| Language | Хэлэн |
| Keyboard Layout | Тобшолуурай хубаари |
| Font | Үзэгэй хэб |
| Date & Time | Һара үдэр ба саг |
| Calendar | Литэ |
| Weather | Уларилай шэнжэ |
| Privacy | Нюуса байдал |
| Security | Аюулгүй байдал |
| Password | Нюуса үгэ |
| Account | Бүридхэлгын бэшэг |
| User | Хэрэглэгшэ |
| Profile | Нюур хуудаһан |
| Loading | Татажа байна |
| Connecting | Холбогдожо байна |
| Error | Алдуу |
| Warning | Һэргылэлгэ |

**Upload.** Полная подпись — `Сервер дээрэ ашаалха`. Короткая кнопка и компактная подпись — `Ашаалха`.

## Connectivity, Windows, Desktop & File Actions

| English | Buryat |
|---|---|
| Airplane Mode | Самолёдто гурим |
| Hotspot | Һүлжээ тарааха |
| Fullscreen | Бүтэн дэлгэс |
| Maximize | Томо болгохо |
| Minimize | Эбхэхэ |
| Restore | Һэргээхэ |
| Desktop | Ажалай шэрээ |
| Panel | Самбар |
| Bar (панель задач, строка) | Мүр |
| Menu | Сэс |
| Print | Хэблэхэ |
| Export | Экспорт |
| Import | Импорт |
| Share | Хубаалдаха |
| History | Харалгын түүхэ |
| Favorites | Дуратай |
| Recent | Һаяын |
| Bookmarks | Тэмдэглэлгэ |
| Backup | Нөөсэ хуулбари |
| Sync | Синхронизаци |
| Archive | Архив |

## Devices, Media Folders, Files & Help

| English | Buryat |
|---|---|
| Mouse | Хулгана |
| Touchpad | Тачпад |
| Scroll | Эрьюулгэ |
| Cursor | Курсор |
| Device | Түхеэрэмжэ |
| Printer | Принтер |
| Camera | Камера |
| External Drive | Гадаада диск |
| Pictures | Зурагууд |
| Videos | Видео |
| Music | Хүгжэм |
| Documents | Документнууд |
| Permissions | Нэбтэрхэ эрхэ |
| Read-only | Ганса уншалгын |
| Hidden Files | Нюуһан файлнууд |
| Compress | Шахаха |
| Extract | Задалха |
| Eject | Һалгаха |
| Help | Туһаламжа |
| Feedback | Һанал хүсэлтэ |
| Report a Bug | Алдуу тухай мэдээсэхэ |
| Version | Хубилбари |

## Weather, Time, Statuses & Zoom

| English | Buryat |
|---|---|
| Clear | Сэлмэг |
| Cloudy | Үүлэтэй |
| Rain | Бороо |
| Snow | Саһан |
| Wind | Һалхин |
| Today | Мүнөөдэр |
| Yesterday | Үсэгэлдэр |
| Tomorrow | Үглөөдэр |
| Now | Мүнөө |
| Connected | Холбоотой |
| Disconnected | Һалгаатай |
| Online | Онлайн |
| Offline | Офлайн |
| Charging | Заряд абажа байна |
| Charged | Дүүрэн батарей |
| Low Battery | Батарей бага |
| Yes | Тиимэ |
| No | Үгы |
| OK | ОК |
| Done | Бэлэн |
| Zoom In | Ехэдхэхэ |
| Zoom Out | Багадхаха |
| Actual Size | Юрын хэмжээ |

**Clear (weather).** `Сэлмэг` — только состояние погоды. Действие «очистить» остаётся `Сэбэрлэхэ` (раздел Core Actions).

## Navigation, Actions, File Properties & Sign-in

| English | Buryat |
|---|---|
| Refresh | Шэнэлхэ |
| Retry | Дахин туршаха |
| Back | Һөөргөө |
| Forward | Урагшаа |
| Start | Эхилхэ |
| Stop | Зогсоохо |
| Continue | Үргэлжэлүүлхэ |
| Finish | Дүүргэхэ |
| Select | Шэлэхэ |
| Find | Олохо |
| Replace | Һэлгэхэ |
| Home | Гэр |
| Downloads | Татагдаһан |
| Templates | Загбарнууд |
| Link | Ссылкэ |
| File | Файл |
| Type | Түхэл |
| Location | Байдаг газар |
| Modified | Хубилгагдаһан |
| Created | Бии болоһон |
| Sign In | Орохо |
| Register | Бүридхэл |
| Username | Хэрэглэгшын нэрэ |
| Email | E-mail |

**Start.** Кнопка-действие — `Эхилхэ`. Позиция «в начале» (пара start/end) этим глаголом не переводится.

**Find.** `Олохо`. Search остаётся `Бэдэрхэ`.

**Home.** Папка и клавиша Home — `Гэр`. Страница «главная» этим словом не подменяется.

**Link.** Существительное (ссылка) — `Ссылкэ`. Connect остаётся `Холбохо`.

**Type.** Существительное (тип файла, тип объекта) — `Түхэл`. Глагол «набирать на клавиатуре» не это слово.

**Email.** Латиницей: `E-mail`.

## Display, Sound, File Operations & Settings Sections

| English | Buryat |
|---|---|
| Monitor | Монитор |
| Resolution | Дэлгэсэй нягтал |
| Refresh Rate | Шэнэлэлгын дабтамжа |
| Scale | Масштаб |
| Rotation | Эрьелтэ |
| Sound | Абяан |
| Input | Оруулалта |
| Output | Гаргалта |
| Record | Бэшэлгэ |
| Move | Нүүлгэхэ |
| Duplicate | Дабхарлаха |
| Merge | Нэгэдхэхэ |
| Split | Хубааха |
| Empty Trash | Араг сэбэрлэхэ |
| Permanently Delete | Байнгаа усадхаха |
| Sleep Mode | Унтаха гурим |
| Screen Saver | Заставка |
| Auto-lock | Автотүгжэлгэ |
| General | Юрэнхы |
| Advanced | Нэмэри |
| Interface | Интерфейс |
| Accessibility | Тусхай боломжонууд |

**Resolution.** Плотность экрана — `Дэлгэсэй нягтал`. Разрешение печати (DPI) этим словом не подменяется.

**Scale.** Существительное (масштаб) — `Масштаб`. Глагол «масштабировать» не это слово.

**Record.** Подпись записи звука — `Бэшэлгэ`. Запись в базе данных не это слово.

**Move.** Перенос файла или окна — `Нүүлгэхэ`. Пункт меню игры (game move) не это слово.

**Monitor.** Экран — `Монитор`. Глагол «следить за каналом» не это слово.
