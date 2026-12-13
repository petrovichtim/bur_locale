# Глоссарий интерфейса бурятского (`bua`)

Короткие подписи Linux-интерфейса, одобренные носителем бурятского языка 13 декабря 2026 года. Это норма для кнопок, пунктов меню, заголовков разделов и таких же однословных подписей в этом репозитории.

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
