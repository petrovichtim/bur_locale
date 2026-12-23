# Глоссарий интерфейса бурятского (`bua`)

Короткие подписи Linux-интерфейса, одобренные носителем бурятского языка 13 декабря 2026 года. Второй раунд в тот же день добавил блоки 10–14 (111 терминов). Третий раунд 14 декабря 2026 года добавил блоки 15–19 (ещё 111 терминов). Всего 348 терминов. Это норма для кнопок, пунктов меню, заголовков разделов и таких же однословных подписей в этом репозитории.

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
| Menu | Меню |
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

**Forward.** Навигация — `Урагшаа`. Пересылка письма — `Саашань эльгээхэ` (раздел Calendar and Mail).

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

## Networks

| English | Buryat |
|---|---|
| Wi-Fi | Wi-Fi |
| Wireless | Утаһагүй |
| Wired | Утаһатай |
| Ethernet | Ethernet |
| VPN | VPN |
| Proxy | Прокси |
| Firewall | Брандмауэр |
| IP Address | IP-хаяг |
| Gateway | Шлюз |
| Subnet Mask | Дид һүлжээнэй маска |
| DNS | DNS |
| Router | Роутер |
| Server | Сервер |
| Port | Порт |
| Encryption | Шифрлэлтэ |
| Security Key | Шифрлэлтын түлхюур |
| Metered Connection | Хизаарлагдаһан холболдуулга |
| Hidden Network | Харагдадаггүй һүлжээ |
| Forget Network | Һүлжээе мартаха |
| Signal Strength | Сигналай хэмжээн |
| Pairing (Bluetooth) | Холболго |

**Port.** Сетевой порт — `Порт`. Последовательный порт и глагол «портировать» этим словом не подменяются.

**Pairing (Bluetooth).** Сопряжение по Bluetooth — `Холболго`.

## Power and Laptops

| English | Buryat |
|---|---|
| Power | Зайн гал |
| Power Options | Зайн галаар хангамжа |
| Power Button | Аһааха болигохын тобшо |
| Hibernate | Гибернаци |
| Wake Up | Һэрилгэ |
| Shutdown | Унтаргаалта |
| Battery Charge | Батарейн зайн гал |
| Charging Limit | Һомололгын хизаар |
| Remaining Time | Үлэһэн саг |
| AC Adapter | Тэжээлэй блок |
| On Battery | Батарейһээ |
| Laptop | Ноутбук |
| Lid Close | Хабхаг хаалга |
| Keyboard Backlight | Товшуурай гэрэлтүүлгэ |
| Dim Screen | Дэлгэсэй ялагар бага болгохо |
| Idle | Хүдэлсэгүй байдал |
| Temperature | Температурэ |
| Fan | Вентилятор |
| Plugged In | Зайн галда залгаатай |

**Power.** `Зайн гал`. `Power Saver` остаётся `Батарей гамнаха`.

**Shutdown.** Одно слово `Shutdown` — `Унтаргаалта`. `Shut down` остаётся `Унтарааха` (раздел Power & Session).

## Windows and Tiling

| English | Buryat |
|---|---|
| Tiling | Плиткын гурим |
| Floating | Сүлөөтэй сонхо |
| Stacking | Стопкэ |
| Column | Багана |
| Grid | Сеткэ |
| Layout | Макет |
| Focus | Фокус |
| Active Window | Эдэбхитэй сонхо |
| Inactive Window | Эдэбхигүй сонхо |
| Resize | Хэмжээ хубилгаха |
| Drag | Шэрэхэ |
| Snap to Edge | Торгохо |
| Title Bar | Сонхын гаршагай мүр |
| Border | Хүреэ |
| Shadow | Һүүдэр |
| Rounded Corners | Түхэреэн булан |
| Gaps | Сонходуудай хоорондохи зай |
| Always on Top | Сонходуудай дээрэ |
| Overview | Тоймо |
| Window Switcher | Сонхо һэлгэгшэ |

**Layout.** `Макет`. `Position` остаётся `Байрлал`. Раскладка клавиатуры — это `Keyboard Layout` (`Тобшолуурай хубаари`), не `Макет`.

**Column.** `Багана`. Подпись `Columns` — тоже `Багана`.

**Floating.** Свободное окно — `Сүлөөтэй сонхо`.

**Overview.** `Тоймо`.

## Terminal and Development

| English | Buryat |
|---|---|
| Terminal | Терминал |
| Console | Консоль |
| Command Line | Захиралтын мүр |
| Shell | Бүреэһэн |
| Command | Захиралта |
| Script | Скрипт |
| Run | Ябуулха |
| Execute | Гүйсэдхэхэ |
| Process | Ябаса |
| Task Manager | Ажалнуудай диспетчер |
| End Process | Ябаса зогсоохо |
| Service | Албан |
| Log | Журнал |
| Debug | Заһалга |
| Source Code | Эхин код |
| Build | Суглуулга |
| Package | Пакет |
| Repository | Хадагалха газар |
| Dependency | Дулдыдалга |
| Driver | Драйвер |
| Root Folder | Үндэһэн папка |
| Directory | Каталог |
| Path | Зам |
| Kernel | Гол |
| Variable | Холборхой |

**Shell.** Командная оболочка — `Бүреэһэн`. Оболочка рабочего стола этим словом не подменяется.

**Kernel.** Ядро операционной системы — `Гол`.

**Build.** Сборка программы — `Суглуулга`.

**Run.** Глагол «запустить» — `Ябуулха`.

**Debug.** `Заһалга` — то же слово, что **Edit**.

## Calendar and Mail

| English | Buryat |
|---|---|
| Event | Үйлэ ябадал |
| Meeting | Уулзалга |
| Reminder | Һануулга |
| Alarm | Һэрюулэгшэ |
| Day | Үдэр |
| Week | Неделя |
| Month | Һара |
| Year | Жэл |
| All Day | Бүхэли үдэр |
| Task | Ажал |
| Repeat | Дабтаха |
| Time Zone | Сагай бүһэлүүр |
| Inbox | Ерэһэн бэшэгүүд |
| Sent | Эльгээгдэһэн |
| Drafts | Черновигууд |
| Spam | Спам |
| Reply | Харюусаха |
| Reply All | Бүгэдэндэ харюусаха |
| Forward (mail) | Саашань эльгээхэ |
| Attachment | Хабсаралга |
| Subject | Тема |
| Recipient | Абагша |
| Sender | Эльгээгшэ |
| Contacts | Контактнууд |
| Address Book | Хаягай ном |
| Unread | Уншагдаагүй |

**Task.** Само по себе — `Ажал`. `Task Manager` — `Ажалнуудай диспетчер` (раздел Terminal and Development).

**Repeat.** В календаре — `Дабтаха` (то же слово, что **Redo**).

**Forward (mail).** Пересылка письма — `Саашань эльгээхэ`. Навигация `Forward` остаётся `Урагшаа`.

**Subject.** Тема письма — `Тема`. Поле сертификата (SSL Subject) этим словом не подменяется.
