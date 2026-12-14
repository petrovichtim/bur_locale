# Noctalia: новые бурятские строки для вычитки

Переведено 14 декабря 2026: **1797 ключей** (1692 уникальных английских строк). Раньше эти ключи показывались по-русски (из `ru.json`).
Термины взяты из [`GLOSSARY.md`](../GLOSSARY.md). Это черновик: перед PR в upstream его проверяет носитель языка.
14 декабря 2026 по глоссарию (Panel = Самбар) «Панель» заменена на «Самбар» во всех строках каталога, и в старых, и в новых: Самбарай, Самбарта, Самбарые, Самбарһаа, Самбарнууд…
Правки вносите в `work/s2_*.tsv` (формат `индекс<TAB>перевод`, индекс — номер строки в `work/batch_s2.json`), затем пересоберите: `python3 build.py`.

Начните с `settings.schema.appearance`: это вкладка «Харагдаса → Интерфейс», её видно в настройках сразу.


## `settings.actions.confirm-reset`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.actions.confirm-reset` | Confirm Reset | Подтвердить сброс | Хаялга баталха |

## `settings.actions.reset`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.actions.reset` | Reset | Сбросить | Хаяха |

## `settings.badges.deprecated`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.badges.deprecated` | Deprecated | Устаревший | Хуушарһан |

## `settings.badges.inherited`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.badges.inherited` | Inherited | Унаследовано | Залгамжалагдаһан |

## `settings.badges.override`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.badges.override` | Override | Изменён | Тусгай тохиргоо |

## `settings.calendar-accounts.add-title`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.add-title` | Add Calendar Account | Добавить учётную запись календаря | Литын бүридхэлгын бэшэг нэмэхэ |

## `settings.calendar-accounts.calendars-label`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.calendars-label` | Calendars | Календари | Литэнүүд |

## `settings.calendar-accounts.client-cert-label`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.client-cert-label` | Client Certificate (PEM) | Клиентский сертификат (PEM) | Клиентэй сертификат (PEM) |

## `settings.calendar-accounts.client-key-label`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.client-key-label` | Client Key (PEM) | Ключ клиента (PEM) | Клиентэй түлхюур (PEM) |

## `settings.calendar-accounts.credential-source-file`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.credential-source-file` | Password file | Файл с паролем | Нюуса үгын файл |

## `settings.calendar-accounts.credential-source-keyring`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.credential-source-keyring` | Keyring | Связка ключей | Түлхюурэй хадгаламжа |

## `settings.calendar-accounts.credential-source-label`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.credential-source-label` | Credential Storage | Хранилище учётных данных | Нэбтэрхэ мэдээсэлэй хадгаламжа |

## `settings.calendar-accounts.delete-error`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.delete-error` | Could not delete calendar account. | Не удалось удалить учётную запись календаря. | Литын бүридхэлгын бэшэг усадхажа шадабагүй. |

## `settings.calendar-accounts.edit-title`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.edit-title` | Edit Calendar Account | Редактировать учётную запись календаря | Литын бүридхэлгын бэшэг заһаха |

## `settings.calendar-accounts.ics-url-label`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.ics-url-label` | ICS URL | ICS URL | ICS URL |

## `settings.calendar-accounts.id-label`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.id-label` | Account ID | ID учётной записи | Бүридхэлгын бэшэгэй ID |

## `settings.calendar-accounts.invalid`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.invalid` | Check the highlighted calendar account fields. | Проверьте выделенные поля учётной записи календаря. | Литын бүридхэлгын бэшэгэй тэмдэглэгдэһэн талбаринуудые шалгагты. |

## `settings.calendar-accounts.name-label`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.name-label` | Display Name | Отображаемое имя | Харуулагдаха нэрэ |

## `settings.calendar-accounts.name-placeholder`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.name-placeholder` | Personal Calendar | Персональный календарь | Хубиин литэ |

## `settings.calendar-accounts.password-file-error`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.password-file-error` | Could not read the configured password file. Check that it exists, is a readable regular file, and contains a password. | Не удалось прочитать указанный файл паролей. Убедитесь, что он существует, является обычным доступным для чтения файлом и содержит пароль. | Тохируулагдаһан нюуса үгын файл уншажа шадабагүй. Файл бии, уншагдаха юрын файл, соонь нюуса үгэ бии гэжэ шалгагты. |

## `settings.calendar-accounts.password-file-label`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.password-file-label` | Password File | Файл с паролем | Нюуса үгын файл |

## `settings.calendar-accounts.password-keep-placeholder`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.password-keep-placeholder` | Leave blank to keep current password | Оставьте пустым, чтобы сохранить текущий пароль | Мүнөөнэй нюуса үгэ үлөөхын тула хоосон орхёорой |

## `settings.calendar-accounts.password-label`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.password-label` | App Password | Пароль приложения | Программын нюуса үгэ |

## `settings.calendar-accounts.password-placeholder`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.password-placeholder` | App-specific password | Пароль конкретного приложения | Программада зориулагдаһан нюуса үгэ |

## `settings.calendar-accounts.password-save-error`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.password-save-error` | Could not save calendar account password. | Не удалось сохранить пароль учётной записи календаря. | Литын бүридхэлгын бэшэгэй нюуса үгэ хадгалжа шадабагүй. |

## `settings.calendar-accounts.provider`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.provider.custom` | CalDAV | CalDAV | CalDAV |
| `settings.calendar-accounts.provider.google` | Google | Google | Google |
| `settings.calendar-accounts.provider.icloud` | iCloud | iCloud | iCloud |
| `settings.calendar-accounts.provider.ics` | ICS URL | ICS URL | ICS URL |
| `settings.calendar-accounts.provider.vdir` | Local (vdir) | Локально (vdir) | Локальна (vdir) |

## `settings.calendar-accounts.provider-label`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.provider-label` | Provider | Провайдер | Үйлэшэлэгшэ |

## `settings.calendar-accounts.save-connect`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.save-connect` | Save and Connect | Сохранить и подключить | Хадгалаад холбохо |

## `settings.calendar-accounts.save-error`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.save-error` | Could not save calendar account. | Не удалось сохранить учётную запись календаря. | Литын бүридхэлгын бэшэг хадгалжа шадабагүй. |

## `settings.calendar-accounts.secret-cleanup-error`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.secret-cleanup-error` | The account could not be saved, and its keyring credential could not be restored or cleaned up. Retry after unlocking Secret Service. | Не удалось сохранить аккаунт, а его учётные данные в связке ключей не удалось восстановить или удалить. Повторите попытку после разблокировки Secret Service. | Бүридхэлгын бэшэг хадгалагдабагүй, түүнэй түлхюурэй хадгаламжа соохи мэдээсэл һэргээгдэбэгүй, сэбэрлэгдэбэгүй. Secret Service түгжээһээ гаргаад, дахин туршагты. |

## `settings.calendar-accounts.secret-service-cancelled`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.secret-service-cancelled` | The Secret Service prompt was cancelled. Retry when you are ready to unlock it. | Запрос Secret Service был отменён. Повторите попытку, когда будете готовы выполнить разблокировку. | Secret Service асуудал болюулагдаба. Түгжээһээ гаргаха бэлэн болоод, дахин туршагты. |

## `settings.calendar-accounts.secret-service-error`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.secret-service-error` | Could not access calendar credentials in Secret Service. Retry the operation. | Не удалось получить доступ к учётным данным календаря в Secret Service. Повторите операцию. | Secret Service соохи литын нэбтэрхэ мэдээсэлдэ хүрэжэ шадабагүй. Дахин туршагты. |

## `settings.calendar-accounts.secret-service-locked`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.secret-service-locked` | Calendar credentials are locked or access was denied. Unlock Secret Service and retry. | Учётные данные календаря заблокированы или доступ запрещён. Разблокируйте Secret Service и повторите попытку. | Литын нэбтэрхэ мэдээсэл түгжээтэй, али хүрэлгэ хориглогдоо. Secret Service түгжээһээ гаргаад, дахин туршагты. |

## `settings.calendar-accounts.secret-service-unavailable`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.secret-service-unavailable` | No Secret Service provider is available. Start a compatible provider and retry. | Служба Secret Service не найдена. Запустите совместимый менеджер паролей и попробуйте снова. | Secret Service үйлэшэлэгшэ үгы. Таараха үйлэшэлэгшэ эхилүүлээд, дахин туршагты. |

## `settings.calendar-accounts.server-url-label`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.server-url-label` | Server URL | URL сервера | Серверэй URL |

## `settings.calendar-accounts.username-placeholder`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.username-placeholder` | name@example.com | name@example.com | name@example.com |

## `settings.calendar-accounts.vdir-path-label`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.calendar-accounts.vdir-path-label` | Directory Path | Путь к каталогу | Хабтаһанай зам |

## `settings.controls.keybind`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.controls.keybind.add` | Click to add keybind | Нажмите, чтобы добавить привязку клавиш | Түргэн тобшо нэмэхын тула дарагты |
| `settings.controls.keybind.recording-placeholder` | Press a key combination… | Нажмите комбинацию клавиш… | Тобшонуудай хослол дарагты… |
| `settings.controls.keybind.unset-placeholder` | Click to bind… | Нажмите, чтобы привязать… | Холбохын тула дарагты… |

## `settings.controls.list`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.controls.list.add-entry` | Add entry | Добавить запись | Мүр нэмэхэ |
| `settings.controls.list.add-entry-placeholder` | Add entry… | Добавить запись… | Мүр нэмэхэ… |

## `settings.controls.path-browse`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.controls.path-browse.file-title` | Choose file | Выбрать файл | Файл шэлэхэ |
| `settings.controls.path-browse.folder-title` | Choose folder | Выбрать папку | Хабтаһан шэлэхэ |

## `settings.controls.select`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.controls.select.unknown-value` | Unknown: {value} | Неизвестно: {value} | Мэдэгдэхэгүй: {value} |

## `settings.dialogs.color-picker`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.dialogs.color-picker.title` | Pick a Color | Выбрать цвет | Үнгэ шэлэхэ |

## `settings.entities.monitor-override`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.entities.monitor-override.delete-confirm-desc` | This GUI-created monitor override will be removed from settings.toml. | Это переопределение монитора, созданное в GUI, будет удалено из settings.toml. | GUI-гаар байгуулагдаһан мониторой энэ тусгай тохиргоо settings.toml-һоо абагдаха. |

## `settings.entities.widget`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.entities.widget.group.accordion-delay-description` | Milliseconds to hover before the group starts unfolding (0 reacts at once) | Задержка в миллисекундах перед раскрытием группы при наведении (0 — мгновенная реакция) | Бүлэг задаржа эхилхэһээ урид курсор барижа байха миллисекундүүд (0 — тэрэ дороо) |
| `settings.entities.widget.group.accordion-description` | Show only the first widget; hovering the capsule reveals the rest | Показывать только первый виджет; при наведении на капсулу отображаются остальные | Зүгөөр нэгэдэхи виджет харуулха; капсула дээрэ курсор асарһан хойно бусадынь харагдаха |
| `settings.entities.widget.group.accordion-duration-description` | Milliseconds the group takes to unfold on hover (0 is instant) | Время раскрытия группы при наведении в миллисекундах (0 — мгновенно) | Курсор асарахада бүлэгэй задаржа байха миллисекундүүд (0 — тэрэ дороо) |
| `settings.entities.widget.group.border-width-description` | Thickness of the capsule outline in pixels; only drawn when a border color is set | Толщина контура капсулы в пикселях; рисуется, только если задан цвет границы | Капсулын хүреэгэй зузаан, пикселээр; хүреэгэй үнгэ тохируулагдаһан хадаа зурагдаха |
| `settings.entities.widget.group.drawer-detached-description` | Open the drawer as a floating panel with its own background instead of merging with the bar | Открывать выдвижную панель как плавающую со своим фоном и не объединять её с основной панелью | Шургуулга самбартай нэгэдхэнгүй, өөрын дэбисхэртэй хүбөөрэ самбар болгон нээхэ |
| `settings.entities.widget.group.drawer-glyph-closed-description` | Glyph shown on the drawer toggle button when the panel is closed | Значок на кнопке переключения панели в закрытом состоянии | Самбар хаагдаһан үедэ шургуулгын тобшо дээрэ харуулагдаха глиф |
| `settings.entities.widget.group.drawer-glyph-opened-description` | Glyph shown on the drawer toggle button when the panel is open | Значок на кнопке переключения панели в открытом состоянии | Самбар нээгдэһэн үедэ шургуулгын тобшо дээрэ харуулагдаха глиф |
| `settings.entities.widget.group.fill-description` | Capsule background color role; fixed hex colors are also supported | Цвет фона капсулы; также поддерживаются фиксированные HEX-цвета | Капсулын дэбисхэр үнгын үүргэ; тогтомол hex үнгэнүүд мүн дэмжэгдэнэ |
| `settings.entities.widget.group.padding-description` | Inner padding between the capsule edge and its widgets, in pixels | Внутренний отступ между краем капсулы и её виджетами, в пикселях | Капсулын хизаар ба виджетнүүдэй хоорондохи дотоодо зай, пикселээр |
| `settings.entities.widget.group.radius-description` | Capsule corner radius in pixels; Auto inherits the bar's capsule radius | Радиус углов капсулы в пикселях; Авто наследует радиус капсулы панели | Капсулын булангай радиус, пикселээр; Авто — самбарай капсулын радиус залгамжалха |
| `settings.entities.widget.group.widget-spacing-description` | Gap between widgets in this group, in pixels; Auto inherits the bar's widget spacing | Расстояние между виджетами в этой группе, в пикселях; Авто - наследует настройки виджетов панели | Энэ бүлэгэй виджетнүүдэй хоорондохи зай, пикселээр; Авто — самбарай виджет хоорондохи зай залгамжалха |
| `settings.entities.widget.instance.delete-confirm-desc` | This named widget will be removed from every bar and its settings discarded. | Этот виджет с таким названием будет удалён из всех панелей, а его настройки будут сброшены. | Нэрэтэй энэ виджет бүхы самбарнуудһаа абагдажа, тохиргоонь хаягдаха. |
| `settings.entities.widget.instance.id-description` | Use letters, numbers, underscores, or hyphens only. No spaces; must be unique. | Только буквы, цифры, подчёркивания или дефисы. Без пробелов; значение должно быть уникальным. | Зүгөөр үзэг, тоо, доогуур зураас, дефис хэрэглэгты. Хоосон зайгүй; дабтагдахагүй байха ёһотой. |

## `settings.errors.avatar-load`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.errors.avatar-load` | Could not load the selected image. Use PNG, JPEG, WebP, GIF, BMP, or SVG. | Не удалось загрузить изображение. Используйте форматы PNG, JPEG, WebP, GIF, BMP или SVG. | Шэлэгдэһэн зураг ашаалжа шадабагүй. PNG, JPEG, WebP, GIF, BMP, али SVG хэрэглэгты. |

## `settings.errors.custom-schedule-times`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.errors.custom-schedule-times` | A custom schedule needs both a sunrise and a sunset time in HH:MM form. | В пользовательском расписании должны быть указаны время восхода и заката в формате HH:MM. | Өөрын хуурида наран гарахын ба һууха сагууд HH:MM хэлбэреэр хэрэгтэй. |

## `settings.export-config.credentials-blank`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.export-config.credentials-blank` | Blank | Пусто | Хоосон |

## `settings.export-config.credentials-blank-description`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.export-config.credentials-blank-description` | Keeps credential keys with empty values, so you can see what to fill in after importing. | Сохраняет ключи учётных данных с пустыми значениями, чтобы после импорта было видно, какие данные необходимо заполнить. | Нэбтэрхэ мэдээсэлэй түлхюурнүүдые хоосон утатайгаар үлөөнэ, импортын һүүлдэ юу бэшэхые харахын тула. |

## `settings.export-config.credentials-keep`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.export-config.credentials-keep` | Keep | Сохранить | Үлөөхэ |

## `settings.export-config.credentials-keep-description`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.export-config.credentials-keep-description` | Exports credentials as configured. Keep the file private. | Экспортирует учётные данные в исходном виде. Храните файл в безопасном месте. | Нэбтэрхэ мэдээсэлые тохируулһан ёһоор экспортлоно. Файлаа нюуса байлгагты. |

## `settings.export-config.credentials-omit`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.export-config.credentials-omit` | Omit | Пропустить | Оруулхагүй |

## `settings.export-config.credentials-omit-description`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.export-config.credentials-omit-description` | Leaves credentials out of the file. | Не включает учётные данные в файл. | Нэбтэрхэ мэдээсэлые файлда оруулнагүй. |

## `settings.export-config.credentials-title`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.export-config.credentials-title` | Credentials | Учётные данные | Нэбтэрхэ мэдээсэл |

## `settings.export-config.full-effective-description`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.export-config.full-effective-description` | Exports every active setting, including built-in defaults. Useful for inspection or sharing a snapshot, but pins current defaults explicitly. | Экспортирует все активные настройки, включая встроенные значения по умолчанию. Полезно для проверки или обмена снимками, но явно фиксирует текущие значения по умолчанию. | Анханай утанууд оролсоод, бүхы идэбхитэй тохиргоонуудые экспортлоно. Шалгахада али агшаниие хубаалдахада туһатай, гэбэшье мүнөөнэй анханай утануудые тодоор тогтоожо орхино. |

## `settings.export-config.full-effective-save-title`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.export-config.full-effective-save-title` | Save Full Effective Config | Сохранить полную итоговую конфигурацию | Бүтэн хүсэтэй тохиргоо хадгалха |

## `settings.export-config.full-effective-title`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.export-config.full-effective-title` | Full Effective Config | Полная итоговая конфигурация | Бүтэн хүсэтэй тохиргоо |

## `settings.export-config.merged-user-description`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.export-config.merged-user-description` | Combines config files and GUI overrides into one TOML file. Built-in defaults stay implicit. | Объединяет файлы конфигурации и переопределения GUI в один файл TOML. Встроенные значения по умолчанию остаются неявными. | Тохиргоонуудай файлнууд ба GUI-н тусгай тохиргоонуудые нэгэ TOML файлда нэгэдхэнэ. Анханай утанууд далда үлэнэ. |

## `settings.export-config.merged-user-save-title`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.export-config.merged-user-save-title` | Save Merged User Config | Сохранить объединённую пользовательскую конфигурацию | Нэгэдхэгдэһэн хэрэглэгшын тохиргоо хадгалха |

## `settings.export-config.merged-user-title`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.export-config.merged-user-title` | Merged User Config (Recommended) | Объединённая пользовательская конфигурация (рекомендуется) | Нэгэдхэгдэһэн хэрэглэгшын тохиргоо (зүбшөөгдэнэ) |

## `settings.export-config.privacy-warning-description`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.export-config.privacy-warning-description` | Credentials are calendar server URLs, git plugin source URLs, and plugin settings the plugin marks as secret. Anything else you typed into your config, such as a token in a command, is always exported. Review the file before sharing it. | Учётные данные включают URL-адреса серверов календаря, URL-адреса источников Git-плагинов и настройки плагинов, помеченные как секретные. Всё остальное, что вы указали в конфигурации, например токен в команде, всегда экспортируется. Проверьте файл перед отправкой. | Нэбтэрхэ мэдээсэл гэдэг хадаа литын серверүүдэй URL, git плагинуудай эхин URL, плагинай нюуса гэжэ тэмдэглэһэн тохиргоонууд юм. Тохиргоодоо оруулһан бусад бүхы юумэн, жэшээлбэл командын токен, хододоо экспортлогдоно. Хубаалдахаһаа урид файлаа шалгагты. |

## `settings.export-config.privacy-warning-title`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.export-config.privacy-warning-title` | Exports may contain secrets | Экспорт может содержать конфиденциальные данные | Экспорт нюуса мэдээсэл агуулжа болохо |

## `settings.export-config.title`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.export-config.title` | Export Config | Экспортировать конфигурацию | Тохиргоо экспортлохо |

## `settings.idle.behavior`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.idle.behavior.add` | Add Behavior | Добавить поведение | Аяг заншал нэмэхэ |
| `settings.idle.behavior.command-label` | Idle command | Команда простоя | Хүдэлгөөнгүй үеын команда |
| `settings.idle.behavior.command-placeholder` | notify-send "Idle" | отправить уведомление "idle" | notify-send "Idle" |
| `settings.idle.behavior.kind.screen-off` | Screen Off | Выключить экран | Дэлгэс унтарааха |
| `settings.idle.behavior.locked-timeout-label` | Timeout while locked (seconds, 0 = off) | Время ожидания при блокировке (в секундах, 0 = отключено) | Түгжээтэй үеын хүлеэлгэ (секунд, 0 = унтарааха) |
| `settings.idle.behavior.name-placeholder` | idle-behavior | idle-behavior | idle-behavior |
| `settings.idle.behavior.resume-command-label` | Resume command | Команда возобновления | Һэргэхэ үеын команда |
| `settings.idle.behavior.resume-command-placeholder` | notify-send 'Back from idle' | notify-send 'Возвращение из режима ожидания' | notify-send 'Back from idle' |
| `settings.idle.behavior.summary` | {name} · {seconds}s | {name} · {seconds} с | {name} · {seconds} с |
| `settings.idle.behavior.summary-disabled-timeout` | {name} · timeout disabled | {name} · таймаут отключён | {name} · хүлеэлгэ унтараагдаа |
| `settings.idle.behavior.timeout-label` | Timeout seconds | Тайм-аут в секундах | Хүлеэлгын секундүүд |
| `settings.idle.behavior.unnamed` | Unnamed behavior | Безымянное поведение | Нэрэгүй аяг заншал |

## `settings.idle.live-status`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.idle.live-status.idle-for-one` | Idle for 1 second | Бездействует 1 секунду | 1 секунд хүдэлгөөнгүй |
| `settings.idle.live-status.idle-for-seconds` | Idle for {seconds} seconds | Бездействует {seconds} секунд | {seconds} секунд хүдэлгөөнгүй |
| `settings.idle.live-status.inhibit-reason-external` | external source | Внешний источник | гадаада эхи үүсэбэри |
| `settings.idle.live-status.inhibited` | Inhibited: {inhibitors} | Заблокировано: {inhibitors} | Хориглогдоо: {inhibitors} |

## `settings.notifications.filter`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.notifications.filter.add` | Add Filter | Добавить фильтр | Шүүлтүүр нэмэхэ |
| `settings.notifications.filter.add-title` | Add Notification Filter | Добавить фильтр уведомлений | Мэдээсэлэй шүүлтүүр нэмэхэ |
| `settings.notifications.filter.allow-permanent` | Allow permanent | Разрешить постоянные | Байнгын зүбшөөхэ |
| `settings.notifications.filter.allowed-urgencies-label` | Allowed urgencies | Разрешённые уровни срочности | Зүбшөөгдэһэн яаралтай байдалнууд |
| `settings.notifications.filter.bypass-dnd` | Bypass Do Not Disturb | Обходить режим «Не беспокоить» | «Бү һаад хэ» тойрохо |
| `settings.notifications.filter.flag.dnd-bypass` | DND bypass | обход «Не беспокоить» | «Бү һаад хэ» тойрохо |
| `settings.notifications.filter.flag.history` | history | история | түүхэ |
| `settings.notifications.filter.flag.permanent` | permanent | постоянное | байнгын |
| `settings.notifications.filter.flag.sound` | sound | звук | абяан |
| `settings.notifications.filter.flag.toast` | toast | toast | түргэн мэдээсэл |
| `settings.notifications.filter.flags-label` | When matched | При совпадении | Таараха үедэ |
| `settings.notifications.filter.match-content-label` | Content Regex | Регулярное выражение для текста | Агуулгын regex |
| `settings.notifications.filter.match-content-placeholder` | Regex pattern to match summary or body… | Шаблон регулярного выражения для заголовка или текста… | Гаршаг али бэеые таарулха regex загбар… |
| `settings.notifications.filter.match-label` | App | Приложение | Программа |
| `settings.notifications.filter.match-placeholder` | App name, desktop entry, or category… | Название приложения, ярлык или категория… | Программын нэрэ, desktop бэшэлгэ, али категори… |
| `settings.notifications.filter.override-duration` | Override duration | Переопределить длительность | Үргэлжэлхэ сагые һэлгэхэ |
| `settings.notifications.filter.play-sound` | Play sound | Воспроизвести звук | Абяан наадуулха |
| `settings.notifications.filter.save-history` | Save to history | Сохранить в историю | Түүхэдэ хадгалха |
| `settings.notifications.filter.show-toast` | Show toast | Показать toast | Түргэн мэдээсэл харуулха |
| `settings.notifications.filter.summary` | {match} · {flags} | {match} · {flags} | {match} · {flags} |
| `settings.notifications.filter.summary-blocked` | {match} · blocked | {match} · заблокировано | {match} · хаагдаһан |
| `settings.notifications.filter.summary-disabled` | {match} · disabled | {match} · отключено | {match} · унтараагдаһан |
| `settings.notifications.filter.unnamed` | Unnamed filter | Безымянный фильтр | Нэрэгүй шүүлтүүр |

## `settings.palette-inspector.copied`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.palette-inspector.copied` | Copied {value} | Скопировано {value} | {value} хуулбарилагдаа |

## `settings.palette-inspector.copy-failed`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.palette-inspector.copy-failed` | Could not copy the color to the clipboard. | Не удалось сохранить цвет в буфер обмена. | Үнгые түр һанаанда хуулбарилжа шадабагүй. |

## `settings.palette-inspector.copy-hex`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.palette-inspector.copy-hex` | Copy hex value | Копировать HEX-код | Hex утые хуулбарилха |

## `settings.palette-inspector.copy-name`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.palette-inspector.copy-name` | Copy color name | Копировать имя цвета | Үнгын нэрэ хуулбарилха |

## `settings.palette-inspector.description`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.palette-inspector.description` | Template colors in {mode} mode. | Шаблонные цвета в режиме {mode} | {mode} гурим дахи загбарай үнгэнүүд. |

## `settings.palette-inspector.empty`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.palette-inspector.empty` | No matching colors. | Подходящие цвета не найдены | Таараха үнгэ үгы. |

## `settings.palette-inspector.filter-all`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.palette-inspector.filter-all` | All Colors | Все цвета | Бүхы үнгэнүүд |

## `settings.palette-inspector.filter-terminal`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.palette-inspector.filter-terminal` | Terminal | Терминал | Терминал |

## `settings.palette-inspector.search-placeholder`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.palette-inspector.search-placeholder` | Search color names or hex values... | Поиск по названиям цветов или HEX-кодам... | Үнгын нэрэ али hex утануудые бэдэрхэ... |

## `settings.palette-inspector.terminal-number`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.palette-inspector.terminal-number` | {number} · ANSI {index} | {number} · ANSI {index} | {number} · ANSI {index} |

## `settings.palette-inspector.title`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.palette-inspector.title` | Palette Inspector | Инспектор палитры | Палитра шалгагша |

## `settings.plugins.browse-store`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.plugins.browse-store` | Browse Plugins | Просмотр плагинов | Плагинуудые хараха |

## `settings.plugins.panels`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.plugins.panels.layer.description` | Layer-shell layer used when the panel is floating; Follow uses the shell's floating panel layer | Слой Layer Shell, используемый для плавающей панели. Follow использует слой плавающей панели, заданный оболочкой. | Самбар хүбөөрэ байхада хэрэглэгдэхэ layer-shell давхарга; «Дахаха» гэхэдэ оболочкын хүбөөрэ самбарай давхарга хэрэглэгдэнэ |
| `settings.plugins.panels.layer.label` | Layer | Слой | Давхарга |
| `settings.plugins.panels.open-near-click.description` | When opened by clicking its bar widget, open the panel next to the widget instead of at its Position | При открытии нажатием на виджет панели открывать окно выбора обоев рядом с виджетом, а не в заданной позиции | Самбарай виджет дээрэ дарахада самбарые Байрлалдань бэшэ, виджедэй хажууда нээхэ |
| `settings.plugins.panels.open-near-click.label` | Open Near Clicked Widget | Открывать рядом с нажатым виджетом | Дарагдаһан виджедэй хажууда нээхэ |
| `settings.plugins.panels.placement.description` | Attach the panel to the bar or float it near the bar edge | Прикрепить к панели или оставить её плавающей у края | Самбарые самбарта залгаха, али самбарай хизаарай дэргэдэ хүбөөрэ байлгаха |
| `settings.plugins.panels.placement.label` | Placement | Расположение | Байрлуулга |
| `settings.plugins.panels.position.description` | Floating: where the panel sits on screen; Follow Bar keeps it near the bar. Attached: a position along the bar's edge aligns it to that end of the bar | Плавающая: положение панели на экране; «Следовать за панелью» размещает её рядом с панелью. Прикреплённая: выбранное положение вдоль края панели выравнивает её по соответствующему краю панели | Хүбөөрэ: самбар дэлгэсэй хаана байха; «Самбар дахаха» — самбарай дэргэдэ байлгана. Залгаатай: самбарай хизаар дагуу байрлал самбарые тэрэ захада тааруулна |
| `settings.plugins.panels.position.label` | Position | Позиция | Байрлал |

## `settings.plugins.plugins`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.plugins.plugins.configure` | Configure | Настроить | Тохируулха |
| `settings.plugins.plugins.delete-confirm-desc` | This plugin will be uninstalled and removed from disk. | Этот плагин будет удален и убран с диска. | Энэ плагин усадхагдажа, дискһээ абагдаха. |
| `settings.plugins.plugins.deprecated` | deprecated | Устаревший | хуушарһан |
| `settings.plugins.plugins.empty` | No enabled plugins. | Нет включенных плагинов. | Аһаагдаһан плагин үгы. |
| `settings.plugins.plugins.held-back` | older version | старая версия | хуушан хубилбари |
| `settings.plugins.plugins.held-back-hint` | v{version} needs plugin API {required}; this Noctalia supports up to {current}. Upgrade Noctalia to get it. | v{version} требует API плагинов {required}; эта сборка Noctalia поддерживает API только до {current}. Обновите Noctalia, чтобы получить её. | v{version} плагинай API {required} хэрэгтэй; энэ Noctalia {current} хүрэтэр дэмжэнэ. Абахын тула Noctalia шэнэлэгты. |
| `settings.plugins.plugins.incompatible-plugin-api` | incompatible plugin API | несовместимый API плагинов | таарахагүй плагинай API |
| `settings.plugins.plugins.remove` | Remove plugin | Удалить плагин | Плагин абаха |
| `settings.plugins.plugins.requires` | Requires: {dependencies} | Требуются: {dependencies} | Хэрэгтэй: {dependencies} |
| `settings.plugins.plugins.search-empty` | No plugins match "{query}". | Нет плагинов, соответствующих «{query}». | "{query}" гэһэндэ таараха плагин үгы. |
| `settings.plugins.plugins.search-placeholder` | Search installed plugins | Поиск установленных плагинов | Һуулгагдаһан плагинуудые бэдэрхэ |
| `settings.plugins.plugins.update-all` | Update all ({count}) | Обновить все ({count}) | Бүгэдые шэнэлхэ ({count}) |
| `settings.plugins.plugins.update-available` | update available | Доступно обновление | шэнэлэлгэ бии |
| `settings.plugins.plugins.update-to` | update to {version} | Обновить до {version} | {version} болгон шэнэлхэ |

## `settings.plugins.settings`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.plugins.settings.empty` | No settings available. | Настройки недоступны | Тохиргоо үгы. |

## `settings.plugins.sources`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.plugins.sources.add` | Add Source | Добавить источник | Эхи үүсэбэри нэмэхэ |
| `settings.plugins.sources.add-title` | Add Plugin Source | Добавить источник плагинов | Плагинай эхи үүсэбэри нэмэхэ |
| `settings.plugins.sources.auto-update` | Auto-Update Plugins | Авто-обновление плагинов | Плагинуудые автоматаар шэнэлхэ |
| `settings.plugins.sources.auto-update-desc` | Check enabled sources for new versions in the background and keep installed plugins current | Проверять обновления из включенных источников в фоновом режиме и поддерживать плагины в актуальном состоянии | Аһаагдаһан эхи үүсэбэринүүдые шэнэ хубилбаринуудта ара талада шалгажа, һуулгагдаһан плагинуудые шэнэ байлгаха |
| `settings.plugins.sources.edit` | Edit source | Настроить источник | Эхи үүсэбэри заһаха |
| `settings.plugins.sources.edit-title` | Edit plugin source | Настроить источник плагинов | Плагинай эхи үүсэбэри заһаха |
| `settings.plugins.sources.empty` | No sources configured. | Источники не настроены | Эхи үүсэбэри тохируулагдаагүй. |
| `settings.plugins.sources.errors.duplicate-name` | A source with this ID already exists. | Источник с таким ID уже существует | Иимэ ID-тай эхи үүсэбэри урдаһаань бии. |
| `settings.plugins.sources.errors.invalid-name` | Source ID must use letters, digits, '.', '_' or '-', starting with a letter or digit. | ID источника должен состоять из букв, цифр, символов «.», «_» или «-» и начинаться с буквы или цифры. | Эхи үүсэбэриин ID үзэг, тоо, '.', '_' али '-' хэрэглэжэ, үзэг али тооһоо эхилхэ ёһотой. |
| `settings.plugins.sources.errors.location-required` | Source location is required. | Необходимо указать расположение источника | Эхи үүсэбэриин байдаг газар хэрэгтэй. |
| `settings.plugins.sources.kind.git` | Git | Git | Git |
| `settings.plugins.sources.kind.path` | Path | Путь | Зам |
| `settings.plugins.sources.kind-label` | Kind | Тип | Түхэл |
| `settings.plugins.sources.location-placeholder-git` | https://github.com/me/noctalia-plugins | https://github.com/me/noctalia-plugins | https://github.com/me/noctalia-plugins |
| `settings.plugins.sources.location-placeholder-path` | ~/dev/noctalia-plugins | ~/dev/noctalia-plugins | ~/dev/noctalia-plugins |
| `settings.plugins.sources.name-label` | Source ID | ID источника | Эхи үүсэбэриин ID |
| `settings.plugins.sources.name-placeholder` | my-plugins | my-plugins | my-plugins |
| `settings.plugins.sources.precedence-hint` | Lower sources override higher ones when they offer the same plugin. | Источники, расположенные ниже, имеют приоритет над высшими при совпадении плагинов. | Нэгэ плагин һанал болгоходонь доодо эхи үүсэбэринүүд дээдэнүүдээ дараха. |
| `settings.plugins.sources.remove` | Remove source | Удалить источник | Эхи үүсэбэри абаха |
| `settings.plugins.sources.title` | Sources | Источники | Эхи үүсэбэринүүд |
| `settings.plugins.sources.update` | Update source | Обновить | Эхи үүсэбэри шэнэлхэ |

## `settings.plugins.store`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.plugins.store.add` | Add to Noctalia | Добавить в Noctalia | Noctalia-да нэмэхэ |
| `settings.plugins.store.back-to-catalog` | Back to the plugin catalog | Вернуться в каталог плагинов | Плагинуудай каталог руу бусаха |
| `settings.plugins.store.empty` | No plugins found | Плагины не найдены | Плагин олдобогүй |
| `settings.plugins.store.held-back` | Older version | Старая версия | Хуушан хубилбари |
| `settings.plugins.store.held-back-hint` | Installs v{version} for plugin API {resolved}. The newest v{latest} needs plugin API {latestRequired}; this Noctalia supports up to {current}. | Устанавливает v{version} для API плагинов {resolved}. Последняя версия v{latest} требует API плагинов {latestRequired}; эта сборка Noctalia поддерживает API только до {current}. | Плагинай API {resolved}-да v{version} һуулгана. Эгээл шэнэ v{latest} плагинай API {latestRequired} хэрэгтэй; энэ Noctalia {current} хүрэтэр дэмжэнэ. |
| `settings.plugins.store.incompatible` | Incompatible | Несовместим | Таарахагүй |
| `settings.plugins.store.incompatible-hint` | Needs plugin API {required}; this Noctalia supports {oldest}–{current}. | Требуется API плагинов {required}; эта сборка Noctalia поддерживает {oldest}–{current}. | Плагинай API {required} хэрэгтэй; энэ Noctalia {oldest}–{current} дэмжэнэ. |
| `settings.plugins.store.installed` | Installed | Установлено | Һуулгагдаһан |
| `settings.plugins.store.loading` | Loading catalog… | Загрузка каталога… | Каталог татажа байна… |
| `settings.plugins.store.no-readme` | No description available. | Описание недоступно | Тайлбари үгы. |
| `settings.plugins.store.not-listed` | Not listed | Нет в списке | Жагсаалтада үгы |
| `settings.plugins.store.open-page` | Open plugin page on noctalia.dev | Открыть страницу плагина на noctalia.dev | noctalia.dev дээрэ плагинай хуудаһа нээхэ |
| `settings.plugins.store.open-source` | Open plugin source repository | Открыть репозиторий исходного кода плагина | Плагинай эхи код агуулаха репозитори нээхэ |
| `settings.plugins.store.recommend` | Recommend | Рекомендовать | Зүбшөөхэ |
| `settings.plugins.store.recommendation-error` | The change was not confirmed. Your previous recommendation is unchanged. Retry the same change to reconcile it. | Изменение не подтверждено. Предыдущая рекомендация осталась без изменений. Повторите попытку, чтобы применить это изменение | Хубилалта баталагдабагүй. Урдахи зүбшөөлгэтнай хубилаагүй. Тааруулхын тула мүнөө хубилалтаа дахин туршагты. |
| `settings.plugins.store.recommendation-not-recommendable` | This plugin cannot accept this recommendation. | Плагин не может принять такую рекомендацию | Энэ плагин энэ зүбшөөлгые абажа шадахагүй. |
| `settings.plugins.store.recommendation-pending` | Sending recommendation… | Отправка рекомендации… | Зүбшөөлгэ эльгээжэ байна… |
| `settings.plugins.store.recommendation-protocol-error` | The service returned an unexpected response. Your previous recommendation is unchanged. | Сервис вернул неожиданный ответ. Предыдущая рекомендация осталась без изменений | Сервис гэнтын харюу бусааба. Урдахи зүбшөөлгэтнай хубилаагүй. |
| `settings.plugins.store.recommendation-rate-limited` | Too many requests. Wait before retrying this change. | Слишком много запросов. Подождите, прежде чем повторить изменение | Хэтэ олон асуулта. Энэ хубилалтые дахин туршахаһаа урид хүлеэгты. |
| `settings.plugins.store.recommendation-retry` | Retry recommendation change | Повторить изменение рекомендации | Зүбшөөлгын хубилалтые дахин туршаха |
| `settings.plugins.store.recommendation-state-error` | Recommendation state could not be read or saved. Check state.toml before retrying. | Не удалось прочитать или сохранить состояние рекомендации. Проверьте state.toml перед повторной попыткой | Зүбшөөлгын байдал уншагдабагүй али хадгалагдабагүй. Дахин туршахаһаа урид state.toml шалгагты. |
| `settings.plugins.store.recommendation-unavailable` | Recommendations are temporarily unavailable. Your previous recommendation is unchanged. You can retry shortly. | Рекомендации временно недоступны. Предыдущая рекомендация осталась без изменений. Повторите попытку позже | Зүбшөөлгэнүүд түр зуура хүрэмжэгүй. Урдахи зүбшөөлгэтнай хубилаагүй. Удангүй дахин туршажа болоно. |
| `settings.plugins.store.remove-recommendation` | Remove recommendation | Удалить рекомендацию | Зүбшөөлгэ абаха |
| `settings.plugins.store.results-count` | {count} plugins | {count} плагинов | {count} плагин |
| `settings.plugins.store.search-placeholder` | Search plugins… | Поиск плагинов... | Плагинуудые бэдэрхэ… |
| `settings.plugins.store.sort-added-at-asc` | Sort by date added (oldest first) | Сортировать по дате добавления (сначала старые) | Нэмэгдэһэн үдэрөөр илгаха (хуушанһаа) |
| `settings.plugins.store.sort-added-at-desc` | Sort by date added (newest first) | Сортировать по дате добавления (сначала новые) | Нэмэгдэһэн үдэрөөр илгаха (шэнэһээ) |
| `settings.plugins.store.sort-most-recommended` | Most recommended | Самые рекомендуемые | Эгээл олоор зүбшөөгдэһэн |
| `settings.plugins.store.sort-trending` | Trending | Популярная | Мүнөө алдартай |
| `settings.plugins.store.sort-updated-at-asc` | Sort by date updated (oldest first) | Сортировать по дате обновления (сначала старые) | Шэнэлэгдэһэн үдэрөөр илгаха (хуушанһаа) |
| `settings.plugins.store.sort-updated-at-desc` | Sort by date updated (newest first) | Сортировать по дате обновления (сначала новые) | Шэнэлэгдэһэн үдэрөөр илгаха (шэнэһээ) |
| `settings.plugins.store.source-all` | All sources | Все | Бүхы эхи үүсэбэринүүд |
| `settings.plugins.store.title` | Plugin Store | Магазин плагинов | Плагинай дэлгүүр |

## `settings.schema.accessibility`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.schema.accessibility.high-contrast.description` | Increase contrast by pushing surface and background colors towards extreme values | Увеличьте контрастность, приблизив цвета поверхности и фона к экстремальным значениям | Гадаргын ба дэбисхэрэй үнгэнүүдые хизаарай утанууд руу түлхижэ, ялгаа ехэдхэхэ |
| `settings.schema.accessibility.high-contrast.label` | High Contrast | Высокий контраст | Үндэр ялгаа |

## `settings.schema.appearance`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.schema.appearance.animation-speed.description` | Speed multiplier for all animations | Множитель скорости для всех анимаций | Бүхы анимацинуудай хурдын коэффициент |
| `settings.schema.appearance.animation-speed.label` | Animation Speed | Скорость анимации | Анимациин хурдан |
| `settings.schema.appearance.animations.description` | Enable or disable UI animations | Включить или отключить анимацию интерфейса | Интерфейсын анимацинуудые аһааха али унтарааха |
| `settings.schema.appearance.animations.label` | Animations | Анимации | Анимацинууд |
| `settings.schema.appearance.app-icon-color.description` | Shared palette color for components with Colorize App Icons enabled | Общий цвет палитры для компонентов при включённой настройке «Раскрашивать значки приложений» | «Программын тэмдэгүүдые будаха» аһаатай бүрэлдэхүүнүүдтэ хамта палитрын үнгэ |
| `settings.schema.appearance.app-icon-color.label` | App Icon Color | Цвет значка приложения | Программын тэмдэгэй үнгэ |
| `settings.schema.appearance.app-icon-colorize.description` | Recolor application icons across the shell to match the active palette | Перекрасить значки приложений в оболочке в соответствии с активной палитрой | Оболочко соохи программануудай тэмдэгүүдые идэбхитэй палитрада тааруулжа дахин будаха |
| `settings.schema.appearance.app-icon-colorize.label` | Colorize App Icons | Раскрасить значки приложений | Программын тэмдэгүүдые будаха |
| `settings.schema.appearance.builtin-palette.description` | Choose a palette from the bundled catalog | Выберите палитру из встроенного набора | Суурилагдаһан каталогһоо палитра шэлэхэ |
| `settings.schema.appearance.button-borders.description` | Draw outlines around buttons throughout the shell | Рисовать контуры вокруг кнопок | Оболочко соо тобшонуудай эргэн тойронь хүреэ зураха |
| `settings.schema.appearance.button-borders.label` | Button Borders | Кнопки | Тобшонуудай хүреэ |
| `settings.schema.appearance.card-borders.description` | Draw outlines around section cards inside panels and the settings window | Рисовать контуры вокруг карточек разделов внутри панелей и окон настроек | Самбарнууд ба тохиргоонуудай сонхо доторхи хэһэгэй карточкануудай эргэн тойронь хүреэ зураха |
| `settings.schema.appearance.card-borders.label` | Card Borders | Карты | Карточкануудай хүреэ |
| `settings.schema.appearance.community-palette.description` | Choose a palette from the community catalog | Выберите палитру из набора сообщества | Олон нийтын каталогһоо палитра шэлэхэ |
| `settings.schema.appearance.community-palette.label` | Community Palette | Палитра сообщества | Олон нийтын палитра |
| `settings.schema.appearance.community-palette.search-placeholder` | Search palettes… | Поиск палитр… | Палитранууд бэдэрхэ… |
| `settings.schema.appearance.corner-roundness.description` | Scale corner radius across shell UI containers and controls | Масштаб радиуса углов во всех контейнерах и элементах управления оболочки | Оболочкын интерфейсэй савануудай ба удирдалгын элементнүүдэй булангай радиус масштаблаха |
| `settings.schema.appearance.corner-roundness.label` | Corner Roundness | Скругление углов | Булангай бүмбэгэр |
| `settings.schema.appearance.custom-palette.description` | Choose a palette from ~/.config/noctalia/palettes/ | Выберите палитру из ~/.config/noctalia/palettes/ | ~/.config/noctalia/palettes/ хабтаһанһаа палитра шэлэхэ |
| `settings.schema.appearance.custom-palette.search-placeholder` | Search custom palettes… | Поиск пользовательских палитр… | Өөрын палитранууд бэдэрхэ… |
| `settings.schema.appearance.export-wallpaper-palette.button` | Save as Custom Palette | Сохранить как пользовательскую палитру | Өөрын палитра болгон хадгалха |
| `settings.schema.appearance.export-wallpaper-palette.description` | Save the current wallpaper-generated palette as a reusable custom palette file | Сохранить текущую палитру обоев как файл пользовательской палитры для дальнейшего использования | Дэбисхэр зурагһаа үүсэгдэһэн мүнөөнэй палитрые дахин хэрэглэгдэхэ өөрын палитрын файл болгон хадгалха |
| `settings.schema.appearance.export-wallpaper-palette.label` | Export Wallpaper Palette | Экспорт палитры обоев | Дэбисхэр зурагай палитра экспортлохо |
| `settings.schema.appearance.font-family.description` | Font family for the shell interface | Семейство шрифтов для интерфейса оболочки | Оболочкын интерфейсэй үзэгэй хэб |
| `settings.schema.appearance.font-family.label` | Font Family | Семейство шрифтов | Үзэгэй хэб |
| `settings.schema.appearance.font-scale.description` | Make all shell text larger or smaller without changing icons or spacing |  | Тэмдэгүүд ба зайнуудые хубилгангүй, оболочкын бүхы текстые томо али бага болгохо |
| `settings.schema.appearance.font-scale.label` | Font Scale |  | Үзэгэй масштаб |
| `settings.schema.appearance.global-shadow-alpha.description` | Global surface shadow opacity | Непрозрачность глобальной тени поверхностей | Гадаргануудай һүүдэрэй юрэнхы тунгалаг |
| `settings.schema.appearance.global-shadow-direction.description` | Direction the shadow is cast from surfaces | Направление тени, отбрасываемой поверхностями | Гадарганууд һүүдэр ямар зүгһөө унагаана |
| `settings.schema.appearance.input-borders.description` | Draw outlines around text fields and other inputs throughout the shell | Рисовать контуры вокруг элементов ввода | Оболочко соо текстын талбаринууд ба бусад оруулгын элементнүүдэй эргэн тойронь хүреэ зураха |
| `settings.schema.appearance.input-borders.label` | Input Borders | Элементы ввода | Оруулгын талбаринуудай хүреэ |
| `settings.schema.appearance.language.description` | Override automatic locale detection | Переопределить автоматическое определение локали | Локаль автоматаар элирүүлхые дараха |
| `settings.schema.appearance.language.label` | Language | Язык | Хэлэн |
| `settings.schema.appearance.palette-inspector.button` | Inspect Colors | Просмотр цветов | Үнгэнүүдые шалгаха |
| `settings.schema.appearance.palette-inspector.description` | View template color names, swatches, and hex values for the active palette | Просмотр названий цветов, образцов и HEX-кодов активной палитры | Идэбхитэй палитрын загбарай үнгэнүүдэй нэрэнүүд, жэшээнүүд ба hex утануудые хараха |
| `settings.schema.appearance.palette-inspector.label` | Palette Inspector | Инспектор палитры | Палитра шалгагша |
| `settings.schema.appearance.palette-source.description` | Where to derive the color palette from | Откуда взять цветовую палитру | Үнгын палитрые юунһээ гаргаха |
| `settings.schema.appearance.palette-source.label` | Palette Source | Источник палитры | Палитрын эхи үүсэбэри |
| `settings.schema.appearance.popup-borders.description` | Draw outlines around popups and dropdowns | Рисовать контуры вокруг всплывающих и выпадающих меню | Гэнтын сонхонууд ба унадаг жагсаалтануудай эргэн тойронь хүреэ зураха |
| `settings.schema.appearance.popup-borders.label` | Popup Borders | Всплывающие меню | Гэнтын сонхонуудай хүреэ |
| `settings.schema.appearance.popup-shadows.description` | Draw drop shadows behind popups and dropdowns | Отображать тень для всплывающих и выпадающих меню | Гэнтын сонхонууд ба унадаг жагсаалтануудай саана һүүдэр зураха |
| `settings.schema.appearance.popup-shadows.label` | Popup Shadows | Тени всплывающих меню | Гэнтын сонхонуудай һүүдэр |
| `settings.schema.appearance.pure-black-dark.description` | Anchor dark surfaces to true black, preventing banding on OLED panels (dark mode only) | Привязка темных поверхностей к истинно черному цвету предотвращает появление полос на OLED-панелях (только для темной темы) | Харанхы гадаргануудые жэнхэни хара болгожо, OLED дэлгэсэдэ шатата үнгэ гаргахагүй (зүгөөр харанхы гуримда) |
| `settings.schema.appearance.pure-black-dark.label` | Pure Black | Чистый черный цвет | Жэнхэни хара |
| `settings.schema.appearance.shell-theme-mode.description` | Pin Noctalia's own light or dark mode; Follow keeps it in sync with Theme Mode | Закрепить светлый или тёмный режим Noctalia. Вариант "Следовать" синхронизирует его с общим режимом темы | Noctalia-гай өөрын гэгээн али харанхы гуримые тогтоохо; «Дахаха» — Темын гуримтай таарулна |
| `settings.schema.appearance.shell-theme-mode.label` | Shell Theme Mode | Режим темы Noctalia | Оболочкын темын гурим |
| `settings.schema.appearance.show-close-buttons.description` | Show close buttons on panels, notification toasts, popups, dialogs, and the settings window | Показывать кнопки закрытия на панелях, уведомлениях, всплывающих окнах, диалогах и окне настроек | Самбарнууд, түргэн мэдээсэлнүүд, гэнтын сонхонууд, харилсаанай сонхонууд ба тохиргоонуудай сонхо дээрэ хааха тобшонуудые харуулха |
| `settings.schema.appearance.show-close-buttons.label` | Show Close Buttons | Показывать кнопки закрытия | Хааха тобшонуудые харуулха |
| `settings.schema.appearance.sync-color-scheme.description` | Set the system dark/light preference read by browsers and other apps to follow Theme Mode | Настроить системную светлую или тёмную тему в соответствии с режимом темы | Браузернуудай ба бусад программануудай уншадаг системын харанхы/гэгээн дуратайе Темын гуримда дахуулха |
| `settings.schema.appearance.sync-color-scheme.label` | Sync App Color Scheme | Синхронизовать цветовую схему приложения | Программануудай үнгын схемэ таарулха |
| `settings.schema.appearance.terminal-colors.description` | Palette matches terminal colors to the wallpaper; Standard keeps red, green and yellow recognizable | Палитра подбирает цвета терминала в соответствии с обоями; стандартная палитра сохраняет узнаваемые красный, зелёный и жёлтый цвета | «Палитра» — терминалай үнгэнүүдые дэбисхэр зурагта таарулна; «Стандарт» — улаан, ногоон, шара үнгэнүүдые танигдахаар үлөөнэ |
| `settings.schema.appearance.terminal-colors.label` | Terminal Colors | Цвета терминала | Терминалай үнгэнүүд |
| `settings.schema.appearance.theme-mode.description` | Choose Dark, Light, or Auto based on time of day; also applies to apps through templates | Выберите тёмный, светлый или автоматический режим в зависимости от времени суток; также распространяется на приложения из шаблонов | Харанхы, Гэгээн, али үдэрэй сагһаа дулдыдаха Авто шэлэхэ; загбарнуудаар программануудта мүн хэрэглэгдэнэ |
| `settings.schema.appearance.theme-mode.label` | Theme Mode | Режим темы | Темын гурим |
| `settings.schema.appearance.ui-scale.description` | Scale the entire interface up or down | Увеличить или уменьшить весь интерфейс | Интерфейсые бүхыдөө томо али бага болгохо |
| `settings.schema.appearance.ui-scale.label` | UI Scale | Масштаб интерфейса | Интерфейсэй масштаб |
| `settings.schema.appearance.wallpaper-generation-scheme.description` | Choose how wallpaper colors are converted into a palette | Выберите, как цвета обоев преобразуются в палитру | Дэбисхэр зурагай үнгэнүүдые палитра болгон яажа хубилгахые шэлэхэ |
| `settings.schema.appearance.wallpaper-generation-scheme.label` | Wallpaper Generation Scheme | Схема получения палитры из обоев | Дэбисхэр зурагһаа палитра үүсхэлгын схемэ |

## `settings.schema.backdrop`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.schema.backdrop.blur-intensity.description` | Blur intensity of the backdrop | Интенсивность размытия фона | Арын дэбисхэрэй бүдэгэй хүсэ |
| `settings.schema.backdrop.blur-intensity.label` | Blur Intensity | Интенсивность размытия | Бүдэгэй хүсэ |
| `settings.schema.backdrop.enabled.description` | Enable the backdrop | Включить фон | Арын дэбисхэр аһааха |
| `settings.schema.backdrop.tint-intensity.description` | Tint intensity of the backdrop | Интенсивность оттенка фона | Арын дэбисхэрэй үнгэлэлгын хүсэ |
| `settings.schema.backdrop.tint-intensity.label` | Tint Intensity | Интенсивность оттенка | Үнгэлэлгын хүсэ |

## `settings.schema.bar`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.schema.bar.auto-hide.description` | Off keeps the bar visible; On hides it until you move the pointer to the screen edge; Smart shows the bar on an empty workspace and hides it when windows are open | «Выкл» - панель всегда видима; «Вкл» - скрывает её, пока указатель не подведён к краю экрана; «Умный» - показывает панель на пустом рабочем пространстве и скрывает при открытых окнах | «Унтарааха» — самбар хододоо харагдана; «Аһааха» — курсорые дэлгэсэй хизаар руу асаратар нюугдана; «Ухаалаг» — хоосон ажалта дайда дээрэ самбарые харуулжа, сонхонууд нээлтэй үедэ нюуна |
| `settings.schema.bar.auto-hide-delay.description` | Wait this many milliseconds after the pointer leaves before hiding the bar; 0 hides immediately (On mode only) | Задержка в миллисекундах перед скрытием панели после ухода указателя; 0 — скрывать сразу (только в режиме «Вкл.») | Курсор гараһан хойно самбарые нюухаһаа урид энэ хэды миллисекунд хүлеэхэ; 0 — тэрэ дороо нюуха («Аһааха» гуримда) |
| `settings.schema.bar.auto-hide-delay.label` | Auto-Hide Delay | Задержка автоскрытия | Автоматаар нюухын хүлеэлгэ |
| `settings.schema.bar.auto-hide-reserve-space.description` | With auto-hide or smart auto-hide, reserve layout only while the bar is visible so hidden windows use the full screen | При автоматическом или интеллектуальном скрытии резервировать место в макете только пока панель видна, чтобы скрытые окна могли использовать весь экран. | Автоматаар нюуха али ухаалаг нюуха гуримда самбар харагдажа байхада зүгөөр зай нөөсэлжэ, нюугдаһан үедэнь сонхонууд бүтэн дэлгэс эзэлхэ |
| `settings.schema.bar.auto-hide-reserve-space.label` | Reserve Space While Visible | Резервировать место, пока панель видна | Харагдажа байхада зай нөөсэлхэ |
| `settings.schema.bar.background-opacity.description` | Background opacity of the bar | Непрозрачность фона панели | Самбарай дэбисхэрэй тунгалаг |
| `settings.schema.bar.border.description` | Color role for the bar outline; fixed hex colors are also supported | Цвет контура панели; также поддерживаются фиксированные HEX-цвета | Самбарай хүреэгэй үнгын үүргэ; тогтомол hex үнгэнүүд мүн дэмжэгдэнэ |
| `settings.schema.bar.border-width.description` | Inside outline width for the bar | Внутренняя ширина контура панели | Самбарай дотоодо хүреэгэй үргэн |
| `settings.schema.bar.capsule-border.description` | Default capsule outline color role; fixed hex colors are also supported | Цвет контура капсулы по умолчанию; также поддерживаются фиксированные HEX-цвета | Капсулын хүреэгэй анханай үнгын үүргэ; тогтомол hex үнгэнүүд мүн дэмжэгдэнэ |
| `settings.schema.bar.capsule-border.label` | Capsule Border | Граница капсулы | Капсулын хүреэ |
| `settings.schema.bar.capsule-border-width.description` | Thickness of the capsule outline in pixels; only drawn when a capsule border color is set | Толщина контура капсулы в пикселях; рисуется, только если задан цвет границы капсулы | Капсулын хүреэгэй зузаан, пикселээр; капсулын хүреэгэй үнгэ тохируулагдаһан хадаа зурагдаха |
| `settings.schema.bar.capsule-border-width.label` | Capsule Border Width | Ширина границы капсулы | Капсулын хүреэгэй үргэн |
| `settings.schema.bar.capsule-fill.description` | Default capsule background color role; fixed hex colors are also supported | Цвет фона капсулы по умолчанию; также поддерживаются фиксированные HEX-цвета | Капсулын дэбисхэрэй анханай үнгын үүргэ; тогтомол hex үнгэнүүд мүн дэмжэгдэнэ |
| `settings.schema.bar.capsule-fill.label` | Capsule Fill | Заливка капсулы | Капсулын дүүргэлгэ |
| `settings.schema.bar.capsule-foreground.description` | Default icon and label color role inside capsules; fixed hex colors are also supported | Цвет значка и метки по умолчанию внутри капсул; также поддерживаются фиксированные HEX-цвета | Капсулануудай доторхи тэмдэгэй ба бэшэгэй анханай үнгын үүргэ; тогтомол hex үнгэнүүд мүн дэмжэгдэнэ |
| `settings.schema.bar.capsule-foreground.label` | Capsule Foreground | Передний план капсулы | Капсулын урда үнгэ |
| `settings.schema.bar.capsule-opacity.description` | Opacity of widget capsule backgrounds | Непрозрачность фона капсулы виджетов | Виджетнүүдэй капсулануудай дэбисхэрэй тунгалаг |
| `settings.schema.bar.capsule-opacity.label` | Capsule Opacity | Непрозрачность капсулы | Капсулын тунгалаг |
| `settings.schema.bar.capsule-padding.description` | Padding inside widget capsules | Внутренний отступ в капсулах виджетов | Виджетнүүдэй капсулануудай дотоодо зай |
| `settings.schema.bar.capsule-padding.label` | Capsule Padding | Отступ капсулы | Капсулын дотоодо зай |
| `settings.schema.bar.capsule-radius.description` | Default corner radius for widget capsules, workspace pills, and taskbar workspace groups; leave blank for automatic pill shape, or set 0 for square corners | Радиус углов по умолчанию для капсул виджетов, ячеек рабочих пространств и групп панели задач; оставьте пустым для автоматической формы плашек или укажите 0 для квадратных углов | Виджетнүүдэй капсуланууд, ажалта дайдануудай таблетканууд ба даалгабари самбарай ажалта дайдануудай бүлэгүүдэй анханай булангай радиус; автоматаар таблетка хэлбэридэ хоосон орхигты, дүрбэлжэн булангуудта 0 табигты |
| `settings.schema.bar.capsule-radius.label` | Capsule Radius | Радиус капсулы | Капсулын радиус |
| `settings.schema.bar.capsule-thickness.description` | Capsule size across the bar as a fraction of the bar thickness (1.0 fills the bar) | Размер капсулы поперёк панели как доля от толщины панели (1.0 — капсула заполняет панель целиком) | Самбарай зузаанай хубиар капсулын самбар хүндэлэн хэмжээ (1.0 — самбарые дүүргэнэ) |
| `settings.schema.bar.capsule-thickness.label` | Capsule Thickness | Толщина капсулы | Капсулын зузаан |
| `settings.schema.bar.center-widgets.description` | Widgets in the center of the bar | Виджеты в центре панели | Самбарай голдохи виджетнүүд |
| `settings.schema.bar.center-widgets.label` | Center Widgets | Виджеты по центру | Голдохи виджетнүүд |
| `settings.schema.bar.compositor-blur.description` | Allow the compositor to blur behind this bar when the background effect protocol is available | Разрешить композитору размывать область за этой панелью, если доступен протокол фоновых эффектов | Дэбисхэрэй эффектын протокол хүрэмжэтэй үедэ композиторто энэ самбарай саана бүдэг болгохые зүбшөөхэ |
| `settings.schema.bar.compositor-blur.label` | Compositor Blur | Размытие композитором | Композиторой бүдэг |
| `settings.schema.bar.concave-edge-corners.description` | Carve concave notches into two of the bar's corners (requires Edge Margin to be 0); with Ends Margin at 0, the corners on the bar's inner edge are carved, otherwise the corners touching the screen edge are carved | Вырезать вогнутые выемки на двух углах панели (требуется нулевой отступ от края); при нулевых отступах концов выемки делаются на углах внутреннего края панели, иначе — на углах, примыкающих к краю экрана | Самбарай хоёр буланда хотойһон хонхор хайшалха (Хизаарай зай 0 байха ёһотой); Захануудай зай 0 байхада самбарай дотоодо хизаарай булангууд хайшалагдана, үгы һаа дэлгэсэй хизаарта хүрэһэн булангууд хайшалагдана |
| `settings.schema.bar.concave-edge-corners.label` | Concave Edge Corners | Вогнутые края углов | Хотойһон хизаарай булангууд |
| `settings.schema.bar.contact-shadow.description` | Dark gradient between an attached panel and the bar to suggest depth at the seam | Тёмный градиент между прикреплённой панелью и основной панелью, создающий ощущение глубины на стыке | Залгаатай самбар ба самбарай хоорондо гүнзэгы харуулха харанхы градиент |
| `settings.schema.bar.content-padding.description` | Padding inside the bar content area | Отступ внутри области содержимого панели | Самбарай агуулгын дотоодо зай |
| `settings.schema.bar.content-padding.label` | Content Padding | Отступ содержимого | Агуулгын дотоодо зай |
| `settings.schema.bar.content-scale.description` | Scale factor for bar content | Коэффициент масштаба содержимого панели | Самбарай агуулгын масштабай коэффициент |
| `settings.schema.bar.content-scale.label` | Content Scale | Масштаб содержимого | Агуулгын масштаб |
| `settings.schema.bar.corner-bottom-left.description` | Bottom left corner radius for the bar | Радиус нижнего левого угла панели | Самбарай доодо зүүн булангай радиус |
| `settings.schema.bar.corner-bottom-right.description` | Bottom right corner radius for the bar | Радиус нижнего правого угла панели | Самбарай доодо баруун булангай радиус |
| `settings.schema.bar.corner-radius.description` | Corner radius of the bar | Радиус углов панели | Самбарай булангай радиус |
| `settings.schema.bar.corner-top-left.description` | Top left corner radius for the bar | Радиус верхнего левого угла панели | Самбарай дээдэ зүүн булангай радиус |
| `settings.schema.bar.corner-top-right.description` | Top right corner radius for the bar | Радиус верхнего правого угла панели | Самбарай дээдэ баруун булангай радиус |
| `settings.schema.bar.dead-zone-action.description` | Action run on the parts of the bar no widget covers | Действие для незанятых областей панели, которые не покрыты виджетами | Самбарай виджет үгы хэһэгүүд дээрэ гүйсэдхэгдэхэ үйлэдэл |
| `settings.schema.bar.dead-zone-click-through.description` | Let clicks on the parts of the bar no widget covers reach the window below; dead zone actions stop firing | Позволять нажатиям на участки панели, не занятые виджетами, проходить к окну под ней; действия в мёртвой зоне больше не срабатывают | Самбарай виджет үгы хэһэгүүд дээрэ дарахые доодохи сонхо руу дамжуулха; хооһон бүһын үйлэдэлнүүд ажалхаа болино |
| `settings.schema.bar.dead-zone-click-through.label` | Click Through | Пропускать нажатия | Нэбтэ дарха |
| `settings.schema.bar.edge-margin.description` | Gap between the bar and the screen edge it sits on; set to 0 px to sit flush against that edge | Зазор между панелью и краем экрана, у которого она находится; установите значение "0 px", чтобы панель прилегала вплотную к этому краю | Самбар ба тэрэнэй байһан дэлгэсэй хизаарай хоорондохи зай; тэрэ хизаартай нягта байлгахын тула 0 px табигты |
| `settings.schema.bar.enabled.description` | Show or hide this bar | Показать или скрыть эту панель | Энэ самбарые харуулха али нюуха |
| `settings.schema.bar.end-widgets.description` | Widgets on the end (right/bottom) side of the bar | Виджеты в конце (правой/нижней) части панели | Самбарай түгэсхэлэй (баруун/доодо) талын виджетнүүд |
| `settings.schema.bar.end-widgets.label` | End Widgets | Виджеты в конце | Түгэсхэлэй виджетнүүд |
| `settings.schema.bar.ends-margin.description` | Shortens the bar from both ends along its length, in pixels or as a percentage of the screen; set to 0 for a full-width or full-height bar | Укорачивает панель с обоих концов по её длине, в пикселях или процентах от размера экрана. Установите 0, чтобы панель занимала всю ширину или высоту экрана. | Самбарые уртаараа хоёр захаһаань пикселээр али дэлгэсэй процентээр богонихоно; бүтэн үргэн али бүтэн үндэр самбарта 0 табигты |
| `settings.schema.bar.font-family.description` | Typeface for this bar's widgets; leave empty to inherit the global font (per-widget Font Family overrides this) | Шрифт для виджетов этой панели; оставьте пустым чтобы использовать глобальный шрифт (семейство шрифтов для каждого виджета переопределяет это) | Энэ самбарай виджетнүүдэй үзэгэй хэб; юрэнхы үзэгэй хэб залгамжалхын тула хоосон орхигты (виджет бүриин Үзэгэй хэб үүниие дарана) |
| `settings.schema.bar.font-family.label` | Font Family | Семейство шрифтов | Үзэгэй хэб |
| `settings.schema.bar.font-scale.description` | Scale factor for text across all widgets on this bar; per-widget font_scale multiplies this | Коэффициент масштабирования текста для всех виджетов на панели; параметр масштаба конкретного виджета умножается на это значение | Энэ самбарай бүхы виджетнүүдэй текстын масштабай коэффициент; виджет бүриин font_scale үүнээр үргэлжүүлэгдэнэ |
| `settings.schema.bar.font-scale.label` | Font Scale | Масштаб шрифта | Үзэгэй масштаб |
| `settings.schema.bar.font-weight.description` | Default weight for widget labels on this bar. | Насыщенность шрифта по умолчанию для меток виджетов на этой панели. | Энэ самбарай виджетнүүдэй бэшэгүүдэй анханай зузаан. |
| `settings.schema.bar.font-weight.label` | Font Weight | Насыщенность шрифта | Үзэгэй зузаан |
| `settings.schema.bar.hover-highlight.description` | Softly tint the widget under the mouse pointer with its own foreground color | Немного выделять виджет, расположенный под курсором, выбранным цветом | Курсорой доро байһан виджедые өөрынь урда үнгөөр зөөлэн үнгэлхэ |
| `settings.schema.bar.hover-highlight.label` | Hover Highlight | Подсветка при наведении | Курсор асарахада тодоруулха |
| `settings.schema.bar.layer.description` | Top stays below fullscreen apps, Overlay stays above them, and Auto moves above only while an attached panel is open | Используйте "Оверлей", чтобы показывать панель поверх полноэкранных приложений; прикреплённые панели следуют за основной панелью | «Дээрэ» — бүтэн дэлгэсэй программануудай доро байна, «Overlay» — тэдэнэй дээрэ байна, «Авто» — залгаатай самбар нээлтэй үедэ зүгөөр дээшээ гарана |
| `settings.schema.bar.layer.label` | Wayland Layer | Слой Wayland | Wayland давхарга |
| `settings.schema.bar.opposite-edge-margin.description` | Extra reserved space on the inward side of the bar, away from the screen edge; use when maximized windows ignore struts | Дополнительное резервируемое пространство с внутренней стороны панели, дальше от края экрана; используйте, если развёрнутые окна игнорируют отступы панели | Самбарай дотоодо талада, дэлгэсэй хизаарһаа холо нэмэлтэ нөөсэ зай; томо болгогдоһон сонхонууд strut тоохогүй үедэ хэрэглэгты |
| `settings.schema.bar.panel-overlap.description` | Pixels an attached panel overlaps the bar edge to hide the seam (adjust if you see a line or gap) | На сколько пикселей прикреплённая панель перекрывает край основной панели, чтобы скрыть стык (настройте, если видна линия или щель) | Залгаатай самбарай самбарай хизаарые хушажа, заадаһыень нюуха пикселүүд (зураас али зай харагдаа һаа тааруулагты) |
| `settings.schema.bar.panel-overlap.label` | Panel Overlap | Перекрытие панелей | Самбарай хушалта |
| `settings.schema.bar.position.description` | Which screen edge the bar sits on | На каком краю экрана находится панель | Самбар дэлгэсэй ямар хизаарта байха |
| `settings.schema.bar.reserve-space.description` | Push windows away from the bar edge | Отодвигать окна от края панели | Сонхонуудые самбарай хизаарһаа холодуулха |
| `settings.schema.bar.shadow.description` | Cast the global surface shadow from the bar | Отбрасывать глобальную тень от панели | Самбарһаа гадаргануудай юрэнхы һүүдэр унагааха |
| `settings.schema.bar.show-on-workspace-switch.description` | Briefly reveal the bar when the active workspace changes | Отображать панель при переключении рабочих пространств | Идэбхитэй ажалта дайда хубилхада самбарые богонихон харуулха |
| `settings.schema.bar.show-on-workspace-switch.label` | Show on Workspace Switch | Показывать при переключении рабочих пространств | Ажалта дайда һэлгэхэдэ харуулха |
| `settings.schema.bar.show-tooltip.description` | Show hover tooltips for widgets on this bar; a widget's own Show Tooltip setting overrides this | Показывать всплывающие подсказки для виджетов на панели. Индивидуальная настройка виджета имеет приоритет. | Энэ самбарай виджетнүүдтэ курсор асарахада зүбшөөлгэнүүдые харуулха; виджедэй өөрын «Зүбшөөлгэ харуулха» тохиргоо үүниие дарана |
| `settings.schema.bar.show-tooltip.label` | Show Tooltips | Показывать всплывающие подсказки | Зүбшөөлгэнүүдые харуулха |
| `settings.schema.bar.start-widgets.description` | Widgets on the start (left/top) side of the bar | Виджеты в начале (слева/сверху) панели | Самбарай эхилэлэй (зүүн/дээдэ) талын виджетнүүд |
| `settings.schema.bar.start-widgets.label` | Start Widgets | Виджеты в начале | Эхилэлэй виджетнүүд |
| `settings.schema.bar.thickness.description` | Bar thickness in pixels | Толщина панели в пикселях | Самбарай зузаан, пикселээр |
| `settings.schema.bar.thickness.label` | Thickness | Толщина | Зузаан |
| `settings.schema.bar.widget-capsules.description` | Wrap widgets in capsule backgrounds | Оборачивать виджеты фоном-капсулой | Виджетнүүдые капсулын дэбисхэртэ ороохо |
| `settings.schema.bar.widget-capsules.label` | Widget Capsules | Капсулы виджетов | Виджетнүүдэй капсуланууд |
| `settings.schema.bar.widget-color.description` | Default icon and label color role for widgets on this bar; fixed hex colors are also supported | Цвет значка и метки по умолчанию для виджетов на этой панели; также поддерживаются фиксированные HEX-цвета | Энэ самбарай виджетнүүдэй тэмдэгэй ба бэшэгэй анханай үнгын үүргэ; тогтомол hex үнгэнүүд мүн дэмжэгдэнэ |
| `settings.schema.bar.widget-color.label` | Widget Color | Цвет виджета | Виджедэй үнгэ |
| `settings.schema.bar.widget-icon-color.description` | Overrides the widget color for icons on this bar; fixed hex colors are also supported | Переопределяет цвет для иконок на этой панели; также поддерживаются фиксированные цвета в HEX | Энэ самбарай тэмдэгүүдтэ виджедэй үнгые дарана; тогтомол hex үнгэнүүд мүн дэмжэгдэнэ |
| `settings.schema.bar.widget-icon-color.label` | Widget Icon Color | Цвет значка виджета | Виджедэй тэмдэгэй үнгэ |
| `settings.schema.bar.widget-spacing.description` | Space between bar widgets | Расстояние между виджетами панели | Самбарай виджетнүүдэй хоорондохи зай |
| `settings.schema.bar.widget-spacing.label` | Widget Spacing | Расстояние между виджетами | Виджетнүүдэй хоорондохи зай |

## `settings.schema.desktop`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.schema.desktop.hot-corners-bottom-left.description` | Action when the pointer hits the bottom left corner | Действие, когда указатель попадает в нижний левый угол | Курсор доодо зүүн буланда хүрэхэдэ үйлэдэл |
| `settings.schema.desktop.hot-corners-bottom-left.label` | Bottom Left Corner | Нижний левый угол | Доодо зүүн булан |
| `settings.schema.desktop.hot-corners-bottom-left-command.description` | Shell command to run when hitting the bottom left corner | Команда Shell, запускаемая при нажатии на нижний левый угол | Доодо зүүн буланда хүрэхэдэ гүйсэдхэгдэхэ shell команда |
| `settings.schema.desktop.hot-corners-bottom-right.description` | Action when the pointer hits the bottom right corner | Действие, когда указатель попадает в правый нижний угол | Курсор доодо баруун буланда хүрэхэдэ үйлэдэл |
| `settings.schema.desktop.hot-corners-bottom-right.label` | Bottom Right Corner | Нижний правый угол | Доодо баруун булан |
| `settings.schema.desktop.hot-corners-bottom-right-command.description` | Shell command to run when hitting the bottom right corner | Команда Shell, запускаемая при нажатии на правый нижний угол | Доодо баруун буланда хүрэхэдэ гүйсэдхэгдэхэ shell команда |
| `settings.schema.desktop.hot-corners-delay-ms.description` | How long the pointer must stay in a corner before the action runs (0 = immediate) | Как долго указатель должен оставаться в углу, прежде чем действие будет выполнено (0 = немедленно) | Үйлэдэл гүйсэдхэгдэхэһээ урид курсор буланда хэды удаан байха ёһотой (0 — тэрэ дороо) |
| `settings.schema.desktop.hot-corners-delay-ms.label` | Activation Delay | Задержка активации | Идэбхижүүлгын хүлеэлгэ |
| `settings.schema.desktop.hot-corners-enabled.description` | Trigger actions by pushing the mouse pointer into screen corners | Запускайте действия, перемещая указатель мыши по углам экрана | Хулганын курсорые дэлгэсэй булангууд руу түлхижэ үйлэдэлнүүдые эхилүүлхэ |
| `settings.schema.desktop.hot-corners-top-left.description` | Action when the pointer hits the top left corner | Действие, когда указатель попадает в верхний левый угол | Курсор дээдэ зүүн буланда хүрэхэдэ үйлэдэл |
| `settings.schema.desktop.hot-corners-top-left.label` | Top Left Corner | Верхний левый угол | Дээдэ зүүн булан |
| `settings.schema.desktop.hot-corners-top-left-command.description` | Shell command to run when hitting the top left corner | Команда Shell, запускаемая при нажатии на верхний левый угол | Дээдэ зүүн буланда хүрэхэдэ гүйсэдхэгдэхэ shell команда |
| `settings.schema.desktop.hot-corners-top-right.description` | Action when the pointer hits the top right corner | Действие, когда указатель попадает в правый верхний угол | Курсор дээдэ баруун буланда хүрэхэдэ үйлэдэл |
| `settings.schema.desktop.hot-corners-top-right.label` | Top Right Corner | Верхний правый угол | Дээдэ баруун булан |
| `settings.schema.desktop.hot-corners-top-right-command.description` | Shell command to run when hitting the top right corner | Команда Shell, запускаемая при нажатии на правый верхний угол | Дээдэ баруун буланда хүрэхэдэ гүйсэдхэгдэхэ shell команда |
| `settings.schema.desktop.screen-corners-enabled.description` | Round the screen corners with a black overlay | Закруглять углы экрана чёрной накладкой | Дэлгэсэй булангуудые хара бүрхэбшөөр бүмбэгэр болгохо |
| `settings.schema.desktop.screen-corners-size.description` | Radius of the rounded screen corners in pixels | Радиус скругления углов экрана в пикселях | Бүмбэгэр дэлгэсэй булангуудай радиус, пикселээр |
| `settings.schema.desktop.screen-corners-size.label` | Corner Size | Размер угла | Булангай хэмжээ |
| `settings.schema.desktop.widgets.description` | Show widgets on the desktop | Показать виджеты на рабочем столе | Ажалай шэрээ дээрэ виджетнүүдые харуулха |
| `settings.schema.desktop.widgets-editor.button` | Toggle Editor | Переключить редактор | Редактор аһааха/унтарааха |
| `settings.schema.desktop.widgets-editor.description` | Add, move, and resize desktop widgets | Добавлять, перемещать и изменять размер виджетов рабочего стола | Ажалай шэрээнэй виджетнүүдые нэмэхэ, нүүлгэхэ, хэмжээень хубилгаха |
| `settings.schema.desktop.widgets-editor.label` | Widget Editor | Редактор виджетов | Виджетнүүдэй редактор |

## `settings.schema.dock`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.schema.dock.active-icon-opacity.description` | Opacity of the focused dock icon | Непрозрачность значка дока в фокусе | Докой идэбхитэй тэмдэгэй тунгалаг |
| `settings.schema.dock.active-icon-opacity.label` | Active Icon Opacity | Непрозрачность активного значка | Идэбхитэй тэмдэгэй тунгалаг |
| `settings.schema.dock.active-icon-scale.description` | Scale of the focused dock icon | Масштаб значка дока в фокусе | Докой идэбхитэй тэмдэгэй масштаб |
| `settings.schema.dock.active-icon-scale.label` | Active Icon Scale | Масштаб активного значка | Идэбхитэй тэмдэгэй масштаб |
| `settings.schema.dock.active-monitor-only.description` | Only show applications running on the active monitor | Показывать только приложения, работающие на активном мониторе | Зүгөөр идэбхитэй монитор дээрэ ажаллажа байһан программануудые харуулха |
| `settings.schema.dock.active-monitor-only.label` | Active Monitor Only | Только активный монитор | Зүгөөр идэбхитэй монитор |
| `settings.schema.dock.auto-hide.description` | Off keeps the dock visible; On hides it until you move the pointer to the screen edge; Smart shows the dock on an empty workspace and hides it when windows are open | «Выкл» - док всегда видимый; «Вкл» - скрывает его, пока указатель не подведён к краю экрана; «Умный» - показывает док на пустом рабочем пространстве и скрывает при открытых окнах | «Унтарааха» — док хододоо харагдана; «Аһааха» — курсорые дэлгэсэй хизаар руу асаратар нюугдана; «Ухаалаг» — хоосон ажалта дайда дээрэ докые харуулжа, сонхонууд нээлтэй үедэ нюуна |
| `settings.schema.dock.auto-hide-reveal-delay.description` | How long the pointer must stay at the screen edge before a hidden dock reveals; 0 reveals immediately | Время, в течение которого указатель должен находиться у края экрана, прежде чем появится скрытая панель; 0 — показать сразу | Нюугдаһан док харагдахаһаа урид курсор дэлгэсэй хизаарта хэды удаан байха ёһотой; 0 — тэрэ дороо |
| `settings.schema.dock.auto-hide-reveal-delay.label` | Reveal Delay | Задержка появления | Харуулхын хүлеэлгэ |
| `settings.schema.dock.background-opacity.description` | Background opacity of the dock | Непрозрачность фона дока | Докой дэбисхэрэй тунгалаг |
| `settings.schema.dock.border.description` | Color role for the dock outline; fixed hex colors are also supported | Цвет контура дока; также поддерживаются фиксированные HEX-цвета | Докой хүреэгэй үнгын үүргэ; тогтомол hex үнгэнүүд мүн дэмжэгдэнэ |
| `settings.schema.dock.border-width.description` | Inside outline width for the dock | Внутренняя ширина контура дока | Докой дотоодо хүреэгэй үргэн |
| `settings.schema.dock.compositor-blur.description` | Allow the compositor to blur behind the dock when the background effect protocol is available | Разрешить композитору размывать фон за доком, если доступен протокол фоновых эффектов. | Дэбисхэрэй эффектын протокол хүрэмжэтэй үедэ композиторто докой саана бүдэг болгохые зүбшөөхэ |
| `settings.schema.dock.compositor-blur.label` | Compositor Blur | Размытие композитора | Композиторой бүдэг |
| `settings.schema.dock.concave-edge-corners.description` | Carve inward corners on the side that touches the screen edge; requires the margin to the screen edge to be 0 | Вырежьте внутренние углы со стороны, которая касается края экрана; требуется, чтобы отступ от края экрана был равен 0 | Дэлгэсэй хизаарта хүрэһэн талада хотойһон булангууд хайшалха; дэлгэсэй хизаар хүрэтэрхи зай 0 байха ёһотой |
| `settings.schema.dock.concave-edge-corners.label` | Concave Edge Corners | Вогнутые края углов | Хотойһон хизаарай булангууд |
| `settings.schema.dock.corner-bottom-left.description` | Bottom left corner radius for the dock | Радиус нижнего левого угла дока | Докой доодо зүүн булангай радиус |
| `settings.schema.dock.corner-bottom-right.description` | Bottom right corner radius for the dock | Радиус нижнего правого угла дока | Докой доодо баруун булангай радиус |
| `settings.schema.dock.corner-radius.description` | Corner radius of the dock | Радиус скругления углов дока | Докой булангай радиус |
| `settings.schema.dock.corner-top-left.description` | Top left corner radius for the dock | Радиус верхнего левого угла дока | Докой дээдэ зүүн булангай радиус |
| `settings.schema.dock.corner-top-right.description` | Top right corner radius for the dock | Радиус верхнего правого угла дока | Докой дээдэ баруун булангай радиус |
| `settings.schema.dock.cross-axis-padding.description` | Inner padding along the dock's cross axis (between icons and the screen edge) | Внутренний отступ вдоль поперечной оси дока (между значками и краем экрана) | Докой хүндэлэн тэнхэлгэ дагуу дотоодо зай (тэмдэгүүд ба дэлгэсэй хизаарай хоорондо) |
| `settings.schema.dock.edge-margin.description` | Distance from the nearest screen edge; positive values float the dock away from it | Расстояние от ближайшего края экрана; положительные значения уводят док от него | Эгээл ойрын дэлгэсэй хизаарһаа зай; эерэг утанууд докые тэндэһээ холодуулжа хүбөөрэ байлгана |
| `settings.schema.dock.enabled.description` | Show or hide the dock | Показать или скрыть док | Докые харуулха али нюуха |
| `settings.schema.dock.ends-margin.description` | Inset from each end of the dock along its main axis | Отступ от каждого конца дока вдоль его главной оси | Докой гол тэнхэлгэ дагуу захаһаань бүриһөө доторшоо зай |
| `settings.schema.dock.icon-saturation.description` | Color saturation of application icons; 0 is grayscale | Насыщенность цветов значков приложений; 0 — полностью чёрно-белые. | Программануудай тэмдэгүүдэй үнгын ханалта; 0 — һаарал |
| `settings.schema.dock.icon-saturation.label` | Icon Saturation | Насыщенность значков | Тэмдэгэй ханалта |
| `settings.schema.dock.icon-shadow.description` | Cast a soft shadow following each application icon's shape | Добавить мягкую тень, повторяющую форму каждого значка приложения | Программа бүриин тэмдэгэй хэлбэриие дахаһан зөөлэн һүүдэр унагааха |
| `settings.schema.dock.icon-shadow.label` | Icon Shadow | Тень значков | Тэмдэгэй һүүдэр |
| `settings.schema.dock.icon-size.description` | Size of dock icons in pixels | Размер значков дока в пикселях | Докой тэмдэгүүдэй хэмжээ, пикселээр |
| `settings.schema.dock.icon-size.label` | Icon Size | Размер значка | Тэмдэгэй хэмжээ |
| `settings.schema.dock.inactive-icon-opacity.description` | Opacity of unfocused dock icons | Непрозрачность значков дока не в фокусе | Докой идэбхигүй тэмдэгүүдэй тунгалаг |
| `settings.schema.dock.inactive-icon-opacity.label` | Inactive Icon Opacity | Непрозрачность неактивного значка | Идэбхигүй тэмдэгэй тунгалаг |
| `settings.schema.dock.inactive-icon-scale.description` | Scale of unfocused dock icons | Масштаб значков дока не в фокусе | Докой идэбхигүй тэмдэгүүдэй масштаб |
| `settings.schema.dock.inactive-icon-scale.label` | Inactive Icon Scale | Масштаб неактивного значка | Идэбхигүй тэмдэгэй масштаб |
| `settings.schema.dock.item-spacing.description` | Space between dock items | Расстояние между элементами дока | Докой элементнүүдэй хоорондохи зай |
| `settings.schema.dock.item-spacing.label` | Item Spacing | Расстояние между элементами | Элементнүүдэй хоорондохи зай |
| `settings.schema.dock.launcher-custom-image.description` | Use an image on the dock launcher button instead of an icon | Использовать изображение на кнопке лаунчера в доке вместо иконки | Докой эхилүүлэгшын тобшо дээрэ тэмдэгэй орондо зураг хэрэглэхэ |
| `settings.schema.dock.launcher-custom-image.label` | Launcher Custom Image | Пользовательское изображение лаунчера | Эхилүүлэгшын өөрын зураг |
| `settings.schema.dock.launcher-custom-image.placeholder` | Path to an image | Путь к изображению | Зурагай зам |
| `settings.schema.dock.launcher-custom-image-colorize.description` | Tint the custom image with the icon color | Покрасить пользовательское изображение в цвет иконки | Өөрын зурагые тэмдэгэй үнгөөр үнгэлхэ |
| `settings.schema.dock.launcher-custom-image-colorize.label` | Colorize Custom Image | Раскрасить пользовательское изображение | Өөрын зураг будаха |
| `settings.schema.dock.launcher-icon.description` | Tabler icon shown on the dock launcher button | Значок Tabler для кнопки лаунчера в доке | Докой эхилүүлэгшын тобшо дээрэ харуулагдаха Tabler тэмдэг |
| `settings.schema.dock.launcher-icon.label` | Launcher Icon | Значок лаунчера | Эхилүүлэгшын тэмдэг |
| `settings.schema.dock.launcher-position.description` | Show a launcher button at the start or end of the dock | Показывать кнопку запуска в начале или конце дока | Докой эхиндэ али һүүлдэ эхилүүлэгшын тобшо харуулха |
| `settings.schema.dock.launcher-position.label` | Launcher Button | Кнопка лаунчера | Эхилүүлэгшын тобшо |
| `settings.schema.dock.layer.description` | Use Overlay to show the dock above fullscreen apps | Используйте "Оверлей", чтобы показывать док над полноэкранными приложениями | Докые бүтэн дэлгэсэй программануудай дээрэ харуулхын тула Overlay хэрэглэгты |
| `settings.schema.dock.layer.label` | Wayland Layer | Слой Wayland | Wayland давхарга |
| `settings.schema.dock.magnification.description` | Magnify dock icons near the pointer, macOS-style | Увеличивать значки дока рядом с указателем, в стиле macOS | Курсорой дэргэдэхи докой тэмдэгүүдые macOS шэнгеэр томо болгохо |
| `settings.schema.dock.magnification.label` | Magnification | Увеличение | Томо болгохо |
| `settings.schema.dock.magnification-scale.description` | Maximum icon scale multiplier at the pointer center (1.0 disables magnification) | Максимальный множитель масштаба значка в центре указателя (1,0 отключает увеличение) | Курсорой түбтэ тэмдэгэй дээдэ масштабай коэффициент (1.0 — томо болгохые унтарааха) |
| `settings.schema.dock.magnification-scale.label` | Magnification Scale | Масштаб увеличения | Томо болгохын масштаб |
| `settings.schema.dock.main-axis-padding.description` | Inner padding at the ends of the icon row (before the first and after the last icon) | Внутренний отступ по краям ряда иконок (перед первой и после последней иконки) | Тэмдэгүүдэй мүрэй захануудай дотоодо зай (нэгэдэхи тэмдэгэй урда ба һүүлшынхиин удаа) |
| `settings.schema.dock.pinned-apps.description` | Desktop entry IDs of apps pinned to the dock | Идентификаторы desktop-файлов приложений, закреплённых в доке | Док дээрэ тогтоогдоһон программануудай desktop бэшэлгын ID |
| `settings.schema.dock.position.description` | Which screen edge the dock sits on | Край экрана, на котором расположен док | Док дэлгэсэй ямар хизаарта байха |
| `settings.schema.dock.reserve-space.description` | Push windows away from the dock edge | Отодвинуть окна со стороны дока | Сонхонуудые докой хизаарһаа холодуулха |
| `settings.schema.dock.shadow.description` | Cast the global surface shadow from the dock | Отбрасывать глобальную тень от дока | Докһоо гадаргануудай юрэнхы һүүдэр унагааха |
| `settings.schema.dock.show-dots.description` | Show running window dots below dock icons | Показывать точки запущенных окон рядом со значками | Докой тэмдэгүүдэй доро ажаллажа байһан сонхонуудай сэгүүдые харуулха |
| `settings.schema.dock.show-dots.label` | Show Dots | Показывать точки | Сэгүүдые харуулха |
| `settings.schema.dock.show-instance-count.description` | Show a badge with the number of open instances | Показывать бейдж с количеством открытых экземпляров | Нээлтэй экземплярнуудай тоотой тэмдэг харуулха |
| `settings.schema.dock.show-instance-count.label` | Show Instance Count | Показывать число экземпляров | Экземплярнуудай тоо харуулха |
| `settings.schema.dock.show-running.description` | Show running applications that are not pinned | Показывать запущенные приложения, которые не закреплены | Тогтоогдоогүй ажаллажа байһан программануудые харуулха |
| `settings.schema.dock.show-running.label` | Show Running | Показывать запущенные | Ажаллажа байһаниие харуулха |

## `settings.schema.hooks`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.schema.hooks.command-placeholder` | shell command or script path | shell-команда или путь к скрипту | shell команда али скриптын зам |
| `settings.schema.hooks.events.battery-charging.description` | Command to run when the battery starts charging | Команда, которая запускается, когда аккумулятор начинает заряжаться | Батарей заряд абажа эхилхэдэ гүйсэдхэгдэхэ команда |
| `settings.schema.hooks.events.battery-charging.label` | On Battery Charging | При зарядке батареи | Батарей заряд абажа эхилхэдэ |
| `settings.schema.hooks.events.battery-discharging.description` | Command to run when the battery starts discharging | Команда, выполняемая, когда аккумулятор начинает разряжаться | Батарейн заряд бууража эхилхэдэ гүйсэдхэгдэхэ команда |
| `settings.schema.hooks.events.battery-discharging.label` | On Battery Discharging | При разрядке аккумулятора | Батарейн заряд бууража эхилхэдэ |
| `settings.schema.hooks.events.battery-percentage-changed.description` | Command to run when the battery percentage changes | Команда, запускаемая при изменении процента заряда батареи | Батарейн процент хубилхада гүйсэдхэгдэхэ команда |
| `settings.schema.hooks.events.battery-percentage-changed.label` | On Battery Percentage Changed | При изменении процента батареи | Батарейн процент хубилхада |
| `settings.schema.hooks.events.battery-plugged.description` | Command to run when the battery becomes fully charged or pending charge | Команда, выполняемая, когда аккумулятор полностью заряжен или ожидает зарядки | Батарей бүрин дүүрэхэдэ али заряд хүлеэхэдэ гүйсэдхэгдэхэ команда |
| `settings.schema.hooks.events.battery-plugged.label` | On Battery Plugged | При подключении батареи | Батарей залгагдахада |
| `settings.schema.hooks.events.bluetooth-disabled.description` | Command to run when Bluetooth is disabled | Команда, запускаемая при отключении Bluetooth | Bluetooth унтараагдахада гүйсэдхэгдэхэ команда |
| `settings.schema.hooks.events.bluetooth-disabled.label` | On Bluetooth Disabled | Bluetooth отключён | Bluetooth унтараагдахада |
| `settings.schema.hooks.events.bluetooth-enabled.description` | Command to run when Bluetooth is enabled | Команда, запускаемая при включении Bluetooth | Bluetooth аһаагдахада гүйсэдхэгдэхэ команда |
| `settings.schema.hooks.events.bluetooth-enabled.label` | On Bluetooth Enabled | Bluetooth включён | Bluetooth аһаагдахада |
| `settings.schema.hooks.events.colors-changed.description` | Command to run when the active color palette changes | Команда, запускаемая при изменении активной цветовой палитры | Идэбхитэй үнгын палитра хубилхада гүйсэдхэгдэхэ команда |
| `settings.schema.hooks.events.colors-changed.label` | On Colors Changed | При изменении цветов | Үнгэнүүд хубилхада |
| `settings.schema.hooks.events.logging-out.description` | Command to run before logging out | Команда, которую нужно выполнить перед выходом из системы | Сеансһаа гарахаһаа урид гүйсэдхэгдэхэ команда |
| `settings.schema.hooks.events.logging-out.label` | On Logout | При выходе из системы | Сеансһаа гарахада |
| `settings.schema.hooks.events.power-profile-changed.description` | Command to run when the active UPower/PPD power profile changes | Команда, запускаемая при изменении активного профиля питания UPower/PPD | Идэбхитэй UPower/PPD тэжээлгын профиль хубилхада гүйсэдхэгдэхэ команда |
| `settings.schema.hooks.events.power-profile-changed.label` | On Power Profile Changed | При изменении профиля питания | Тэжээлгын профиль хубилхада |
| `settings.schema.hooks.events.rebooting.description` | Command to run before rebooting | Команда для запуска перед перезагрузкой | Дахин эхилүүлхэһээ урид гүйсэдхэгдэхэ команда |
| `settings.schema.hooks.events.rebooting.label` | On Reboot | При перезагрузке | Дахин эхилүүлхэдэ |
| `settings.schema.hooks.events.session-locked.description` | Command to run when the session is locked | Команда для запуска, когда сеанс заблокирован | Сеанс түгжэгдэхэдэ гүйсэдхэгдэхэ команда |
| `settings.schema.hooks.events.session-locked.label` | On Session Locked | При блокировке сеанса | Сеанс түгжэгдэхэдэ |
| `settings.schema.hooks.events.session-unlocked.description` | Command to run after the session is unlocked | Команда для запуска после разблокировки сеанса | Сеанс түгжээһээ гараһан хойно гүйсэдхэгдэхэ команда |
| `settings.schema.hooks.events.session-unlocked.label` | On Session Unlocked | При разблокировке сеанса | Сеанс түгжээһээ гарахада |
| `settings.schema.hooks.events.shutting-down.description` | Command to run before shutdown | Команда для запуска перед выключением | Унтарахаһаа урид гүйсэдхэгдэхэ команда |
| `settings.schema.hooks.events.shutting-down.label` | On Shutdown | При выключении | Унтарахада |
| `settings.schema.hooks.events.started.description` | Command to run after Noctalia starts | Команда для запуска после запуска Noctalia | Noctalia эхилһэн хойно гүйсэдхэгдэхэ команда |
| `settings.schema.hooks.events.started.label` | On Started | При запуске | Эхилхэдэ |
| `settings.schema.hooks.events.theme-mode-changed.description` | Command to run when the resolved theme mode changes between light and dark | Команда, запускаемая при изменении вычисленного режима темы между светлым и тёмным | Темын гурим гэгээн ба харанхы хоорондо хубилхада гүйсэдхэгдэхэ команда |
| `settings.schema.hooks.events.theme-mode-changed.label` | On Theme Mode Changed | При изменении режима темы | Темын гурим хубилхада |
| `settings.schema.hooks.events.wallpaper-changed.description` | Command to run when the wallpaper changes; provides NOCTALIA_WALLPAPER_PATH and NOCTALIA_WALLPAPER_CONNECTOR | Команда, запускаемая при смене обоев; предоставляет NOCTALIA_WALLPAPER_PATH и NOCTALIA_WALLPAPER_CONNECTOR | Дэбисхэр зураг хубилхада гүйсэдхэгдэхэ команда; NOCTALIA_WALLPAPER_PATH ба NOCTALIA_WALLPAPER_CONNECTOR дамжуулна |
| `settings.schema.hooks.events.wallpaper-changed.label` | On Wallpaper Changed | При смене обоев | Дэбисхэр зураг хубилхада |
| `settings.schema.hooks.events.wifi-disabled.description` | Command to run when Wi-Fi is disabled | Команда, запускаемая при отключении Wi-Fi | Wi-Fi унтараагдахада гүйсэдхэгдэхэ команда |
| `settings.schema.hooks.events.wifi-disabled.label` | On Wi-Fi Disabled | При отключении Wi-Fi | Wi-Fi унтараагдахада |
| `settings.schema.hooks.events.wifi-enabled.description` | Command to run when Wi-Fi is enabled | Команда, запускаемая при включении Wi-Fi | Wi-Fi аһаагдахада гүйсэдхэгдэхэ команда |
| `settings.schema.hooks.events.wifi-enabled.label` | On Wi-Fi Enabled | При включении Wi-Fi | Wi-Fi аһаагдахада |

## `settings.schema.idle`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.schema.idle.behaviors.description` | Named idle actions with presets (lock, screen off, suspend) or custom commands, timeouts, resume pairing, and order | Действия, выполняемые при простое (блокировка, отключение мониторов, сон), а также заданные команды с тайм-аутами, командой возобновления и порядком выполнения | Бэлэн загбартай (түгжэхэ, дэлгэс унтарааха, унтуулха) али өөрын командатай, хүлеэлгэтэй, һэргэлгын хосотой ба дараалалтай нэрэтэй хүдэлгөөнгүй үеын үйлэдэлнүүд |
| `settings.schema.idle.behaviors.label` | Behaviors | Действия | Аяг заншалнууд |
| `settings.schema.idle.pre-action-fade.description` | Seconds of fullscreen dim before the idle command (0 disables) | Секунды полноэкранного затемнения перед командой простоя (0, чтобы отключить) | Хүдэлгөөнгүй үеын командын урда бүтэн дэлгэсые бүдэгэрүүлхэ секундүүд (0 — унтарааха) |
| `settings.schema.idle.pre-action-fade.label` | Idle Dim | Затемнение при простое | Хүдэлгөөнгүй үеын бүдэгэрүүлгэ |

## `settings.schema.keybinds`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.schema.keybinds.cancel.description` | Close popups, dismiss panels, or abort the current operation | Закрыть всплывающие окна, скрыть панели или отменить текущую операцию | Гэнтын сонхонуудые хааха, самбарнуудые нюуха, али мүнөөнэй үйлэдэл тасалха |
| `settings.schema.keybinds.category-next.description` | Reveal launcher categories when hidden, then cycle to the next category or Control Center tab | Показывать категории лаунчера, если они скрыты, а затем переключаться на следующую категорию или вкладку Центра управления. | Нюугдаһан эхилүүлэгшын категоринуудые харуулаад, удаадахи категори али Удирдалгын түбэй хабшуулга руу шэлжэхэ |
| `settings.schema.keybinds.category-next.label` | Category Next | Следующая категория | Удаадахи категори |
| `settings.schema.keybinds.category-previous.description` | Reveal launcher categories when hidden, then cycle to the previous category or Control Center tab | Показывать категории лаунчера, если они скрыты, а затем переключаться на предыдущую категорию или вкладку Центра управления. | Нюугдаһан эхилүүлэгшын категоринуудые харуулаад, урдахи категори али Удирдалгын түбэй хабшуулга руу шэлжэхэ |
| `settings.schema.keybinds.category-previous.label` | Category Previous | Предыдущая категория | Урдахи категори |
| `settings.schema.keybinds.copy.description` | Copy the current selection or item | Копировать текущее выделение или объект | Мүнөөнэй тэмдэглэгдэһэн юумэ али элемент хуулбарилха |
| `settings.schema.keybinds.copy.label` | Copy | Копировать | Хуулбарилха |
| `settings.schema.keybinds.delete.description` | Delete the selected item | Удалить выбранный объект | Тэмдэглэгдэһэн элемент усадхаха |
| `settings.schema.keybinds.down.description` | Move focus or selection down one row | Переместить фокус или выделение на одну строку вниз | Анхаралай түб али тэмдэглэлгэ нэгэ мүр доошонь шэлжүүлхэ |
| `settings.schema.keybinds.down.label` | Navigate Down | Навигация вниз | Доошоо шэлжэхэ |
| `settings.schema.keybinds.left.description` | Move focus or selection to the left | Переместить фокус или выделение влево | Анхаралай түб али тэмдэглэлгэ зүүн тээшэ шэлжүүлхэ |
| `settings.schema.keybinds.left.label` | Navigate Left | Навигация влево | Зүүн тээшэ шэлжэхэ |
| `settings.schema.keybinds.right.description` | Move focus or selection to the right | Переместить фокус или выделение вправо | Анхаралай түб али тэмдэглэлгэ баруун тээшэ шэлжүүлхэ |
| `settings.schema.keybinds.right.label` | Navigate Right | Навигация вправо | Баруун тээшэ шэлжэхэ |
| `settings.schema.keybinds.save.description` | Save the current selection or item | Сохранить текущее выделение или объект | Мүнөөнэй тэмдэглэгдэһэн юумэ али элемент хадгалха |
| `settings.schema.keybinds.select-all.description` | Select the entire desktop during region screenshot capture | Выбирать весь рабочий стол при создании скриншота области. | Дэлгэсэй хэһэгэй зураг абахада ажалай шэрээ бүхыдөө тэмдэглэхэ |
| `settings.schema.keybinds.select-all.label` | Select All | Выбрать всё | Бултаниие тэмдэглэхэ |
| `settings.schema.keybinds.tab-next.description` | Move focus to the next control | Переместить фокус на следующий элемент управления | Анхаралай түб удаадахи элемент руу шэлжүүлхэ |
| `settings.schema.keybinds.tab-next.label` | Focus Next | Перейти к следующему | Удаадахи элемент |
| `settings.schema.keybinds.tab-previous.description` | Move focus to the previous control | Переместить фокус на предыдущий элемент управления | Анхаралай түб урдахи элемент руу шэлжүүлхэ |
| `settings.schema.keybinds.tab-previous.label` | Focus Previous | Перейти к предыдущему | Урдахи элемент |
| `settings.schema.keybinds.up.description` | Move focus or selection up one row | Переместить фокус или выделение на одну строку вверх | Анхаралай түб али тэмдэглэлгэ нэгэ мүр дээшэнь шэлжүүлхэ |
| `settings.schema.keybinds.up.label` | Navigate Up | Навигация вверх | Дээшээ шэлжэхэ |
| `settings.schema.keybinds.validate.description` | Confirm selections, submit inputs, or activate the focused item | Подтвердить выбор, отправить ввод или активировать элемент в фокусе | Шэлэлтэ баталха, оруулһан юумэ эльгээхэ, али анхаралай түбтэ байһан элемент идэбхижүүлхэ |
| `settings.schema.keybinds.validate.label` | Confirm | Подтвердить | Баталха |

## `settings.schema.lockscreen`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.schema.lockscreen.allow-empty-password.description` | Let Enter submit an empty password (enable for security-key or other passwordless PAM stacks; keep off to avoid accidental wake-key lockouts) | Разрешить отправку пустого пароля по нажатию Enter (включите для аппаратных ключей безопасности или других беспарольных стеков PAM; оставьте выключенным, чтобы избежать случайной разблокировки при пробуждении системы) | Enter дарахада хоосон нюуса үгэ эльгээхэ (аюулгүй байдалай түлхюур али нюуса үгэгүй PAM хэрэглэхэдэ аһаагты; гэнтын тобшо дарахада түгжэгдэхэгүйн тула унтараатай байлгагты) |
| `settings.schema.lockscreen.allow-empty-password.label` | Empty Password Submit | Ввод пустого пароля | Хоосон нюуса үгэ эльгээхэ |
| `settings.schema.lockscreen.blur-intensity.description` | How much the lock screen background is blurred | Насколько сильно размыт фон экрана блокировки | Түгжэлгын дэлгэсэй дэбисхэр хэр зэргэ бүдэгэрхэ |
| `settings.schema.lockscreen.blur-intensity.label` | Blur Intensity | Интенсивность размытия | Бүдэгэй хүсэ |
| `settings.schema.lockscreen.blurred-desktop.description` | Use a snapshot of the desktop as the lock screen background | Использовать снимок рабочего стола как фон экрана блокировки | Ажалай шэрээнэй зурагые түгжэлгын дэлгэсэй дэбисхэр болгохо |
| `settings.schema.lockscreen.blurred-desktop.label` | Desktop Capture | Захват рабочего стола | Ажалай шэрээнэй зураг |
| `settings.schema.lockscreen.dnd.description` | Enable Do Not Disturb while the session is locked; the previous state is restored on unlock | Включать режим «Не беспокоить» при блокировке сеанса; предыдущее состояние восстанавливается после разблокировки. | Сеанс түгжээтэй үедэ «Бү һаад хэ» аһааха; түгжээһээ гарахада урдахи байдал һэргээгдэнэ |
| `settings.schema.lockscreen.dnd.label` | Do Not Disturb | Не беспокоить | Бү һаад хэ |
| `settings.schema.lockscreen.edge-smoothness.description` | Feathering of the lock screen transition edges | Смягчение краёв перехода экрана блокировки | Түгжэлгын дэлгэсэй шэлжэлтын хизаарнуудай зөөлэн бүдэгэрүүлгэ |
| `settings.schema.lockscreen.edge-smoothness.label` | Transition Edge Smoothness | Плавность краёв перехода | Шэлжэлтын хизаарай зөөлэн |
| `settings.schema.lockscreen.enabled.description` | Enable session lock, logind integration, and lock actions | Включить блокировку сессии, интеграцию с logind и действия при блокировке | Сеансай түгжэлгэ, logind холбоо ба түгжэлгын үйлэдэлнүүдые аһааха |
| `settings.schema.lockscreen.fingerprint.description` | Unlock with a fingerprint reader via fprintd, alongside password entry | Используйте сканер отпечатка пальца через fprintd для разблокировки вместо пароля | Нюуса үгэ оруулхатай хамта fprintd-аар хурганай оромой уншагшаар түгжээһээ гаргаха |
| `settings.schema.lockscreen.fingerprint.label` | Fingerprint Unlock | Разблокировка отпечатком пальца | Хурганай оромоор түгжээһээ гаргаха |
| `settings.schema.lockscreen.grace-period.description` | Allow passwordless unlock for this many seconds after locking; any keypress or mouse movement unlocks. Set to 0 to always require the password | Разрешить разблокировку без пароля в течение указанного числа секунд после блокировки. Нажатие клавиши или движение мыши разблокирует экран. Укажите 0, чтобы всегда требовать пароль. | Түгжэһэн хойно энэ хэды секундтэ нюуса үгэгүйгөөр түгжээһээ гаргахые зүбшөөхэ; ямар бэ даа тобшо али хулганын хүдэлгөөн түгжээһээ гаргана. Хододоо нюуса үгэ эрихын тула 0 табигты |
| `settings.schema.lockscreen.grace-period.label` | Grace Period | Льготный период | Хүнгэлэлтэй үе |
| `settings.schema.lockscreen.lock-before-suspend.description` | Lock the session before sleep (lid close, systemctl suspend, hibernate); Lock & Suspend actions still lock first | Блокировать сессию перед переходом в режим сна (закрытие крышки, systemctl suspend или hibernate); действие «Блокировка и сон» в любом случае сначала выполняют блокировку | Унтахаһаа урид сеансые түгжэхэ (таглаа хааха, systemctl suspend, hibernate); «Түгжэхэ ба унтуулха» үйлэдэлнүүд хододоо түрүүн түгжэнэ |
| `settings.schema.lockscreen.lock-before-suspend.label` | Lock Before Suspend | Заблокировать перед сном | Унтуулхаһаа урид түгжэхэ |
| `settings.schema.lockscreen.monitors.description` | Choose which monitors show the lock screen; leave empty to show on all monitors | Выберите, какой монитор будет показывать экран блокировки; оставьте пустым для показа на всех мониторах | Ямар мониторнууд түгжэлгын дэлгэсэ харуулхые шэлэхэ; бүхы мониторнууд дээрэ харуулхын тула хоосон орхигты |
| `settings.schema.lockscreen.tint-color.description` | Color of the tint over the lock screen background | Цвет оттенка поверх фона экрана блокировки | Түгжэлгын дэлгэсэй дэбисхэр дээрэхи үнгэлэлгын үнгэ |
| `settings.schema.lockscreen.tint-color.label` | Tint Color | Цвет оттенка | Үнгэлэлгын үнгэ |
| `settings.schema.lockscreen.tint-intensity.description` | Strength of the tint over the lock screen background | Сила оттенка фона экрана блокировки | Түгжэлгын дэлгэсэй дэбисхэр дээрэхи үнгэлэлгын хүсэ |
| `settings.schema.lockscreen.tint-intensity.label` | Tint Intensity | Интенсивность оттенка | Үнгэлэлгын хүсэ |
| `settings.schema.lockscreen.transition-duration.description` | Length of the lock and unlock animations in milliseconds | Продолжительность анимаций блокировки и разблокировки в миллисекундах | Түгжэлгын ба түгжээһээ гаргалгын анимацинуудай үргэлжэлгэ, миллисекундээр |
| `settings.schema.lockscreen.transition-duration.label` | Transition Duration | Продолжительность перехода | Шэлжэлтын үргэлжэлгэ |
| `settings.schema.lockscreen.transitions.description` | Effects available when locking and unlocking (one is picked at random) | Эффекты, доступные при блокировке и разблокировке (один выбирается случайным образом) | Түгжэхэдэ ба түгжээһээ гаргахада хэрэглэгдэхэ эффектнүүд (нэгэниинь дуратайгаар шэлэгдэнэ) |
| `settings.schema.lockscreen.transitions.label` | Transition Effects | Эффекты перехода | Шэлжэлтын эффектнүүд |
| `settings.schema.lockscreen.wallpaper.description` | Custom image for the lock screen background; leave empty to use the desktop wallpaper | Пользовательское изображение для фона экрана блокировки; оставьте пустым, чтобы использовать обои рабочего стола | Түгжэлгын дэлгэсэй дэбисхэрэй өөрын зураг; ажалай шэрээнэй дэбисхэр зураг хэрэглэхын тула хоосон орхигты |
| `settings.schema.lockscreen.wallpaper.placeholder` | Use desktop wallpaper | Использовать обои рабочего стола | Ажалай шэрээнэй дэбисхэр зураг хэрэглэхэ |
| `settings.schema.lockscreen.widgets.description` | Show configurable widgets on the lock screen | Показывать настраиваемые виджеты на экране блокировки | Түгжэлгын дэлгэсэ дээрэ тохируулагдадаг виджетнүүдые харуулха |
| `settings.schema.lockscreen.widgets-editor.button` | Toggle Editor | Переключить редактор | Редактор аһааха/унтарааха |
| `settings.schema.lockscreen.widgets-editor.description` | Add, move, and resize widgets on the lock screen | Добавлять, перемещать и изменять размер виджетов на экране блокировки | Түгжэлгын дэлгэсэ дээрэ виджетнүүдые нэмэхэ, нүүлгэхэ, хэмжээень хубилгаха |
| `settings.schema.lockscreen.widgets-editor.label` | Lockscreen Widget Editor | Редактор виджетов экрана блокировки | Түгжэлгын дэлгэсэй виджетнүүдэй редактор |

## `settings.schema.notifications`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.schema.notifications.allowed-urgencies.description` | Only show external notifications at the selected urgency levels | Показывать внешние уведомления только с выбранными уровнями срочности | Гадаада мэдээсэлнүүдые зүгөөр шэлэгдэһэн яаралтай байдалай хэмжээнүүдтэ харуулха |
| `settings.schema.notifications.allowed-urgencies.label` | Allowed Urgencies | Разрешённые уровни срочности | Зүбшөөгдэһэн яаралтай байдалнууд |
| `settings.schema.notifications.blacklist.description` | Hide matching senders (app name, desktop entry, or category) | Скрывать совпадающих отправителей (название приложения, desktop-запись или категорию) | Таараха эльгээгшэдые нюуха (программын нэрэ, desktop бэшэлгэ, али категори) |
| `settings.schema.notifications.blacklist.label` | Notification Blacklist | Чёрный список уведомлений | Мэдээсэлнүүдэй хара жагсаалта |
| `settings.schema.notifications.blacklist-allow-critical.description` | Still show critical notifications from blacklisted senders | Всё равно показывать критические уведомления от отправителей из чёрного списка | Хара жагсаалтада байһан эльгээгшэдэй шухала мэдээсэлнүүдые теэд лэ харуулха |
| `settings.schema.notifications.border.description` | Draw an outline around notification toasts | Отображать контур вокруг всплывающих уведомлений | Түргэн мэдээсэлнүүдэй эргэн тойронь хүреэ зураха |
| `settings.schema.notifications.border-color.description` | Color role for the notification toast outline; fixed hex colors are also supported | Цвет контура toast; также поддерживаются фиксированные HEX-цвета | Түргэн мэдээсэлэй хүреэгэй үнгын үүргэ; тогтомол hex үнгэнүүд мүн дэмжэгдэнэ |
| `settings.schema.notifications.border-color.label` | Border Color | Цвет границы | Хүреэгэй үнгэ |
| `settings.schema.notifications.border-width.description` | Outline width of notification toasts in pixels; 0 hides the outline | Ширина контура toast в пикселях; 0 скрывает контур | Түргэн мэдээсэлнүүдэй хүреэгэй үргэн, пикселээр; 0 — хүреэ нюуха |
| `settings.schema.notifications.collapse-on-dismiss.description` | Slide remaining toasts to close gaps when one is dismissed | Сдвигать оставшиеся уведомления, закрывая промежутки после скрытия одного из них | Нэгэ түргэн мэдээсэл хаагдахада үлэһэн мэдээсэлнүүдые зай хаахаар гулсуулха |
| `settings.schema.notifications.collapse-on-dismiss.label` | Collapse on Dismiss | Свернуть при закрытии | Хаахада шахаха |
| `settings.schema.notifications.daemon.description` | Enable the built-in notification daemon | Включите встроенный демон уведомлений | Суурилагдаһан мэдээсэлэй демон аһааха |
| `settings.schema.notifications.daemon.label` | Notification Daemon | Демон уведомлений | Мэдээсэлэй демон |
| `settings.schema.notifications.filters.description` | Per-sender rules for toasts, history, and sounds; first matching enabled filter wins | Правила для toast, истории и звуков по отправителям; применяется первый подходящий включённый фильтр | Түргэн мэдээсэл, түүхэ ба абяанай эльгээгшэ бүриин дүрим; түрүүн таараһан аһаатай шүүлтүүр шиидхэнэ |
| `settings.schema.notifications.filters.label` | Notification Filters | Фильтры оповещений | Мэдээсэлэй шүүлтүүрнүүд |
| `settings.schema.notifications.follow-focused-output.description` | Show new notification toasts on the focused monitor | Показывать новые toast на мониторе в фокусе | Шэнэ түргэн мэдээсэлнүүдые анхаралай түбтэ байһан монитор дээрэ харуулха |
| `settings.schema.notifications.follow-focused-output.label` | Follow Focused Output | Следовать за монитором в фокусе | Идэбхитэй мониторые дахаха |
| `settings.schema.notifications.group-by-app.description` | Group notifications in the history tab by application | Группировать уведомления на вкладке истории по приложениям | Түүхын хабшуулгада мэдээсэлнүүдые программаар бүлэглэхэ |
| `settings.schema.notifications.group-by-app.label` | Group by Application | Группировать по приложениям | Программаар бүлэглэхэ |
| `settings.schema.notifications.history-retention-hours.description` | Automatically remove notification history entries older than the specified number of hours (0 to keep forever) | Автоматически удалять уведомления из истории старше указанного количества часов (0 - не удалять) | Заагдаһан саг хэтэрһэн мэдээсэлэй түүхын бэшэлгэнүүдые автоматаар абаха (үргэлжэ хадгалхын тула 0) |
| `settings.schema.notifications.history-retention-hours.label` | Retention Period | Срок хранения | Хадгалха хугасаа |
| `settings.schema.notifications.history-storage.description-recovery` | Saved notification history could not be authenticated or is damaged; retry after restoring the correct key, or reset private storage | Не удалось проверить подлинность сохранённой истории уведомлений или она повреждена. Повторите попытку после восстановления правильного ключа или сбросьте приватное хранилище. | Хадгалагдаһан мэдээсэлэй түүхэ баталагдабагүй али эбдэрһэн; зүб түлхюур һэргээһэн хойно дахин туршагты, али хубиин хадгаламжые хаягты |
| `settings.schema.notifications.history-storage.description-unavailable` | Encrypted notification history is not open, so notifications are kept for this session only; unlock private storage or restore the configured key, then retry | Зашифрованное хранилище истории уведомлений не открыто, поэтому уведомления сохраняются только на время текущего сеанса. Разблокируйте приватное хранилище или восстановите настроенный ключ, затем повторите попытку. | Шифрлэгдэһэн мэдээсэлэй түүхэ нээгдээгүй, тиимэһээ мэдээсэлнүүд зүгөөр энэ сеансда хадгалагдана; хубиин хадгаламжые түгжээһээ гаргагты али тохируулагдаһан түлхюурые һэргээгээд, дахин туршагты |
| `settings.schema.notifications.history-storage.label` | Notification History Storage | Хранилище истории уведомлений | Мэдээсэлэй түүхын хадгаламжа |
| `settings.schema.notifications.keep-dismissed-in-history.description` | Keep notifications in history after their toasts are dismissed | Оставлять уведомления в истории после закрытия их toast | Түргэн мэдээсэлнүүд хаагдаһан хойно мэдээсэлнүүдые түүхэдэ үлөөхэ |
| `settings.schema.notifications.keep-dismissed-in-history.label` | Keep Dismissed Notifications | Хранить закрытые уведомления | Хаагдаһан мэдээсэлнүүдые үлөөхэ |
| `settings.schema.notifications.layer.description` | Use Overlay to show notification toasts above fullscreen apps | Используйте "Оверлей", чтобы показывать всплывающие уведомления поверх полноэкранных приложений | Түргэн мэдээсэлнүүдые бүтэн дэлгэсэй программануудай дээрэ харуулхын тула Overlay хэрэглэгты |
| `settings.schema.notifications.layer.label` | Wayland Layer | Слой Wayland | Wayland давхарга |
| `settings.schema.notifications.max-visible.description` | Maximum number of notification toasts visible on screen at once (0 to fill all available space) | Максимальное количество уведомлений на экране (0 - занимать всё доступное пространство) | Дэлгэс дээрэ нэгэ доро харагдаха түргэн мэдээсэлнүүдэй дээдэ тоо (бүхы зай дүүргэхын тула 0) |
| `settings.schema.notifications.max-visible.label` | Max Visible Toasts | Количество уведомлений | Харагдаха түргэн мэдээсэлнүүдэй дээдэ тоо |
| `settings.schema.notifications.monitors.description` | Choose which monitors show notification toasts; leave empty to show on all monitors | Выберите, на каких мониторах будут отображаться всплывающие уведомления; оставьте пустым, чтобы отображалось на всех мониторах | Ямар мониторнууд түргэн мэдээсэл харуулхые шэлэхэ; бүхы мониторнууд дээрэ харуулхын тула хоосон орхигты |
| `settings.schema.notifications.newest-on-edge.description` | Place each new toast against the screen edge of its position and push older toasts away, instead of appending it at the far end of the stack | Размещать каждое новое уведомление у соответствующего края экрана, сдвигая предыдущие, вместо добавления в конец стопки | Шэнэ түргэн мэдээсэл бүриие овоолгын һүүлдэ нэмэнгүй, байрлалайнь дэлгэсэй хизаарта табижа, хуушадые холодуулха |
| `settings.schema.notifications.newest-on-edge.label` | Newest Toast on Edge | Новые уведомления у края | Шэнэ мэдээсэл хизаарта |
| `settings.schema.notifications.offset-x.description` | Absolute horizontal margin from the screen or bar edge | Абсолютный горизонтальный отступ от края экрана или панели | Дэлгэсэй али самбарай хизаарһаа хэбтээ абсолютна зай |
| `settings.schema.notifications.offset-x.label` | Horizontal Margin | Горизонтальный отступ | Хэбтээ зай |
| `settings.schema.notifications.offset-y.description` | Absolute vertical margin from the screen or bar edge | Абсолютный вертикальный отступ от края экрана или панели | Дэлгэсэй али самбарай хизаарһаа босоо абсолютна зай |
| `settings.schema.notifications.offset-y.label` | Vertical Margin | Вертикальный отступ | Босоо зай |
| `settings.schema.notifications.position.description` | Screen position for notification toasts | Положение всплывающих уведомлений на экране | Түргэн мэдээсэлнүүдэй дэлгэс дээрэхи байрлал |
| `settings.schema.notifications.position.label` | Screen Position | Положение на экране | Дэлгэс дээрэхи байрлал |
| `settings.schema.notifications.scale.description` | Scale notification toasts relative to the shell UI scale | Масштаб всплывающих уведомлений относительно масштаба интерфейса оболочки | Түргэн мэдээсэлнүүдые оболочкын интерфейсэй масштабтай харисуулан масштаблаха |
| `settings.schema.notifications.show-actions.description` | Show action buttons in notification toasts; when disabled, clicking the toast triggers its default action | Показывать кнопки действий во всплывающих уведомлениях; если отключено, клик по уведомлению запускает действие по умолчанию | Түргэн мэдээсэлнүүдтэ үйлэдэлэй тобшонуудые харуулха; унтараатай һаа, мэдээсэл дээрэ дарахада анханай үйлэдэл гүйсэдхэгдэнэ |
| `settings.schema.notifications.show-actions.label` | Show Action Buttons | Показывать кнопки действий | Үйлэдэлэй тобшонуудые харуулха |
| `settings.schema.notifications.show-app-name.description` | Show the sending application's name in notification toasts | Показывать имя отправляющего приложения во всплывающих уведомлениях | Түргэн мэдээсэлнүүдтэ эльгээһэн программын нэрые харуулха |
| `settings.schema.notifications.show-app-name.label` | Show App Name | Показывать имя приложения | Программын нэрэ харуулха |
| `settings.schema.notifications.show-progress-bar.description` | Show the progress bar on notification toasts for the remaining timeout, and as a static accent on persistent critical toasts | Показывать индикатор выполнения в уведомлениях в виде полосы, отображающей оставшееся время показа, а в постоянных критических уведомлениях — в виде статичного акцента. | Түргэн мэдээсэлнүүдтэ үлэһэн хүлеэлгын ябасын шугам харуулха, байнгын шухала мэдээсэлнүүдтэ хүдэлөөгүй тодоруулга болгон харуулха |
| `settings.schema.notifications.show-progress-bar.label` | Show Progress Bar | Показывать индикатор выполнения. | Ябасын шугам харуулха |
| `settings.schema.notifications.toast-opacity.description` | Background opacity of notification toasts | Непрозрачность фона всплывающих уведомлений | Түргэн мэдээсэлнүүдэй дэбисхэрэй тунгалаг |
| `settings.schema.notifications.toast-opacity.label` | Background Opacity | Непрозрачность фона | Дэбисхэрэй тунгалаг |
| `settings.schema.notifications.width.description` | Toast width in pixels before scaling | Ширина toast в пикселях до масштабирования | Масштаблалгаһаа урдахи түргэн мэдээсэлэй үргэн, пикселээр |
| `settings.schema.notifications.width.label` | Width | Ширина | Үргэн |

## `settings.schema.panels`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.schema.panels.border-color.description` | Outline color for floating panels; a theme role name follows the active theme, or pick a custom color | Цвет контура плавающих панелей: название роли темы использует цвет активной темы, либо можно выбрать свой цвет | Хүбөөрэ самбарнуудай хүреэгэй үнгэ; темын үүргын нэрэ идэбхитэй темые дахана, али өөрын үнгэ шэлэгты |
| `settings.schema.panels.border-color.label` | Border Color | Цвет границы | Хүреэгэй үнгэ |
| `settings.schema.panels.border-width.description` | Outline width for floating panels in pixels, 0 hides the stroke | Толщина контура плавающих панелей в пикселях, 0 — без контура | Хүбөөрэ самбарнуудай хүреэгэй үргэн, пикселээр; 0 — хүреэ нюуна |
| `settings.schema.panels.borders.description` | Draw an outline on floating panels | Рисовать контур у панелей и карточек разделов внутри панелей | Хүбөөрэ самбарнууд дээрэ хүреэ зураха |
| `settings.schema.panels.control-center-sidebar.description` | Choose how to display the sidebar | Выбор способа отображения боковой панели | Хажуугай самбарые яажа харуулхые шэлэхэ |
| `settings.schema.panels.control-center-sidebar.label` | Sidebar | Боковая панель | Хажуугай самбар |
| `settings.schema.panels.control-center-sidebar-section.description` | When opening a specific tab (volume, media etc.) | При открытии конкретной вкладки (громкость, медиа и т. д.) | Тодорхой хабшуулга нээхэдэ (шангадал, медиа г.м.) |
| `settings.schema.panels.control-center-sidebar-section.label` | Sidebar When Opening a Tab | Боковая панель при открытии вкладки | Хабшуулга нээхэдэ хажуугай самбар |
| `settings.schema.panels.control-center-tabs.description` | Choose which tabs appear in Control Center; unchecked tabs are hidden | Выберите какие вкладки отображать в центре управления; неотмеченные будут скрыты | Удирдалгын түбтэ ямар хабшуулганууд харагдахые шэлэхэ; тэмдэглээгүй хабшуулганууд нюугдана |
| `settings.schema.panels.control-center-tabs.label` | Control Center Tabs | Вкладки центра управления | Удирдалгын түбэй хабшуулганууд |
| `settings.schema.panels.control-center-width.description` | Width of the Control Center panel in pixels (compact and no-sidebar modes scale down from this) | Ширина панели Центра управления в пикселях (компактный режим и режим без боковой панели масштабируются от неё) | Удирдалгын түбэй самбарай үргэн, пикселээр (жэгдэ ба хажуугай самбаргүй гуримууд үүнһээ багадана) |
| `settings.schema.panels.control-center-width.label` | Control Center Width | Ширина центра управления | Удирдалгын түбэй үргэн |
| `settings.schema.panels.floating-layer.description` | Use Top if input method candidate windows are hidden behind floating panels; Overlay keeps panels above fullscreen content | Используйте "Сверху", если окна-кандидаты на метод ввода, скрыты за плавающими панелями; "Оверлай" удерживает панели над полноэкранным содержимым | Оруулгын аргын сонгогдохо үгэнүүдэй сонхонууд хүбөөрэ самбарнуудай саана нюугдаа һаа «Дээрэ» хэрэглэгты; Overlay самбарнуудые бүтэн дэлгэсэй агуулгын дээрэ байлгана |
| `settings.schema.panels.floating-layer.label` | Floating Panel Layer | Слой плавающей панели | Хүбөөрэ самбарнуудай давхарга |
| `settings.schema.panels.floating-offset.description` | Gap in pixels between a floating or detached panel and the bar edge | Зазор в пикселях между плавающей или откреплённой панелью и краем панели | Хүбөөрэ али һалгаһан самбар ба самбарай хизаарай хоорондохи зай, пикселээр |
| `settings.schema.panels.floating-offset.label` | Floating Offset | Отступ плавающей панели | Хүбөөрэ зай |
| `settings.schema.panels.home-avatar-border.description` | Show the accent ring around the Home tab avatar | Показывать акцентное кольцо вокруг аватара вкладки «Главная» | Гэр хабшуулгын аватарай эргэн тойронь тодоруулгын цагариг харуулха |
| `settings.schema.panels.home-avatar-border.label` | Show Avatar Border | Показывать рамку аватара | Аватарай хүреэ харуулха |
| `settings.schema.panels.home-session-button.description` | Show the session-actions button in the Home tab header | Показывать кнопку действий сеанса в заголовке главной вкладки | Гэр хабшуулгын толгойдо сеансай үйлэдэлнүүдэй тобшо харуулха |
| `settings.schema.panels.home-session-button.label` | Show Header Session Button | Кнопка сеанса в заголовке | Толгойдо сеансай тобшо харуулха |
| `settings.schema.panels.home-shortcuts.description` | Choose up to six shortcut buttons for the home tab | Выберите до шести кнопок быстрого доступа для домашней вкладки | Гэр хабшуулгада зургаан хүрэтэр түргэн тобшонуудые шэлэхэ |
| `settings.schema.panels.home-shortcuts.label` | Home Shortcuts | Ярлыки главной вкладки | Гэрэй түргэн тобшонууд |
| `settings.schema.panels.home-shortcuts-show-labels.description` | Display text labels under shortcut icons in the home tab | Отображать текстовые подписи под значками ярлыков на главной вкладке | Гэр хабшуулгада түргэн тобшонуудай тэмдэгүүдэй доро бэшэгүүдые харуулха |
| `settings.schema.panels.home-shortcuts-show-labels.label` | Show Shortcut Labels | Показывать подписи ярлыков | Түргэн тобшонуудай бэшэгүүдые харуулха |
| `settings.schema.panels.launcher-app-actions.description` | Show application action entries alongside applications in results | Отображать действия для приложений в результатах поиска | Үрэ дүнгүүдтэ программануудай хажууда программын үйлэдэлнүүдые харуулха |
| `settings.schema.panels.launcher-app-actions.label` | Show App Actions | Отображать действия для приложений | Программын үйлэдэлнүүдые харуулха |
| `settings.schema.panels.launcher-app-origin-indicator.description` | Show package origin indicators on application results | Показать индикатор происхождения пакета рядом с названием приложения | Программануудай үрэ дүнгүүд дээрэ багцын эхи үүсэбэриин тэмдэгүүдые харуулха |
| `settings.schema.panels.launcher-app-origin-indicator.label` | Show App Origin Indicators | Показывать индикаторы происхождения приложений | Программын эхи үүсэбэриин тэмдэгүүдые харуулха |
| `settings.schema.panels.launcher-auto-paste.description` | After calculator, emoji, and other copy activations, paste into the focused window (same shortcuts as clipboard auto-paste) | После копирования результатов калькулятора, эмодзи и других данных вставлять их в окно в фокусе (те же сочетания клавиш, что и для автовставки буфера обмена) | Калькулятор, эмодзи ба бусад хуулбарилгын һүүлдэ анхаралай түбтэ байһан сонхо руу оруулха (түр һанаанай автоматаар оруулгатай адли түргэн тобшонууд) |
| `settings.schema.panels.launcher-auto-paste.label` | Auto-Paste | Автоматическая вставка | Автоматаар оруулха |
| `settings.schema.panels.launcher-categories.description` | Show the All, Recently Used, and category chips under the search field | Отобразить вкладки «Все», «Недавние» и «Категории» под полем поиска | Бэдэрхэ талбариин доро «Бүгэдэ», «Һаяын хэрэглэгдэһэн» ба категоринуудай тобшонуудые харуулха |
| `settings.schema.panels.launcher-categories.label` | Show Categories | Показывать категории | Категоринуудые харуулха |
| `settings.schema.panels.launcher-category-icons-only.description` | Show only icons for application and provider categories, with full names in hover tooltips | Показывать только значки для категорий приложений и поставщиков, а полные названия отображать при наведении курсора. | Программануудай ба үйлэшэлэгшэдэй категоринуудта зүгөөр тэмдэгүүдые харуулжа, бүтэн нэрые курсор асарахада зүбшөөлгэдэ харуулха |
| `settings.schema.panels.launcher-category-icons-only.label` | Category Icons Only | Только значки категорий | Зүгөөр категоринуудай тэмдэгүүд |
| `settings.schema.panels.launcher-compact.description` | Use smaller icons and tighter result rows | Использовать меньшие значки и более плотные строки результатов | Бага тэмдэгүүд ба нягта үрэ дүнгүүдэй мүрнүүд хэрэглэхэ |
| `settings.schema.panels.launcher-compact.label` | Compact Rows | Компактные строки | Жэгдэ мүрнүүд |
| `settings.schema.panels.launcher-currency-exchange.description` | Fetch rates from third party online sources | Загружать курсы из сторонних онлайн-источников | Гуравдахи талын онлайн эхи үүсэбэринүүдһээ ханшануудые абаха |
| `settings.schema.panels.launcher-currency-exchange.label` | Currency Exchange Conversion | Конвертация валют | Валютын ханшаар хубилгалга |
| `settings.schema.panels.launcher-default-view.description` | Choose the view shown when the launcher opens without a search | Выберите режим отображения при открытии лаунчера без поискового запроса | Бэдэрэлгэгүйгөөр эхилүүлэгшэ нээгдэхэдэ харуулагдаха харагдалга шэлэхэ |
| `settings.schema.panels.launcher-default-view.label` | Default View | Вид по умолчанию | Анханай харагдалга |
| `settings.schema.panels.launcher-global-calculator.description` | Also show calculator results in unprefixed search | Показывать результаты калькулятора также в поиске без префикса | Угтабаригүй бэдэрэлгэдэ калькуляторай үрэ дүнгүүдые мүн харуулха |
| `settings.schema.panels.launcher-global-calculator.label` | Calculator in Global Search | Калькулятор в общем поиске | Юрэнхы бэдэрэлгэдэ калькулятор |
| `settings.schema.panels.launcher-global-emoji.description` | Also show emoji results in unprefixed search | Показывать результаты поиска эмодзи также в поиске без префикса | Угтабаригүй бэдэрэлгэдэ эмодзиин үрэ дүнгүүдые мүн харуулха |
| `settings.schema.panels.launcher-global-emoji.label` | Emoji in Global Search | Эмодзи в общем поиске | Юрэнхы бэдэрэлгэдэ эмодзи |
| `settings.schema.panels.launcher-global-panels.description` | Also show panels in unprefixed search | Показывать панели также в поиске без префикса | Угтабаригүй бэдэрэлгэдэ самбарнуудые мүн харуулха |
| `settings.schema.panels.launcher-global-panels.label` | Panels in Global Search | Панели в общем поиске | Юрэнхы бэдэрэлгэдэ самбарнууд |
| `settings.schema.panels.launcher-global-session.description` | Also show session actions in unprefixed search | Показывать действия сессии также в поиске без префикса | Угтабаригүй бэдэрэлгэдэ сеансай үйлэдэлнүүдые мүн харуулха |
| `settings.schema.panels.launcher-global-session.label` | Session in Global Search | Сессия в общем поиске | Юрэнхы бэдэрэлгэдэ сеанс |
| `settings.schema.panels.launcher-global-wallpaper.description` | Also show wallpapers in unprefixed search | Показывать обои также в поиске без префикса | Угтабаригүй бэдэрэлгэдэ дэбисхэр зурагуудые мүн харуулха |
| `settings.schema.panels.launcher-global-wallpaper.label` | Wallpaper in Global Search | Обои в общем поиске | Юрэнхы бэдэрэлгэдэ дэбисхэр зураг |
| `settings.schema.panels.launcher-global-windows.description` | Also show open windows in unprefixed search | Показывать открытые окна также в поиске без префикса | Угтабаригүй бэдэрэлгэдэ нээлтэй сонхонуудые мүн харуулха |
| `settings.schema.panels.launcher-global-windows.label` | Windows in Global Search | Окна в общем поиске | Юрэнхы бэдэрэлгэдэ сонхонууд |
| `settings.schema.panels.launcher-grid.description` | Show grid-capable provider results and the provider overview as an icon grid instead of rows | Показывать результаты провайдеров с поддержкой сетки и обзор провайдеров в виде сетки значков вместо списка | Торой харагдалга дэмжэдэг үйлэшэлэгшэдэй үрэ дүнгүүд ба үйлэшэлэгшэдэй тойм мүрөөр бэшэ, тэмдэгүүдэй тороор харуулха |
| `settings.schema.panels.launcher-grid.label` | Grid View | Сетка  | Торой харагдалга |
| `settings.schema.panels.launcher-ignore-mouse.description` | Ignore mouse hover, motion, and clicks inside the launcher for keyboard-only navigation | Игнорировать наведение, движение мыши и нажатия внутри лаунчера для навигации только с клавиатуры | Зүгөөр тобшолуураар шэлжэхын тула эхилүүлэгшэ соохи хулганын асаралга, хүдэлгөөн ба дарахые тоохогүй |
| `settings.schema.panels.launcher-ignore-mouse.label` | Ignore Mouse Input | Игнорировать ввод мышки | Хулганын оруулалта тоохогүй |
| `settings.schema.panels.launcher-ignored-panels.description` | Panels the panel provider never lists (e.g. authentication prompts, the setup wizard) | Панели, которые провайдер панелей никогда не показывает в списке (например, запросы аутентификации, мастер настройки) | Самбарай үйлэшэлэгшэ хэзээшье харуулдаггүй самбарнууд (жэшээлбэл, баталгаажуулгын асуудалнууд, тохируулгын мастер) |
| `settings.schema.panels.launcher-ignored-panels.label` | Panels Ignored | Игнорируемые панели | Тоогдохогүй самбарнууд |
| `settings.schema.panels.launcher-layout.description` | Full adds view tabs and a toolbar with your profile and shortcuts; Simple shows a search field, optional category chips, and results | Полный режим добавляет вкладки и панель инструментов с профилем и ярлыками; простой режим показывает строку поиска, необязательные категории и результаты | «Бүтэн» — харагдалгын хабшуулганууд ба таны профиль, түргэн тобшонуудтай хэрэгсэлэй самбар нэмэнэ; «Хүнгэн» — бэдэрхэ талбари, дуратай һаа категоринуудай тобшонууд ба үрэ дүнгүүдые харуулна |
| `settings.schema.panels.launcher-pinned-apps.description` | Desktop entry IDs shown in manual order in the Pinned view | ID записей на рабочем столе, отображаемые в ручном порядке в режиме просмотра «Закрепленные» | «Тогтоогдоһон» харагдалгада гараар тогтооһон дараалалаар харуулагдаха desktop бэшэлгын ID |
| `settings.schema.panels.launcher-prefix-calculator.description` | Trigger prefix for calculator calculations | Префикс для запуска вычислений калькулятора | Калькуляторай тоосоолгын угтабари |
| `settings.schema.panels.launcher-prefix-calculator.label` | Calculator Prefix | Префикс калькулятора | Калькуляторай угтабари |
| `settings.schema.panels.launcher-prefix-character.description` | Common prefix character used to trigger all provider prefixes (e.g. /) | Общий символ префикса, используемый для активации префиксов всех провайдеров (например, /) | Бүхы үйлэшэлэгшэдэй угтабаринуудые эхилүүлдэг нийтын угтабари тэмдэг (жэшээлбэл, /) |
| `settings.schema.panels.launcher-prefix-character.label` | Common Prefix Character | Общий символ префикса | Нийтын угтабари тэмдэг |
| `settings.schema.panels.launcher-prefix-emoji.description` | Trigger prefix for emoji search | Префикс для запуска поиска эмодзи | Эмодзи бэдэрэлгын угтабари |
| `settings.schema.panels.launcher-prefix-emoji.label` | Emoji Prefix | Префикс эмодзи | Эмодзиин угтабари |
| `settings.schema.panels.launcher-prefix-panels.description` | Trigger prefix for panel search | Префикс для запуска поиска панелей | Самбар бэдэрэлгын угтабари |
| `settings.schema.panels.launcher-prefix-panels.label` | Panels Prefix | Префикс панелей | Самбарнуудай угтабари |
| `settings.schema.panels.launcher-prefix-session.description` | Trigger prefix for session power actions | Префикс для запуска действий питания сессии | Сеансай тэжээлгын үйлэдэлнүүдэй угтабари |
| `settings.schema.panels.launcher-prefix-session.label` | Session Prefix | Префикс сессии | Сеансай угтабари |
| `settings.schema.panels.launcher-prefix-wallpaper.description` | Trigger prefix for wallpaper selector | Префикс для запуска выбора обоев | Дэбисхэр зураг шэлэгшын угтабари |
| `settings.schema.panels.launcher-prefix-wallpaper.label` | Wallpaper Prefix | Префикс обоев | Дэбисхэр зурагай угтабари |
| `settings.schema.panels.launcher-prefix-windows.description` | Trigger prefix for window search | Префикс для запуска поиска окон | Сонхо бэдэрэлгын угтабари |
| `settings.schema.panels.launcher-prefix-windows.label` | Windows Prefix | Префикс окон | Сонхонуудай угтабари |
| `settings.schema.panels.launcher-reset-usage.button` | Reset | Сбросить | Хаяха |
| `settings.schema.panels.launcher-reset-usage.description` | Clear launcher history used by Recent and usage-based sorting | Очистить историю запуска приложений, используемую в разделе «Недавние» и при сортировке по частоте использования | «Һаяын» ба хэрэглээгээр илгалгада хэрэглэгдэдэг эхилүүлэгшын түүхые сэбэрлэхэ |
| `settings.schema.panels.launcher-reset-usage.label` | Reset Usage Data | Сбросить данные об использовании | Хэрэглээнэй мэдээсэл хаяха |
| `settings.schema.panels.launcher-search-position.description` | Place the launcher toolbar at the top or bottom | Расположить панель инструментов снизу или сверху | Эхилүүлэгшын хэрэгсэлэй самбарые дээрэ али доро табиха |
| `settings.schema.panels.launcher-search-position.label` | Toolbar Position | Положение панели инструментов | Хэрэгсэлэй самбарай байрлал |
| `settings.schema.panels.launcher-session-search.description` | Include session actions (lock, suspend, reboot, shutdown, logout) in general launcher searches, not only behind the /session prefix | Включать действия сессии (блокировка, сон, перезагрузка, выключение, выход) в общий поиск лаунчера, а не только по префиксу /session | Сеансай үйлэдэлнүүдые (түгжэхэ, унтуулха, дахин эхилүүлхэ, унтарааха, сеансһаа гараха) зүгөөр /session угтабариин саана бэшэ, эхилүүлэгшын юрэнхы бэдэрэлгэдэ оруулха |
| `settings.schema.panels.launcher-session-search.label` | Enable Session Search | Включить поиск по сессиям | Сеансай бэдэрэлгэ аһааха |
| `settings.schema.panels.launcher-show-icons.description` | Show application icons in launcher results | Показывать значки приложений в результатах лаунчера | Эхилүүлэгшын үрэ дүнгүүдтэ программануудай тэмдэгүүдые харуулха |
| `settings.schema.panels.launcher-show-icons.label` | Show App Icons | Показывать значки приложений | Программануудай тэмдэгүүдые харуулха |
| `settings.schema.panels.launcher-show-navigation-labels.description` | Show text beside the Recent, Pinned, All, Categories, and Providers icons when space allows | Показывать текст рядом со значками «Недавние», «Закреплённые», «Все», «Категории» и «Провайдеры», если позволяет место | Зай хүрэхэдэ «Һаяын», «Тогтоогдоһон», «Бүгэдэ», «Категоринууд» ба «Үйлэшэлэгшэд» тэмдэгүүдэй хажууда текст харуулха |
| `settings.schema.panels.launcher-show-navigation-labels.label` | Show Navigation Labels | Показывать подписи навигации | Шэлжэлгын бэшэгүүдые харуулха |
| `settings.schema.panels.launcher-show-session-button.description` | Show a shortcut to the configured session actions | Показывать кнопку для доступа к действиям сессии | Тохируулагдаһан сеансай үйлэдэлнүүд руу түргэн тобшо харуулха |
| `settings.schema.panels.launcher-show-session-button.label` | Show Session Button | Кнопка сессии | Сеансай тобшо харуулха |
| `settings.schema.panels.launcher-show-settings-button.description` | Show a shortcut to Noctalia Settings | Показывать кнопку настроек Noctalia | Noctalia-гай Тохиргоо руу түргэн тобшо харуулха |
| `settings.schema.panels.launcher-show-settings-button.label` | Show Settings Button | Кнопка настроек | Тохиргоонуудай тобшо харуулха |
| `settings.schema.panels.launcher-sort-by-usage.description` | Prioritize frequently used results in normal browsing and search | Приоритезировать часто используемые результаты при обычном просмотре и поиске | Юрын харалгада ба бэдэрэлгэдэ олоор хэрэглэгдэдэг үрэ дүнгүүдые түрүүлэн харуулха |
| `settings.schema.panels.launcher-sort-by-usage.label` | Sort by Usage | Сортировать по использованию | Хэрэглээгээр илгаха |
| `settings.schema.panels.launcher-track-usage.description` | Record launcher history for Recent and usage-based sorting | Сохранять историю запуска приложений для сортировки в разделе «Недавние» и по частоте использования | «Һаяын» ба хэрэглээгээр илгалгын тула эхилүүлэгшын түүхые бэшэжэ абаха |
| `settings.schema.panels.launcher-track-usage.label` | Track Usage | Отслеживать использование | Хэрэглээ тоолохо |
| `settings.schema.panels.launcher-width.description` | Set the launcher panel width | Ширина лаунчера | Эхилүүлэгшын самбарай үргэн тохируулха |
| `settings.schema.panels.launcher-width.label` | Launcher Width | Ширина лаунчера | Эхилүүлэгшын үргэн |
| `settings.schema.panels.list-item-background.description` | Draw a rounded background behind each launcher and clipboard list item | Рисовать скруглённый фон за каждым элементом списков лаунчера и буфера обмена | Эхилүүлэгшын ба түр һанаанай жагсаалтын элемент бүриин саана бүмбэгэр дэбисхэр зураха |
| `settings.schema.panels.list-item-background.label` | List Item Background | Фон элементов списка | Жагсаалтын элементэй дэбисхэр |
| `settings.schema.panels.open-near-click-clipboard.description` | When opened by clicking its bar widget, open the clipboard next to the widget instead of at its Position | При открытии нажатием на виджет панели открывать буфер обмена рядом с виджетом, а не в заданной позиции | Самбарай виджет дээрэ дарахада түр һанаае Байрлалдань бэшэ, виджедэй хажууда нээхэ |
| `settings.schema.panels.open-near-click-clipboard.label` | Open Near Clicked Widget | Открывать рядом с нажатым виджетом | Дарагдаһан виджедэй хажууда нээхэ |
| `settings.schema.panels.open-near-click-control-center.description` | When opened by clicking its bar widget, open Control Center next to the widget instead of at its Position | При открытии нажатием на виджет панели открывать центр управления рядом с виджетом, а не в заданной позиции | Самбарай виджет дээрэ дарахада Удирдалгын түбые Байрлалдань бэшэ, виджедэй хажууда нээхэ |
| `settings.schema.panels.open-near-click-control-center.label` | Open Near Clicked Widget | Открывать рядом с нажатым виджетом | Дарагдаһан виджедэй хажууда нээхэ |
| `settings.schema.panels.open-near-click-launcher.description` | When opened by clicking its bar widget, open the launcher next to the widget instead of at its Position | When opened by clicking its bar widget, open the launcher next to the widget instead of at its Position | Самбарай виджет дээрэ дарахада эхилүүлэгшые Байрлалдань бэшэ, виджедэй хажууда нээхэ |
| `settings.schema.panels.open-near-click-launcher.label` | Open Near Clicked Widget | Открывать рядом с нажатым виджетом | Дарагдаһан виджедэй хажууда нээхэ |
| `settings.schema.panels.open-near-click-session.description` | When opened by clicking its bar widget, open the session panel next to the widget instead of at its Position | При открытии нажатием на виджет панели открывать окно выбора обоев рядом с виджетом, а не в заданной позиции | Самбарай виджет дээрэ дарахада сеансай самбарые Байрлалдань бэшэ, виджедэй хажууда нээхэ |
| `settings.schema.panels.open-near-click-session.label` | Open Near Clicked Widget | Открывать рядом с нажатым виджетом | Дарагдаһан виджедэй хажууда нээхэ |
| `settings.schema.panels.open-near-click-wallpaper.description` | When opened by clicking its bar widget, open the wallpaper picker next to the widget instead of at its Position | При открытии нажатием на виджет панели открывать окно выбора обоев рядом с виджетом, а не в заданной позиции | Самбарай виджет дээрэ дарахада дэбисхэр зураг шэлэгшые Байрлалдань бэшэ, виджедэй хажууда нээхэ |
| `settings.schema.panels.open-near-click-wallpaper.label` | Open Near Clicked Widget | Открывать рядом с нажатым виджетом | Дарагдаһан виджедэй хажууда нээхэ |
| `settings.schema.panels.panel-anchor-bar.description` | Bar panels attach to when opened; leave empty to follow the widget, shortcut, or dock that opened them | Панели прикрепляются при открытии; оставьте пустым, чтобы следовать за виджетом, ярлыком или доком, с помощью которых они были открыты | Самбарнууд нээгдэхэдээ залгагдаха самбар; нээһэн виджет, түргэн тобшо али докые дахахын тула хоосон орхигты |
| `settings.schema.panels.panel-anchor-bar.label` | Anchor Bar | Привязка панели | Залгаха самбар |
| `settings.schema.panels.placement-clipboard.description` | Choose whether the clipboard attaches to the bar or floats at a chosen screen position | Выберите, будет ли буфер обмена прикрепляться к панели или будет плавающим в определённом положении на экране | Түр һанаа самбарта залгагдаха, али дэлгэсэй шэлэгдэһэн байрлалда хүбөөрэ байхые шэлэхэ |
| `settings.schema.panels.placement-clipboard.label` | Placement | Размещение | Байрлуулга |
| `settings.schema.panels.placement-control-center.description` | Choose whether Control Center attaches to the bar or floats at a chosen screen position | Выберите, будет ли Центр управления прикрепляться к панели или будет плавающим в определённом положении на экране | Удирдалгын түб самбарта залгагдаха, али дэлгэсэй шэлэгдэһэн байрлалда хүбөөрэ байхые шэлэхэ |
| `settings.schema.panels.placement-control-center.label` | Placement | Размещение | Байрлуулга |
| `settings.schema.panels.placement-launcher.description` | Choose whether the launcher attaches to the bar or floats at a chosen screen position | Выберите, будет ли лаунчер прикреплён к панели или будет плавающим в определённом положении на экране | Эхилүүлэгшэ самбарта залгагдаха, али дэлгэсэй шэлэгдэһэн байрлалда хүбөөрэ байхые шэлэхэ |
| `settings.schema.panels.placement-launcher.label` | Placement | Размещение | Байрлуулга |
| `settings.schema.panels.placement-polkit.description` | Choose whether the polkit prompt attaches to the bar or floats at a chosen screen position | Выберите, будет ли подсказка polkit прикрепляться к панели или перемещаться в выбранном положении экрана | Polkit асуудал самбарта залгагдаха, али дэлгэсэй шэлэгдэһэн байрлалда хүбөөрэ байхые шэлэхэ |
| `settings.schema.panels.placement-polkit.label` | Placement | Размещение | Байрлуулга |
| `settings.schema.panels.placement-session.description` | Choose whether the session panel attaches to the bar or floats at a chosen screen position | Выберите, будет ли меню сеанса прикрепляться к панели или будет плавающим | Сеансай самбар самбарта залгагдаха, али дэлгэсэй шэлэгдэһэн байрлалда хүбөөрэ байхые шэлэхэ |
| `settings.schema.panels.placement-session.label` | Placement | Размещение | Байрлуулга |
| `settings.schema.panels.placement-wallpaper.description` | Choose whether the wallpaper picker attaches to the bar or floats at a chosen screen position | Выберите, будет ли средство выбора обоев прикрепляться к панели или будет плавающим в определённом положении на экране | Дэбисхэр зураг шэлэгшэ самбарта залгагдаха, али дэлгэсэй шэлэгдэһэн байрлалда хүбөөрэ байхые шэлэхэ |
| `settings.schema.panels.placement-wallpaper.label` | Placement | Размещение | Байрлуулга |
| `settings.schema.panels.position-clipboard.description` | Floating: where the clipboard sits on screen; Follow Bar keeps it near the bar. Attached: a position along the bar's edge aligns it to that end of the bar | Плавающая: положение панели на экране; «Следовать за панелью» размещает её рядом с панелью. Прикреплённая: выбранное положение вдоль края панели выравнивает её по соответствующему краю панели | Хүбөөрэ: түр һанаа дэлгэсэй хаана байха; «Самбар дахаха» — самбарай дэргэдэ байлгана. Залгаатай: самбарай хизаар дагуу байрлал тэрэниие самбарай тэрэ захада тааруулна |
| `settings.schema.panels.position-clipboard.label` | Position | Позиция | Байрлал |
| `settings.schema.panels.position-control-center.description` | Floating: where Control Center sits on screen; Follow Bar keeps it near the bar. Attached: a position along the bar's edge aligns it to that end of the bar | Плавающая: положение буфера обмена на экране; «Следовать за панелью» размещает его рядом с панелью. Прикреплённая: выбранное положение вдоль края панели выравнивает буфер обмена по соответствующему краю панели | Хүбөөрэ: Удирдалгын түб дэлгэсэй хаана байха; «Самбар дахаха» — самбарай дэргэдэ байлгана. Залгаатай: самбарай хизаар дагуу байрлал тэрэниие самбарай тэрэ захада тааруулна |
| `settings.schema.panels.position-control-center.label` | Position | Позиция | Байрлал |
| `settings.schema.panels.position-launcher.description` | Floating: where the launcher sits on screen; Follow Bar keeps it near the bar. Attached: a position along the bar's edge aligns it to that end of the bar | Плавающая: положение лаунчера на экране; «Следовать за панелью» размещает его рядом с панелью. Прикреплённая: выбранное положение вдоль края панели выравнивает лаунчер по соответствующему краю панели | Хүбөөрэ: эхилүүлэгшэ дэлгэсэй хаана байха; «Самбар дахаха» — самбарай дэргэдэ байлгана. Залгаатай: самбарай хизаар дагуу байрлал тэрэниие самбарай тэрэ захада тааруулна |
| `settings.schema.panels.position-launcher.label` | Position | Позиция | Байрлал |
| `settings.schema.panels.position-polkit.description` | Floating: where the polkit prompt sits on screen; Follow Bar keeps it near the bar. Attached: a position along the bar's edge aligns it to that end of the bar | Плавающая: положение запроса polkit на экране; «Следовать за панелью» размещает его рядом с панелью. Прикреплённая: выбранное положение вдоль края панели выравнивает запрос по соответствующему краю панели | Хүбөөрэ: polkit асуудал дэлгэсэй хаана байха; «Самбар дахаха» — самбарай дэргэдэ байлгана. Залгаатай: самбарай хизаар дагуу байрлал тэрэниие самбарай тэрэ захада тааруулна |
| `settings.schema.panels.position-polkit.label` | Position | Позиция | Байрлал |
| `settings.schema.panels.position-session.description` | Floating: where the session panel sits on screen; Follow Bar keeps it near the bar. Attached: a position along the bar's edge aligns it to that end of the bar | Плавающая: положение панели сеанса на экране; «Следовать за панелью» размещает её рядом с панелью. Прикреплённая: выбранное положение вдоль края панели выравнивает её по соответствующему краю панели | Хүбөөрэ: сеансай самбар дэлгэсэй хаана байха; «Самбар дахаха» — самбарай дэргэдэ байлгана. Залгаатай: самбарай хизаар дагуу байрлал тэрэниие самбарай тэрэ захада тааруулна |
| `settings.schema.panels.position-session.label` | Position | Позиция | Байрлал |
| `settings.schema.panels.position-wallpaper.description` | Floating: where the wallpaper picker sits on screen; Follow Bar keeps it near the bar. Attached: a position along the bar's edge aligns it to that end of the bar | Плавающая: положение окна выбора обоев на экране; «Следовать за панелью» размещает его рядом с панелью. Прикреплённая: выбранное положение вдоль края панели выравнивает окно по соответствующему краю панели | Хүбөөрэ: дэбисхэр зураг шэлэгшэ дэлгэсэй хаана байха; «Самбар дахаха» — самбарай дэргэдэ байлгана. Залгаатай: самбарай хизаар дагуу байрлал тэрэниие самбарай тэрэ захада тааруулна |
| `settings.schema.panels.position-wallpaper.label` | Position | Позиция | Байрлал |
| `settings.schema.panels.shadow.description` | Cast the global surface shadow from panel surfaces | Отбрасывать глобальную тень от поверхностей панелей | Самбарнуудай гадарганууд һүүдэр унагааха |
| `settings.schema.panels.transparency-mode.description` | Panel glass style, including floating panel opacity and card translucency | Стиль прозрачности панели, включая плавающие панели и полупрозрачность карточек | Самбарай шэлэн хэб, хүбөөрэ самбарай тунгалаг ба карточкануудай тунгалаг оролсоно |
| `settings.schema.panels.transparency-mode.label` | Transparency | Прозрачность | Тунгалаг |
| `settings.schema.panels.wallpaper-show-names.description` | Caption each thumbnail with its file name in the wallpaper picker. | Показывать имя файла под каждой миниатюрой в окне выбора обоев | Дэбисхэр зураг шэлэгшэдэ жэжэг зураг бүриин доро файлайнь нэрые бэшэхэ. |
| `settings.schema.panels.wallpaper-show-names.label` | Show File Names | Показывать названия файлов | Файлнуудай нэрэ харуулха |

## `settings.schema.power`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.schema.power.session-actions.description` | Session panel entries, order, custom commands, and icons | Элементы панели сеанса, их порядок, пользовательские команды и значки | Сеансай самбарай мүрнүүд, дараалал, өөрын командануудые ба тэмдэгүүд |
| `settings.schema.power.session-actions.label` | Entries | Пункты | Мүрнүүд |
| `settings.schema.power.session-grid.description` | Display session panel actions in a grid layout | Отображать кнопки панели сессии в виде сетки | Сеансай самбарай үйлэдэлнүүдые тороор харуулха |
| `settings.schema.power.session-grid.label` | Grid Layout | В виде таблицы | Торой байрлуулга |
| `settings.schema.power.session-grid-columns.description` | Number of columns for the grid layout | Количество колонок в таблице | Торой баганануудай тоо |
| `settings.schema.power.session-grid-columns.label` | Columns | Колонки | Баганан |
| `settings.schema.power.session-show-shortcuts.description` | Show or hide the shortcut hints | Показывать подсказки горячих клавиш | Түргэн тобшонуудай заабари харуулха али нюуха |
| `settings.schema.power.session-show-shortcuts.label` | Show Shortcuts | Горячие клавиши | Түргэн тобшонуудые харуулха |

## `settings.schema.services`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.schema.services.audio-overdrive.description` | Allow volume above 100% | Разрешить громкость выше 100% | 100%-һаа дээшэ шангадал зүбшөөхэ |
| `settings.schema.services.audio-overdrive.label` | Audio Overdrive | Усиление громкости | Абяанай хэтэ шангадал |
| `settings.schema.services.bluetooth-connect-when-enabled.description` | Connect paired, trusted devices when Bluetooth turns on, at startup, and after resume | Подключать сопряжённые доверенные устройства при включении Bluetooth, запуске системы и выходе из спящего режима | Bluetooth аһаахада, эхилхэдэ ба һэргэһэн хойно хослогдоһон, найдабаритай түхеэрэмжэнүүдые холбохо |
| `settings.schema.services.bluetooth-connect-when-enabled.label` | Connect Devices When Bluetooth Turns On | Подключать устройства при включении Bluetooth | Bluetooth аһаахада түхеэрэмжэнүүдые холбохо |
| `settings.schema.services.bluetooth-connection-notifications.description` | Show a notification when a Bluetooth device connects or disconnects on its own, or when a connection you start fails | Показывать уведомление при автоматическом подключении или отключении Bluetooth-устройства, а также при неудачной попытке подключения | Bluetooth түхеэрэмжэ өөрөө холбогдохо али һалгахада, али таны эхилүүлһэн холболго бүтэхэгүй үедэ мэдээсэл харуулха |
| `settings.schema.services.bluetooth-connection-notifications.label` | Device Connection Notifications | Уведомления о подключении устройств | Түхеэрэмжын холболгын мэдээсэлнүүд |
| `settings.schema.services.calendar.description` | Show events from your online calendar accounts | Показывать события из ваших учётных записей онлайн-календарей | Онлайн литын бүридхэлгын бэшэгүүдһээ үйлэ ябадалнуудые харуулха |
| `settings.schema.services.calendar-add.button` | Add Account | Добавить учётную запись | Бүридхэлгын бэшэг нэмэхэ |
| `settings.schema.services.calendar-add.description` | Add iCloud, CalDAV, Google accounts, or an ICS URL | Добавить учётные записи iCloud, CalDAV, Google или ICS URL | iCloud, CalDAV, Google бүридхэлгын бэшэгүүд али ICS URL нэмэхэ |
| `settings.schema.services.calendar-add.label` | Calendar Accounts | Учётные записи календаря | Литын бүридхэлгын бэшэгүүд |
| `settings.schema.services.calendar-credentials.description-cancelled` | The Secret Service prompt was cancelled; retry when you are ready | Запрос Secret Service был отменён; повторите попытку, когда будете готовы | Secret Service асуудал болюулагдаба; бэлэн болоходоо дахин туршагты |
| `settings.schema.services.calendar-credentials.description-error` | Calendar credentials could not be accessed through Secret Service | Не удалось получить доступ к учётным данным календаря через Secret Service | Литын нэбтэрхэ мэдээсэлдэ Secret Service-ээр хүрэжэ шадабагүй |
| `settings.schema.services.calendar-credentials.description-locked` | Calendar credentials are locked or access was denied; unlock Secret Service and retry | Учётные данные календаря заблокированы или доступ запрещён; разблокируйте Secret Service и повторите попытку | Литын нэбтэрхэ мэдээсэл түгжээтэй али хүрэлгэ хориглогдоо; Secret Service түгжээһээ гаргаад, дахин туршагты |
| `settings.schema.services.calendar-credentials.description-migration` | Plaintext calendar credentials are waiting to be moved into Secret Service; they are not used for calendar sync | Незашифрованные учётные данные календаря ожидают переноса в Secret Service; они не используются для синхронизации календаря | Шифрлэгдээгүй литын нэбтэрхэ мэдээсэл Secret Service руу шэлжүүлэгдэхые хүлеэжэ байна; литэ таарулгада хэрэглэгдэнэгүй |
| `settings.schema.services.calendar-credentials.description-opening` | Calendar credentials are being opened through Secret Service | Учётные данные календаря открываются через Secret Service | Литын нэбтэрхэ мэдээсэл Secret Service-ээр нээгдэжэ байна |
| `settings.schema.services.calendar-credentials.description-unavailable` | No Secret Service provider is available in this session | В этой сессии недоступна служба хранения паролей (Secret Service) | Энэ сеансда Secret Service үйлэшэлэгшэ үгы |
| `settings.schema.services.calendar-credentials.label` | Calendar Credential Storage | Хранилище учётных данных календаря | Литын нэбтэрхэ мэдээсэлэй хадгаламжа |
| `settings.schema.services.calendar-dedupe-events.description` | Collapse an event that appears in more than one of your calendars into a single entry | Объединять события из разных календарей в одну запись | Хэдэн литэдэ харагдадаг үйлэ ябадалые нэгэ бэшэлгэ болгон нэгэдхэхэ |
| `settings.schema.services.calendar-dedupe-events.label` | Merge Duplicate Events | Объединять повторяющиеся события | Дабтагдаһан үйлэ ябадалнуудые нэгэдхэхэ |
| `settings.schema.services.calendar-dedupe-ignore-patterns.description` | Regular expressions removed from an event title before it is compared, so titles that differ only by a matched part still merge | Регулярные выражения удаляются из названий событий перед сравнением, поэтому названия, отличающиеся только совпадающей частью, объединяются | Үйлэ ябадалай нэрэһээ харисуулхаһаа урид абагдаха регуляр илэрхэйлэлнүүд; зүгөөр таараһан хэһэгээрээ илгаатай нэрэнүүд нэгэдхэгдэнэ |
| `settings.schema.services.calendar-dedupe-ignore-patterns.label` | Ignore in Title When Merging | Игнорировать в названии при объединении | Нэгэдхэхэдэ нэрэ соо тоохогүй |
| `settings.schema.services.calendar-digest-time.description` | Time of day for a single notification listing all-day events. Leave empty to disable. | Время показа одного уведомления со списком событий на весь день; оставьте пустым, чтобы отключить | Бүтэн үдэрэй үйлэ ябадалнуудые жагсааха ганса мэдээсэлэй саг. Унтараахын тула хоосон орхигты. |
| `settings.schema.services.calendar-digest-time.label` | All-Day Digest Time | Время сводки событий на весь день | Бүтэн үдэрэй тоймой саг |
| `settings.schema.services.calendar-edit.button` | Edit | Редактировать | Заһаха |
| `settings.schema.services.calendar-edit.button-reconnect` | Reconnect | Переподключиться | Дахин холбохо |
| `settings.schema.services.calendar-event-date-format.description` | The date format shown above the event list in calendar views | Формат даты в списке событий календаря | Литын харагдалгада үйлэ ябадалай жагсаалтын дээрэ харуулагдаха һара үдэрэй хэлбэри |
| `settings.schema.services.calendar-event-date-format.label` | Event Date Format | Формат даты событий | Үйлэ ябадалай һара үдэрэй хэлбэри |
| `settings.schema.services.calendar-event-time-format.description` | The time format shown for calendar events in calendar views | Формат времени в списке событий календаря | Литын харагдалгада үйлэ ябадалнуудай сагай хэлбэри |
| `settings.schema.services.calendar-event-time-format.label` | Event Time Format | Формат времени событий | Үйлэ ябадалай сагай хэлбэри |
| `settings.schema.services.calendar-hide-past-events.description` | Hide today's finished events from the event list; when off, all past events are shown | Скрывать завершённые события за сегодня из списка; если отключено, отображаются все прошедшие события | Мүнөөдэрэй дууһаһан үйлэ ябадалнуудые жагсаалтаһаа нюуха; унтараатай һаа, бүхы үнгэрһэн үйлэ ябадалнууд харагдана |
| `settings.schema.services.calendar-hide-past-events.label` | Hide Past Events | Скрывать прошедшие события | Үнгэрһэн үйлэ ябадалнуудые нюуха |
| `settings.schema.services.calendar-past-events-threshold.description` | With Hide Past Events on, keep today's events visible for this many minutes after they end (0 hides them as soon as they end) | При включённом скрытии прошедших событий показывать события за сегодня ещё столько минут после их завершения (0 — скрывать сразу после завершения) | «Үнгэрһэн үйлэ ябадалнуудые нюуха» аһаатай үедэ мүнөөдэрэй үйлэ ябадалнуудые дууһаһанай һүүлдэ энэ хэды минутада харуулха (0 — дууһамсаар нюуха) |
| `settings.schema.services.calendar-past-events-threshold.label` | Past Events Threshold | Порог скрытия прошедших событий | Үнгэрһэн үйлэ ябадалнуудай хизаар |
| `settings.schema.services.calendar-refresh-interval.description` | How often to sync calendar events (minutes) | Как часто синхронизировать события календаря (минуты) | Литын үйлэ ябадалнуудые хэр зэргэ дабтан таарулха (минута) |
| `settings.schema.services.calendar-refresh-interval.label` | Refresh Interval | Интервал обновления | Шэнэлэлгын үе |
| `settings.schema.services.calendar-reminder-lead.description` | How far ahead to notify for events that set no reminder of their own. | За какое время напоминать о событиях, у которых нет собственного напоминания | Өөрын һануулгагүй үйлэ ябадалнуудта хэр урид мэдээсэхэ. |
| `settings.schema.services.calendar-reminder-lead.label` | Default Reminder Lead | Время напоминания по умолчанию | Һануулгын анханай урид саг |
| `settings.schema.services.calendar-reminder-use-event.description` | Honor the reminder set on each event. When off, every event uses the default lead time. | Использовать напоминания, заданные в самих событиях; если выключено, все события используют время по умолчанию | Үйлэ ябадал бүриин һануулга дахаха. Унтараатай һаа, бүхы үйлэ ябадалнууд анханай урид сагые хэрэглэнэ. |
| `settings.schema.services.calendar-reminder-use-event.label` | Use Event Reminders | Использовать напоминания событий | Үйлэ ябадалай һануулганууд хэрэглэхэ |
| `settings.schema.services.calendar-reminders.description` | Notify before an event starts. | Уведомлять до начала события | Үйлэ ябадал эхилхэһээ урид мэдээсэхэ. |
| `settings.schema.services.calendar-reminders.label` | Calendar Reminders | Напоминания календаря | Литын һануулганууд |
| `settings.schema.services.calendar-show-events-location.description` | Show each event's location below its time in the event list | Показывать место проведения каждого события под временем в списке событий | Үйлэ ябадалай жагсаалтада үйлэ ябадал бүриин байдаг газарые сагайнь доро харуулха |
| `settings.schema.services.calendar-storage.description-cancelled` | The encrypted storage prompt was cancelled; calendar events remain available for this session only | Запрос зашифрованного хранилища был отменён; события календаря останутся доступными только до конца этого сеанса | Шифрлэгдэһэн хадгаламжын асуудал болюулагдаба; литын үйлэ ябадалнууд зүгөөр энэ сеансда хүрэмжэтэй |
| `settings.schema.services.calendar-storage.description-error` | The encrypted calendar event cache could not be opened or saved | Не удалось открыть или сохранить зашифрованный кэш событий календаря | Литын үйлэ ябадалнуудай шифрлэгдэһэн кэш нээгдэбэгүй али хадгалагдабагүй |
| `settings.schema.services.calendar-storage.description-locked` | Encrypted storage is locked or access was denied; fix access and retry | Зашифрованное хранилище заблокировано или в доступе отказано; исправьте ошибку доступа и повторите попытку | Шифрлэгдэһэн хадгаламжа түгжээтэй али хүрэлгэ хориглогдоо; хүрэлгые заһаад, дахин туршагты |
| `settings.schema.services.calendar-storage.description-migration` | The plaintext calendar event cache is waiting to be encrypted; it is preserved until migration succeeds | Незашифрованный кэш событий календаря ожидает шифрования; он сохраняется до успешного завершения миграции | Литын үйлэ ябадалнуудай шифрлэгдээгүй кэш шифрлэгдэхые хүлеэжэ байна; шэлжүүлгэ бүтэтэр хадгалагдана |
| `settings.schema.services.calendar-storage.description-missing-key` | The calendar event cache key is missing; account credentials use separate storage (existing cache files have been preserved) | Ключ кэша событий календаря отсутствует; учётные данные используют отдельное хранилище (существующие файлы кэша сохранены) | Литын үйлэ ябадалнуудай кэшэй түлхюур үгы; бүридхэлгын бэшэгүүдэй нэбтэрхэ мэдээсэл тусгай хадгаламжада байна (байһан кэш файлнууд хадгалагдаа) |
| `settings.schema.services.calendar-storage.description-opening` | The encrypted calendar event cache is being opened | Открывается зашифрованный кэш событий календаря | Литын үйлэ ябадалнуудай шифрлэгдэһэн кэш нээгдэжэ байна |
| `settings.schema.services.calendar-storage.description-recovery` | The calendar event cache could not be authenticated or is damaged; retry after restoring the correct key, or reset private storage | Не удалось проверить подлинность кэша событий календаря, либо он повреждён; повторите попытку после восстановления правильного ключа или сбросьте личное хранилище | Литын үйлэ ябадалнуудай кэш баталагдабагүй али эбдэрһэн; зүб түлхюур һэргээһэн хойно дахин туршагты, али хубиин хадгаламжые хаягты |
| `settings.schema.services.calendar-storage.description-unavailable` | No Secret Service provider is available; calendar events remain available for this session only | Провайдер Secret Service недоступен; события календаря останутся доступными только до конца этого сеанса | Secret Service үйлэшэлэгшэ үгы; литын үйлэ ябадалнууд зүгөөр энэ сеансда хүрэмжэтэй |
| `settings.schema.services.calendar-storage.label` | Calendar Event Storage | Хранилище событий календаря | Литын үйлэ ябадалнуудай хадгаламжа |
| `settings.schema.services.calendar-week-numbers.description` | Show ISO 8601 week numbers alongside the calendar grid | Показывать номера недель по ISO 8601 рядом с сеткой календаря | Литын торой хажууда ISO 8601 долоо хоногой дугаарнуудые харуулха |
| `settings.schema.services.calendar-week-numbers.label` | Week Numbers | Номера недель | Долоо хоногой дугаарнууд |
| `settings.schema.services.custom-schedule.description` | Use manual sunrise/sunset times instead of computing from coordinates | Использовать заданное вручную время восхода и заката вместо вычисления по координатам | Координатнуудһаа тоосоолхын орондо наран гарахын/һуухын сагые гараар табиха |
| `settings.schema.services.custom-schedule.label` | Custom Schedule | Пользовательское расписание | Өөрын хуури |
| `settings.schema.services.day-temperature.description` | Color temperature during the day (Kelvin) | Цветовая температура днём (Кельвин) | Үдэрэй үнгын температура (Кельвин) |
| `settings.schema.services.day-temperature.label` | Day Temperature | Дневная температура | Үдэрэй температура |
| `settings.schema.services.ddcutil.description` | Control external monitor brightness via DDC/CI | Управление яркостью внешнего монитора через DDC/CI | Гадаада мониторой ялагарые DDC/CI-аар удирдаха |
| `settings.schema.services.ddcutil.label` | DDC/CI (ddcutil) | DDC/CI (ddcutil) | DDC/CI (ddcutil) |
| `settings.schema.services.ddcutil.requires-ddcutil` | Install ddcutil to enable DDC/CI brightness control | Установите ddcutil, чтобы включить управление яркостью DDC/CI | DDC/CI ялагарай удирдалга аһаахын тула ddcutil һуулгагты |
| `settings.schema.services.force-night-light.description` | Always apply night light regardless of time | Всегда применять ночной свет независимо от времени | Сагһаа үл хамааран һүниин гэрэл хододоо хэрэглэхэ |
| `settings.schema.services.force-night-light.label` | Force Night Light | Принудительный ночной свет | Һүниин гэрэл албадан аһааха |
| `settings.schema.services.latitude.description` | Manual latitude for the sunrise/sunset schedule, used when auto-locate and address are off | Широта вручную для расписания восхода и заката, используется, когда автоопределение местоположения и адрес отключены | Наран гарахын/һуухын хуурида гараар табиха үргэрэг; автоматаар байрлал элирүүлгэ ба хаяг унтараатай үедэ хэрэглэгдэнэ |
| `settings.schema.services.latitude.label` | Latitude | Широта | Үргэрэг |
| `settings.schema.services.location-address.description` | City or address to locate, used when auto-locate is off | Город или адрес для поиска, используется, когда автоопределение местоположения отключено | Байрлал элирүүлхэ хото али хаяг; автоматаар элирүүлгэ унтараатай үедэ хэрэглэгдэнэ |
| `settings.schema.services.location-address.placeholder` | City, Country | Город, страна | Хото, Орон |
| `settings.schema.services.location-auto-locate.description` | Detect your location automatically from your IP address via noctalia.dev | Автоматически определять местоположение по IP-адресу через noctalia.dev | Таны байрлалые IP хаягһаань noctalia.dev-ээр автоматаар элирүүлхэ |
| `settings.schema.services.location-auto-locate.label` | Auto-Locate (IP) | Автоматическое определение местоположения (IP) | Байрлалые автоматаар элирүүлхэ (IP) |
| `settings.schema.services.longitude.description` | Manual longitude for the sunrise/sunset schedule, used when auto-locate and address are off | Долгота вручную для расписания восхода и заката, используется, когда автоопределение местоположения и адрес отключены | Наран гарахын/һуухын хуурида гараар табиха уртараг; автоматаар байрлал элирүүлгэ ба хаяг унтараатай үедэ хэрэглэгдэнэ |
| `settings.schema.services.longitude.label` | Longitude | Долгота | Уртараг |
| `settings.schema.services.minimum-brightness.description` | Prevent the screen from going completely dark | Не позволяет экрану становиться полностью тёмным | Дэлгэсые бүрин харанхы болохоһоо һэргылхэ |
| `settings.schema.services.minimum-brightness.label` | Minimum Brightness | Минимальная яркость | Доодо ялагар |
| `settings.schema.services.mpris-blacklist.description` | Players to ignore for media controls and Now Playing | Плееры, которые нужно игнорировать в управлении медиа и блоке "Сейчас воспроизводится" | Медиа удирдалгада ба «Мүнөө наадажа байна» хэһэгтэ тоогдохогүй плеернүүд |
| `settings.schema.services.mpris-blacklist.label` | MPRIS Player Blacklist | Чёрный список MPRIS-плееров | MPRIS плеернүүдэй хара жагсаалта |
| `settings.schema.services.night-light.description` | Shift screen colors warmer at night | Делать цвета экрана теплее ночью | Һүнидөө дэлгэсэй үнгэнүүдые дулаан болгохо |
| `settings.schema.services.night-light.requires-gamma-control` | Compositor does not support gamma control | Композитор не поддерживает гамма-контроль | Композитор гамма удирдалга дэмжэдэггүй |
| `settings.schema.services.night-temperature.description` | Color temperature at night (Kelvin) | Цветовая температура ночью (Кельвин) | Һүниин үнгын температура (Кельвин) |
| `settings.schema.services.night-temperature.label` | Night Temperature | Ночная температура | Һүниин температура |
| `settings.schema.services.notification-sound.description` | Sound file used for notification feedback | Звуковой файл для отклика уведомлений | Мэдээсэлэй абяанда хэрэглэгдэхэ абяанай файл |
| `settings.schema.services.notification-sound.label` | Notification Sound | Звук уведомления | Мэдээсэлэй абяан |
| `settings.schema.services.notification-sound.placeholder` | /path/to/sound.wav | /path/to/sound.wav | /path/to/sound.wav |
| `settings.schema.services.notification-sounds.description` | Play a sound when notifications arrive | Воспроизводить звук при получении уведомлений | Мэдээсэл ерэхэдэ абяан наадуулха |
| `settings.schema.services.notification-sounds.label` | Notification Sounds | Звуки уведомлений | Мэдээсэлнүүдэй абяан |
| `settings.schema.services.power-sounds.description` | Play a sound when the charger connects or disconnects | Воспроизводить звук при подключении и отключении зарядного устройства | Заряд үгэгшэ залгагдахада али һалгахада абяан наадуулха |
| `settings.schema.services.power-sounds.label` | Power Sounds | Звуки питания | Тэжээлгын абяанууд |
| `settings.schema.services.scheduled-brightness.description` | Enable automatic brightness changes based on sunrise/sunset schedule | Включить автоматическое изменение яркости в зависимости от времени восхода и заката | Наран гарахын/һуухын хуури дээрэ үндэһэлжэ ялагарые автоматаар хубилгаха |
| `settings.schema.services.scheduled-brightness.label` | Scheduled Brightness | Яркость по расписанию | Хууритай ялагар |
| `settings.schema.services.scheduled-day-brightness.description` | Target brightness level during the day | Уровень яркости днём | Үдэрэй зорилгото ялагар |
| `settings.schema.services.scheduled-day-brightness.label` | Day Brightness | Дневная яркость | Үдэрэй ялагар |
| `settings.schema.services.scheduled-night-brightness.description` | Target brightness level at night | Уровень яркости ночью | Һүниин зорилгото ялагар |
| `settings.schema.services.scheduled-night-brightness.label` | Night Brightness | Ночная яркость | Һүниин ялагар |
| `settings.schema.services.screenshot-sounds.description` | Play a sound on screenshot capture | Воспроизводить звук при создании снимка экрана | Дэлгэсэй зураг абахада абяан наадуулха |
| `settings.schema.services.screenshot-sounds.label` | Screenshot Sounds | Звуки снимков экрана | Дэлгэсэй зурагай абяанууд |
| `settings.schema.services.shell-sounds.description` | Master toggle for shell sound effects | Главный переключатель звуковых эффектов оболочки | Оболочкын абяанай эффектнүүдэй гол аһаалга |
| `settings.schema.services.shell-sounds.label` | Shell Sounds | Звуки оболочки | Оболочкын абяанууд |
| `settings.schema.services.sound-theme.description` | Sound theme used for shell sound effects | Звуковая тема для звуковых эффектов оболочки | Оболочкын абяанай эффектнүүдтэ хэрэглэгдэхэ абяанай темэ |
| `settings.schema.services.sound-theme.label` | Sound Theme | Звуковая тема | Абяанай темэ |
| `settings.schema.services.sound-volume.description` | Volume for shell sound effects | Громкость звуковых эффектов оболочки | Оболочкын абяанай эффектнүүдэй шангадал |
| `settings.schema.services.sound-volume.label` | Sound Volume | Громкость звука | Абяанай шангадал |
| `settings.schema.services.spectrum-frame-rate.description` | Higher rates are smoother but use more resources | Чем выше частота кадров, тем плавнее анимация, но тем больше потребление ресурсов. | Үндэр дабтамжа зөөлэн харагдадаг, гэбэшье олон нөөсэ хэрэглэдэг |
| `settings.schema.services.spectrum-frame-rate.label` | Visualizer Frame Rate | Частота кадров визуализатора | Визуализаторой кадрай дабтамжа |
| `settings.schema.services.spectrum-frame-rate.option` | {fps} FPS | {fps} ФПС | {fps} FPS |
| `settings.schema.services.sunrise.description` | Manual sunrise time in HH:MM, used when no location is set | Время восхода вручную в формате HH:MM, используется, когда местоположение не задано | Наран гарахын саг HH:MM хэлбэреэр гараар; байрлал табигдаагүй үедэ хэрэглэгдэнэ |
| `settings.schema.services.sunset.description` | Manual sunset time in HH:MM, used when no location is set | Время заката вручную в формате HH:MM, используется, когда местоположение не задано | Наран һуухын саг HH:MM хэлбэреэр гараар; байрлал табигдаагүй үедэ хэрэглэгдэнэ |
| `settings.schema.services.sync-monitor-brightness.description` | Sync the brightness of all monitors | Синхронизировать яркость всех мониторов | Бүхы мониторнуудай ялагар таарулха |
| `settings.schema.services.sync-monitor-brightness.label` | Sync Monitor Brightness | Синхронизация яркости мониторов | Мониторнуудай ялагар таарулха |
| `settings.schema.services.system-monitor.cpu-poll.description` | Seconds between CPU usage, CPU temperature, and load average samples (0 disables) | Интервал в секундах между замерами использования ЦП, температуры ЦП и средней нагрузки (0 - отключено) | Процессорой ашаалал, процессорой температура ба дунда ашаалалай хэмжэлтэнүүдэй хоорондохи секундүүд (0 — унтарааха) |
| `settings.schema.services.system-monitor.cpu-poll.label` | CPU Poll Interval | Интервал опроса ЦП | Процессорой шалгалгын үе |
| `settings.schema.services.system-monitor.description` | Sample CPU, memory, network, load, temperature, and disk statistics | Собирать статистику ЦП, памяти, сети, нагрузки, температуры и диска | Процессор, һанамжа, һүлжээн, ашаалал, температура ба дискын статистика суглуулха |
| `settings.schema.services.system-monitor.disk-poll.description` | Seconds between disk usage and swap usage samples (0 disables) | Интервал в секундах между замерами использования диска и swap (0 отключает) | Дискын ба swap хэрэглээнэй хэмжэлтэнүүдэй хоорондохи секундүүд (0 — унтарааха) |
| `settings.schema.services.system-monitor.disk-poll.label` | Disk Poll Interval | Интервал опроса диска | Дискын шалгалгын үе |
| `settings.schema.services.system-monitor.gpu-poll.description` | Seconds between GPU temperature, usage, and VRAM samples; the GPU is only sampled while something displays a GPU stat, so an idle machine is never woken (0 disables entirely) | Интервал в секундах между замерами температуры, нагрузки и VRAM для GPU; замеры производятся только при отображении информации (0 - полное отключение) | GPU температура, ашаалал ба VRAM хэмжэлтэнүүдэй хоорондохи секундүүд; GPU зүгөөр юумэн GPU статистика харуулжа байхада шалгагдана, тиимэһээ хүдэлгөөнгүй компьютер һэрээгдэхэгүй (0 — бүрин унтарааха) |
| `settings.schema.services.system-monitor.gpu-poll.label` | GPU Poll Interval | Интервал опроса GPU | GPU шалгалгын үе |
| `settings.schema.services.system-monitor.memory-poll.description` | Seconds between RAM usage samples (0 disables) | Интервал в секундах между замерами использования RAM (0 отключает) | Һанамжын хэрэглээнэй хэмжэлтэнүүдэй хоорондохи секундүүд (0 — унтарааха) |
| `settings.schema.services.system-monitor.memory-poll.label` | Memory Poll Interval | Интервал опроса памяти | Һанамжын шалгалгын үе |
| `settings.schema.services.system-monitor.network-poll.description` | Seconds between network throughput samples (0 disables) | Интервал в секундах между замерами пропускной способности сети (0 отключает) | Һүлжээнэй дамжуулгын хурдан хэмжэлтэнүүдэй хоорондохи секундүүд (0 — унтарааха) |
| `settings.schema.services.system-monitor.network-poll.label` | Network Poll Interval | Интервал опроса сети | Һүлжээнэй шалгалгын үе |
| `settings.schema.services.system-monitor.stats.disk-usage` | Disk Usage | Использование диска | Дискын хэрэглээн |
| `settings.schema.services.system-monitor.stats.ram-usage` | RAM Usage | Использование оперативной памяти | Һанамжын хэрэглээн |
| `settings.schema.services.system-monitor.stats.swap-usage` | Swap Usage | Использование swap | Swap хэрэглээн |
| `settings.schema.services.system-monitor.threshold.description` | Activity threshold (left) and critical threshold (right) | Порог активности (слева) и критический порог (справа) | Идэбхиин хизаар (зүүн) ба шухала хизаар (баруун) |
| `settings.schema.services.system-monitor.threshold.label` | {stat} | {stat} | {stat} |
| `settings.schema.services.volume-change-sound.description` | Sound file used for volume feedback | Звуковой файл для отклика при изменении громкости | Шангадалай абяанда хэрэглэгдэхэ абяанай файл |
| `settings.schema.services.volume-change-sound.label` | Volume Change Sound | Звук изменения громкости | Шангадал хубилхын абяан |
| `settings.schema.services.volume-change-sound.placeholder` | /path/to/sound.wav | /path/to/sound.wav | /path/to/sound.wav |
| `settings.schema.services.volume-sounds.description` | Play a sound when the output volume changes | Воспроизводить звук при изменении громкости вывода. | Гаргалтын шангадал хубилхада абяан наадуулха |
| `settings.schema.services.volume-sounds.label` | Volume Sounds | Звуки громкости | Шангадалай абяанууд |
| `settings.schema.services.weather.description` | Enable the weather service via open-meteo.com | Включить службу погоды (open-meteo.com) | open-meteo.com-оор уларилай шэнжын сервис аһааха |
| `settings.schema.services.weather-effects.description` | Show visual weather effects | Показывать визуальные погодные эффекты | Уларилай шэнжын харагдаха эффектнүүдые харуулха |
| `settings.schema.services.weather-effects.label` | Weather Effects | Погодные эффекты | Уларилай шэнжын эффектнүүд |
| `settings.schema.services.weather-refresh-interval.description` | How often to refresh weather data (minutes) | Как часто обновлять данные о погоде (минуты) | Уларилай шэнжын мэдээсэлые хэр зэргэ шэнэлхэ (минута) |
| `settings.schema.services.weather-refresh-interval.label` | Refresh Interval | Интервал обновления | Шэнэлэлгын үе |
| `settings.schema.services.weather-unit.description` | Unit system for weather display | Система единиц измерения погоды | Уларилай шэнжэ харуулхада хэмжүүрэй системэ |
| `settings.schema.services.weather-unit.label` | Units | Единицы | Хэмжүүрнүүд |

## `settings.schema.shared`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.schema.shared.auto-hide.label` | Auto-Hide | Автоматическое скрытие | Автоматаар нюуха |
| `settings.schema.shared.background-opacity.label` | Background Opacity | Непрозрачность фона | Дэбисхэрэй тунгалаг |
| `settings.schema.shared.colorize-icons.description` | Recolor application icons here using the shared App Icon Color from Appearance | Изменяйте цвета значков приложений здесь, используя общий цвет значков приложений из раздела «Внешний вид» | Энэ газарта программануудай тэмдэгүүдые Харагдасаһаа хамта «Программын тэмдэгэй үнгөөр» дахин будаха |
| `settings.schema.shared.colorize-icons.label` | Colorize App Icons | Раскрашивать значки приложений | Программын тэмдэгүүдые будаха |
| `settings.schema.shared.contact-shadow.label` | Contact Shadow | Контактная тень | Залгаасын һүүдэр |
| `settings.schema.shared.corner-bottom-left.label` | Bottom Left Radius | Радиус снизу слева | Доодо зүүн радиус |
| `settings.schema.shared.corner-bottom-right.label` | Bottom Right Radius | Радиус снизу справа | Доодо баруун радиус |
| `settings.schema.shared.corner-radius.label` | Corner Radius | Угловой радиус | Булангай радиус |
| `settings.schema.shared.corner-top-left.label` | Top Left Radius | Радиус сверху слева | Дээдэ зүүн радиус |
| `settings.schema.shared.corner-top-right.label` | Top Right Radius | Радиус сверху справа | Дээдэ баруун радиус |
| `settings.schema.shared.cross-axis-padding.label` | Cross Axis Padding | Отступ поперечной оси | Хүндэлэн тэнхэлгын дотоодо зай |
| `settings.schema.shared.edge-margin.label` | Edge Margin | Отступ от края | Хизаарай зай |
| `settings.schema.shared.enabled.label` | Enabled | Включено | Аһаатай |
| `settings.schema.shared.ends-margin.label` | Ends Margin | Отступы концов | Захануудай зай |
| `settings.schema.shared.main-axis-padding.label` | Main Axis Padding | Отступ главной оси | Гол тэнхэлгын дотоодо зай |
| `settings.schema.shared.opposite-edge-margin.label` | Opposite Edge Margin | Отступ от противоположного края | Үөөдэ хизаарай зай |
| `settings.schema.shared.position.label` | Position | Положение | Байрлал |
| `settings.schema.shared.reserve-space.label` | Reserve Space | Резервировать место | Зай нөөсэлхэ |
| `settings.schema.shared.shadow-alpha.label` | Shadow Opacity | Непрозрачность тени | Һүүдэрэй тунгалаг |
| `settings.schema.shared.shadow-direction.label` | Shadow Direction | Направление тени | Һүүдэрэй зүг |

## `settings.schema.shell`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.schema.shell.avatar-path.description` | Path to a custom avatar image; large images are cropped and resized automatically | Путь к собственному изображению аватара; большие изображения обрезаются и сжимаются автоматически | Өөрын аватарай зурагай зам; томо зурагууд автоматаар отологдожо, хэмжээн хубилгагдана |
| `settings.schema.shell.avatar-path.label` | Avatar Path | Путь к аватару | Аватарай зам |
| `settings.schema.shell.avatar-path.placeholder` | /path/to/avatar.png | /path/to/avatar.png | /path/to/avatar.png |
| `settings.schema.shell.circular-avatar.description` | Use circular avatars in the launcher and Control Center; disable to follow the shell's corner roundness | Использовать круглые аватары в лаунчере и Центре управления; отключите, чтобы использовать скругление углов оболочки. | Эхилүүлэгшэ ба Удирдалгын түбтэ тойрог аватарнууд хэрэглэхэ; оболочкын булангай бүмбэгэр дахахын тула унтарагты |
| `settings.schema.shell.circular-avatar.label` | Circular Avatar | Круглый аватар | Тойрог аватар |
| `settings.schema.shell.clipboard-auto-paste.description` | Automatically paste clipboard selections | Автоматически вставлять выделенные фрагменты из буфера обмена | Түр һанаанһаа шэлэгдэһэн юумые автоматаар оруулха |
| `settings.schema.shell.clipboard-auto-paste.label` | Clipboard Auto-Paste | Автовставка из буфера обмена | Түр һанаанһаа автоматаар оруулха |
| `settings.schema.shell.clipboard-confirm-clear-history.description` | Ask before clearing clipboard history or deleting an unpinned entry from the panel; when off, those actions apply immediately (pinned entries still ask before delete) | Спрашивать перед очисткой истории буфера обмена или удалением незакреплённой записи с панели; если отключено, эти действия выполняются сразу (закреплённые записи всё равно требуют подтверждения перед удалением) | Түр һанаанай түүхэ сэбэрлэхэһээ али самбарһаа тогтоогдоогүй бэшэлгэ усадхахаһаа урид асууха; унтараатай һаа, эдэ үйлэдэлнүүд тэрэ дороо гүйсэдхэгдэнэ (тогтоогдоһон бэшэлгэнүүд усадхахаһаа урид хододоо асуугдана) |
| `settings.schema.shell.clipboard-confirm-clear-history.label` | Confirm Clear History | Подтвердить очистку истории | Түүхэ сэбэрлэхые баталха |
| `settings.schema.shell.clipboard-enabled.description` | Enable clipboard history, the clipboard panel, and copy/paste integration | Включить историю буфера обмена, панель буфера обмена и интеграцию копирования/вставки | Түр һанаанай түүхэ, түр һанаанай самбар ба хуулбарилга/оруулгын холбоо аһааха |
| `settings.schema.shell.clipboard-history-max-entries.description` | Maximum unpinned entries kept in clipboard history | Максимальное количество незакрепленных записей, сохраняемых в истории буфера обмена | Түр һанаанай түүхэдэ хадгалагдаха тогтоогдоогүй бэшэлгэнүүдэй дээдэ тоо |
| `settings.schema.shell.clipboard-history-max-entries.label` | History Size | Размер истории | Түүхын хэмжээ |
| `settings.schema.shell.clipboard-image-action.description` | Command to run from image clipboard entries; use {path} for the file path, {stdin} to mark the stdin position, or omit {path} to pipe automatically | Команда для записей буфера обмена с изображениями; используйте {path} для пути к файлу, {stdin} для позиции stdin или опустите {path}, чтобы автоматически передать файл через pipe | Түр һанаанай зурагай бэшэлгэнүүдһээ гүйсэдхэгдэхэ команда; файлай замда {path}, stdin байрлалда {stdin} хэрэглэгты, али автоматаар дамжуулхын тула {path} орхигты |
| `settings.schema.shell.clipboard-image-action.label` | Image Action Command | Команда для изображений | Зурагай үйлэдэлэй команда |
| `settings.schema.shell.clipboard-image-action.placeholder` | gimp {path} or satty -f - | gimp {path} или satty -f - | gimp {path} али satty -f - |
| `settings.schema.shell.clipboard-keep-from-closed-apps.description` | Keep the last copied item available to paste after the application you copied it from closes | Оставлять последний скопированный элемент доступным для вставки после закрытия приложения, из которого он был скопирован | Хуулбарилһан программа хаагдаһан хойно һүүлшын хуулбарилагдаһан юумые оруулхаар үлөөхэ |
| `settings.schema.shell.clipboard-keep-from-closed-apps.label` | Keep Clipboard from Closed Apps | Буфер обмена из закрытых приложений | Хаагдаһан программануудай түр һанаа үлөөхэ |
| `settings.schema.shell.clipboard-storage.description-cancelled` | The Secret Service prompt was cancelled; clipboard history remains available for this session only | Запрос Secret Service был отменён; история буфера обмена останется доступной только до конца этого сеанса | Secret Service асуудал болюулагдаба; түр һанаанай түүхэ зүгөөр энэ сеансда хүрэмжэтэй |
| `settings.schema.shell.clipboard-storage.description-error` | Encrypted clipboard history could not be opened or saved | Не удалось открыть или сохранить зашифрованную историю буфера обмена | Түр һанаанай шифрлэгдэһэн түүхэ нээгдэбэгүй али хадгалагдабагүй |
| `settings.schema.shell.clipboard-storage.description-locked` | Clipboard key storage is locked or access was denied; fix access and retry | Хранилище ключей буфера обмена заблокировано или доступ запрещён; восстановите доступ и повторите попытку | Түр һанаанай түлхюурэй хадгаламжа түгжээтэй али хүрэлгэ хориглогдоо; хүрэлгые заһаад, дахин туршагты |
| `settings.schema.shell.clipboard-storage.description-migration` | Plaintext clipboard history is waiting to be encrypted; existing files are preserved until migration succeeds | Незашифрованная история буфера обмена ожидает шифрования; существующие файлы сохраняются до успешного завершения миграции | Түр һанаанай шифрлэгдээгүй түүхэ шифрлэгдэхые хүлеэжэ байна; байһан файлнууд шэлжүүлгэ бүтэтэр хадгалагдана |
| `settings.schema.shell.clipboard-storage.description-missing-key` | The configured encrypted storage key is missing; existing clipboard history files have been preserved | Настроенный ключ зашифрованного хранилища отсутствует; существующие файлы истории буфера обмена сохранены | Тохируулагдаһан шифрлэгдэһэн хадгаламжын түлхюур үгы; түр һанаанай түүхын байһан файлнууд хадгалагдаа |
| `settings.schema.shell.clipboard-storage.description-opening` | Encrypted clipboard history is being opened | Открывается зашифрованная история буфера обмена | Түр һанаанай шифрлэгдэһэн түүхэ нээгдэжэ байна |
| `settings.schema.shell.clipboard-storage.description-recovery` | Clipboard history could not be authenticated or is damaged; retry after restoring the correct key, or reset private storage | Не удалось проверить подлинность истории буфера обмена, либо она повреждена; повторите попытку после восстановления правильного ключа или сбросьте личное хранилище | Түр һанаанай түүхэ баталагдабагүй али эбдэрһэн; зүб түлхюур һэргээһэн хойно дахин туршагты, али хубиин хадгаламжые хаягты |
| `settings.schema.shell.clipboard-storage.description-unavailable` | No Secret Service provider is available; clipboard history remains available for this session only | Провайдер Secret Service недоступен; история буфера обмена останется доступной только до конца этого сеанса | Secret Service үйлэшэлэгшэ үгы; түр һанаанай түүхэ зүгөөр энэ сеансда хүрэмжэтэй |
| `settings.schema.shell.clipboard-storage.label` | Clipboard History Storage | Хранилище истории буфера обмена | Түр һанаанай түүхын хадгаламжа |
| `settings.schema.shell.date-format.description` | Default date format for shell UI without its own setting | Формат даты по умолчанию для интерфейса оболочки, если нет отдельной настройки | Өөрын тохиргоогүй оболочкын интерфейсэй анханай һара үдэрэй хэлбэри |
| `settings.schema.shell.date-format.label` | Date Format | Формат даты | Һара үдэрэй хэлбэри |
| `settings.schema.shell.external-ip.description` | Resolve the connection's public WAN IP (via api.noctalia.dev) and show it in the Control Center network tab | Определять публичный WAN-адрес подключения (через api.noctalia.dev) и показывать его в Центре управления во вкладке "Сеть" | Холболгын нийтын WAN IP-гые (api.noctalia.dev-ээр) элирүүлжэ, Удирдалгын түбэй һүлжээнэй хабшуулгада харуулха |
| `settings.schema.shell.external-ip.label` | Show WAN IP | Показывать WAN IP | WAN IP харуулха |
| `settings.schema.shell.greeter-sync-auto.description` | Automatically sync the greeter whenever wallpaper, colors, theme mode, or shell font change. Authorization still follows system policy; this setting does not enable passwordless sync. | Автоматически синхронизировать Greeter при каждом изменении обоев, цветов, режима темы или шрифта. Авторизация по-прежнему определяется системной политикой; эта настройка не включает синхронизацию без пароля. | Дэбисхэр зураг, үнгэнүүд, темын гурим али оболочкын үзэгэй хэб хубилхада орохо дэлгэсые автоматаар таарулха. Зүбшөөлгэ системын бодолгоор хэбээрээ; энэ тохиргоо нюуса үгэгүй таарулга аһаанагүй. |
| `settings.schema.shell.greeter-sync-auto.label` | Auto-Sync Greeter | Автосинхронизация Greeter | Орохо дэлгэсые автоматаар таарулха |
| `settings.schema.shell.greeter-sync-privilege-command.description` | Override privilege launch for greeter Sync Now. Legacy mode (an older helper or a custom greeter state directory) accepts another administrator escalator. Constrained sync appends --sync and requires the prefix to ultimately launch pkexec (example: ghostty -e pkexec) | Переопределяет запуск с повышенными привилегиями для «Синхронизировать сейчас» Greeter. Устаревший режим (старый вспомогательный инструмент или пользовательский каталог состояния Greeter) допускает другой способ повышения привилегий администратора. Ограниченная синхронизация добавляет --sync и требует, чтобы команда в итоге запускала pkexec (пример: ghostty -e pkexec) | Орохо дэлгэсые «Мүнөө таарулха» үедэ эрхэ дээшэлүүлгын эхилүүлгые дараха. Хуушан гурим (хуушан туһалагша али орохо дэлгэсэй өөрын байдалай хабтаһан) өөр администраторой эрхэ дээшэлүүлэгшые абана. Хизаарлагдаһан таарулга --sync нэмэжэ, угтабари эсэстээ pkexec эхилүүлхые эрилтэлнэ (жэшээ: ghostty -e pkexec) |
| `settings.schema.shell.greeter-sync-privilege-command.label` | Greeter Sync Privilege Command | Команда привилегий синхронизации Greeter | Орохо дэлгэсэй таарулгын эрхын команда |
| `settings.schema.shell.keyboard-layout-custom-labels.description` | Map keyboard layout names to labels used throughout the shell | Задать метки для отображения раскладок клавиатуры | Тобшолуурай хубаариин нэрэнүүдые оболочко соо хэрэглэгдэхэ бэшэгүүдтэ тааруулха |
| `settings.schema.shell.keyboard-layout-custom-labels.label` | Keyboard Layout Labels | Метки раскладки | Тобшолуурай хубаариин бэшэгүүд |
| `settings.schema.shell.launch-apps-as-systemd-services.description` | Launches applications in separate systemd services so they don't share Noctalia's cgroup | Запускать приложения в отдельных службах systemd, чтобы они не использовали cgroup Noctalia | Программануудые тусгай systemd сервисүүдтэ эхилүүлхэ, Noctalia-гай cgroup хубаалдахагүйн тула |
| `settings.schema.shell.launch-apps-as-systemd-services.label` | Launch Apps as systemd Services | Запускать приложения как службы systemd | Программануудые systemd сервис болгон эхилүүлхэ |
| `settings.schema.shell.launch-apps-as-systemd-services.requires-systemd-session` | Requires Noctalia to run as a systemd user service (uwsm or a systemd user unit) | Требует, чтобы Noctalia работала как пользовательская служба systemd (uwsm или пользовательский юнит systemd) | Noctalia systemd хэрэглэгшын сервис болгон ажаллаха ёһотой (uwsm али systemd хэрэглэгшын юнит) |
| `settings.schema.shell.launch-apps-custom-command.description` | Wraps apps launched from the launcher, dock, and taskbar; substitutes $CMD with the original command | Оборачивает приложения, запускаемые из лаунчера, дока и панели задач; вместо $CMD подставляется исходная команда | Эхилүүлэгшэ, док ба даалгабари самбарһаа эхилүүлэгдэһэн программануудые ороохо; $CMD-ые анханай командаар һэлгэнэ |
| `settings.schema.shell.launch-apps-custom-command.label` | Custom App Launch Command | Пользовательская команда запуска приложений | Программа эхилүүлгын өөрын команда |
| `settings.schema.shell.launch-apps-custom-command.placeholder` | $CMD | $CMD | $CMD |
| `settings.schema.shell.niri-overview-close-on-launch.description` | Close the overview when an app launches from the launcher while the niri overview is open | Закрывать обзор Niri при запуске приложения из лаунчера, пока обзор открыт | niri тойм нээлтэй үедэ эхилүүлэгшэһээ программа эхилхэдэ тоймые хааха |
| `settings.schema.shell.niri-overview-close-on-launch.label` | Close on Launch | Закрывать при запуске | Эхилүүлхэдэ хааха |
| `settings.schema.shell.niri-overview-type-to-launch.description` | Open the launcher when typing in niri overview; uses a tiny keyboard-focus surface while overview is open | Открывать лаунчер при вводе текста в обзоре Niri; когда обзор открыт, используется небольшая поверхность для фокуса клавиатуры | niri тойм соо бэшэхэдэ эхилүүлэгшые нээхэ; тойм нээлтэй үедэ тобшолуурай анхаралай жэжэхэн гадарга хэрэглэнэ |
| `settings.schema.shell.niri-overview-type-to-launch.label` | Type to Launch | Введите для запуска | Бэшэжэ эхилүүлхэ |
| `settings.schema.shell.offline-mode.description` | Block all outgoing network requests | Блокировать все исходящие сетевые запросы | Бүхы гараха һүлжээнэй асуудалнуудые хааха |
| `settings.schema.shell.offline-mode.label` | Offline Mode | Автономный режим | Офлайн гурим |
| `settings.schema.shell.osd-background-opacity.description` | Background opacity of OSD popups | Непрозрачность фона всплывающих окон OSD | OSD сонхонуудай дэбисхэрэй тунгалаг |
| `settings.schema.shell.osd-background-opacity.label` | Background Opacity | Непрозрачность фона | Дэбисхэрэй тунгалаг |
| `settings.schema.shell.osd-border.description` | Draw an outline around OSD popups | Отображать контур вокруг окон OSD | OSD сонхонуудай эргэн тойронь хүреэ зураха |
| `settings.schema.shell.osd-border-color.description` | Color role for the OSD popup outline; fixed hex colors are also supported | Цвет контура окон OSD; также поддерживаются фиксированные HEX-цвета | OSD сонхын хүреэгэй үнгын үүргэ; тогтомол hex үнгэнүүд мүн дэмжэгдэнэ |
| `settings.schema.shell.osd-border-color.label` | Border Color | Цвет границы | Хүреэгэй үнгэ |
| `settings.schema.shell.osd-border-width.description` | Outline width of OSD popups in pixels; 0 hides the outline | Ширина контура окон OSD в пикселях; 0 скрывает контур | OSD сонхонуудай хүреэгэй үргэн, пикселээр; 0 — хүреэ нюуха |
| `settings.schema.shell.osd-enabled.description` | Master switch for all OSD popups; when off no OSD is shown | Глобальное управление OSD; если отключено, всплывающие окна OSD не выводятся | Бүхы OSD сонхонуудай гол аһаалга; унтараатай һаа, OSD харуулагдахагүй |
| `settings.schema.shell.osd-enabled.label` | Enable OSD | Включить экранную индикацию | OSD аһааха |
| `settings.schema.shell.osd-follow-focused-output.description` | Show new OSD popups on the focused monitor; visible popups stay where they appeared | Показывать новые окна OSD на мониторе в фокусе; уже видимые окна остаются там, где появились | Шэнэ OSD сонхонуудые анхаралай түбтэ байһан монитор дээрэ харуулха; харагдажа байһан сонхонууд гараһан газартаа үлэнэ |
| `settings.schema.shell.osd-follow-focused-output.label` | Follow Focused Output | Следовать за монитором в фокусе | Идэбхитэй мониторые дахаха |
| `settings.schema.shell.osd-hide-delay.description` | How long an OSD popup remains visible before hiding | Как долго окно OSD остаётся видимым перед скрытием | OSD сонхо нюугдахаһаа урид хэды удаан харагдаха |
| `settings.schema.shell.osd-hide-delay.label` | Hide Delay | Задержка скрытия | Нюухын хүлеэлгэ |
| `settings.schema.shell.osd-kinds-bluetooth.description` | Show an OSD popup when Bluetooth is toggled | Показывать OSD при включении Bluetooth | Bluetooth аһааха/унтараахада OSD сонхо харуулха |
| `settings.schema.shell.osd-kinds-brightness.description` | Show an OSD popup when display brightness changes | Показывать OSD при изменении яркости монитора | Дэлгэсэй ялагар хубилхада OSD сонхо харуулха |
| `settings.schema.shell.osd-kinds-caffeine.description` | Show an OSD popup when the caffeine (idle inhibitor) state changes | Показывать OSD при изменении состояния Caffeine (ингибитора простоя) | Кофеин (хүдэлгөөнгүй үе хориглогшо) байдал хубилхада OSD сонхо харуулха |
| `settings.schema.shell.osd-kinds-custom.description` | Show custom OSD popups sent by plugins or scripts | Показывать пользовательские OSD-уведомления, отправленные плагинами или скриптами | Плагинууд али скриптнүүдэй эльгээһэн өөрын OSD сонхонуудые харуулха |
| `settings.schema.shell.osd-kinds-dnd.description` | Show an OSD popup when Do Not Disturb is toggled | Показывать OSD при переключении режима "Не беспокоить" | «Бү һаад хэ» аһааха/унтараахада OSD сонхо харуулха |
| `settings.schema.shell.osd-kinds-dnd.label` | Do Not Disturb | Не беспокоить | Бү һаад хэ |
| `settings.schema.shell.osd-kinds-keyboard-backlight.description` | Show an OSD popup when the keyboard backlight level changes | Показывать окно OSD при изменении уровня подсветки клавиатуры | Тобшолуурай гэрэлтүүлгын хэмжээ хубилхада OSD сонхо харуулха |
| `settings.schema.shell.osd-kinds-keyboard-backlight.label` | Keyboard Backlight | Подсветка клавиатуры | Тобшолуурай гэрэлтүүлгэ |
| `settings.schema.shell.osd-kinds-keyboard-layout.description` | Show an OSD popup when the input keyboard layout changes | Показывать OSD при изменении раскладки клавиатуры | Оруулгын тобшолуурай хубаари хубилхада OSD сонхо харуулха |
| `settings.schema.shell.osd-kinds-lock-keys.description` | Show OSD popups for Caps Lock, Num Lock, and Scroll Lock changes | Показывать OSD при изменении Caps Lock, Num Lock и Scroll Lock | Caps Lock, Num Lock ба Scroll Lock хубилхада OSD сонхонуудые харуулха |
| `settings.schema.shell.osd-kinds-lock-keys.label` | Lock Keys | Lock-клавиши | Түгжэлгын тобшонууд |
| `settings.schema.shell.osd-kinds-media.description` | Show an OSD popup when a new track starts playing | Показывать окно OSD при начале воспроизведения нового трека | Шэнэ трек наадажа эхилхэдэ OSD сонхо харуулха |
| `settings.schema.shell.osd-kinds-media-volume.description` | Show an OSD popup when a media player's volume changes | Показывать экранное уведомление при изменении громкости медиаплеера | Медиа плеерэй шангадал хубилхада OSD сонхо харуулха |
| `settings.schema.shell.osd-kinds-media-volume.label` | Media Volume | Громкость мультимедиа | Медиын шангадал |
| `settings.schema.shell.osd-kinds-nightlight.description` | Show an OSD popup when night light is toggled | Показывать окно OSD при переключении ночного режима | Һүниин гэрэл аһааха/унтараахада OSD сонхо харуулха |
| `settings.schema.shell.osd-kinds-power-profile.description` | Show an OSD popup when the power profile changes | Показывать OSD при изменении профиля питания | Тэжээлгын профиль хубилхада OSD сонхо харуулха |
| `settings.schema.shell.osd-kinds-privacy.description` | Show an OSD popup when microphone, camera, or screen-share capture starts or stops | Показывать окно OSD при начале или остановке захвата микрофона, камеры или экрана | Микрофон, камера али дэлгэс хубаалдалга эхилхэдэ али зогсохдо OSD сонхо харуулха |
| `settings.schema.shell.osd-kinds-volume.description` | Show OSD popups when volume changes; use advanced settings to control output and input separately | Показывать OSD при изменении громкости; используйте расширенные настройки для раздельного управления выходом и входом | Шангадал хубилхада OSD сонхонуудые харуулха; гаргалта ба оруулгые тусгаар удирдахын тула нэмэри тохиргоо хэрэглэгты |
| `settings.schema.shell.osd-kinds-volume-input.description` | Show an OSD popup when input (microphone) volume changes | Показывать OSD при изменении громкости входа (микрофона) | Оруулгын (микрофоной) шангадал хубилхада OSD сонхо харуулха |
| `settings.schema.shell.osd-kinds-volume-input.label` | Input Volume | Громкость входа | Оруулгын шангадал |
| `settings.schema.shell.osd-kinds-volume-output.description` | Show an OSD popup when output (speaker) volume changes | Показывать OSD при изменении громкости выхода (динамиков) | Гаргалтын (шанга дуугарагшын) шангадал хубилхада OSD сонхо харуулха |
| `settings.schema.shell.osd-kinds-volume-output.label` | Output Volume | Громкость выхода | Гаргалтын шангадал |
| `settings.schema.shell.osd-kinds-wifi.description` | Show an OSD popup when Wi-Fi is toggled | Показывать OSD при включении Wi-Fi | Wi-Fi аһааха/унтараахада OSD сонхо харуулха |
| `settings.schema.shell.osd-monitors.description` | Choose which monitors show OSD popups; leave empty to show on all monitors | Выберите, на каких мониторах будут отображаться всплывающие окна OSD; оставьте пустым, чтобы отображалось на всех мониторах | Ямар мониторнууд OSD сонхонуудые харуулхые шэлэхэ; бүхы мониторнууд дээрэ харуулхын тула хоосон орхигты |
| `settings.schema.shell.osd-offset-x.description` | Absolute horizontal margin from the screen edge | Абсолютный горизонтальный отступ от края экрана | Дэлгэсэй хизаарһаа хэбтээ абсолютна зай |
| `settings.schema.shell.osd-offset-x.label` | Horizontal Margin | Горизонтальный отступ | Хэбтээ зай |
| `settings.schema.shell.osd-offset-y.description` | Absolute vertical margin from the screen edge | Абсолютный вертикальный отступ от края экрана | Дэлгэсэй хизаарһаа босоо абсолютна зай |
| `settings.schema.shell.osd-offset-y.label` | Vertical Margin | Вертикальный отступ | Босоо зай |
| `settings.schema.shell.osd-orientation.description` | Layout direction for OSD popups | Направление компоновки OSD | OSD сонхонуудай байрлуулгын зүг |
| `settings.schema.shell.osd-orientation.label` | Orientation | Ориентация | Чиглэл |
| `settings.schema.shell.osd-position.description` | Screen position for OSD popups | Положение OSD на экране | OSD сонхонуудай дэлгэс дээрэхи байрлал |
| `settings.schema.shell.osd-position.label` | Screen Position | Положение на экране | Дэлгэс дээрэхи байрлал |
| `settings.schema.shell.osd-position-vertical.description` | Screen position when slider orientation is vertical | Положение на экране при вертикальной ориентации ползунка | Гулгуурай чиглэл босоо үедэ дэлгэс дээрэхи байрлал |
| `settings.schema.shell.osd-position-vertical.label` | Vertical Position | Вертикальное выравнивание | Босоо байрлал |
| `settings.schema.shell.osd-scale.description` | Scale OSD popups relative to the shell UI scale (1.0 keeps the default size) | Масштаб OSD относительно масштаба интерфейса оболочки (1.0 сохраняет размер по умолчанию) | OSD сонхонуудые оболочкын интерфейсэй масштабтай харисуулан масштаблаха (1.0 — анханай хэмжээ) |
| `settings.schema.shell.password-style.description` | Visual style for password input masking | Визуальный стиль маскировки ввода пароля | Нюуса үгэ оруулхада нюулгын харагдаха хэб |
| `settings.schema.shell.password-style.label` | Password Style | Стиль пароля | Нюуса үгын хэб |
| `settings.schema.shell.polkit-agent.description` | Enable the built-in authentication agent | Включить встроенный агент аутентификации | Суурилагдаһан баталгаажуулгын агент аһааха |
| `settings.schema.shell.privacy-cam-filter-regex.description` | Regex for camera apps to ignore in privacy indicators and OSDs | Регулярное выражение для приложений камеры, которые нужно игнорировать в индикаторах конфиденциальности и OSD | Нюуса байдалай тэмдэгүүд ба OSD-до тоогдохогүй камерын программануудай regex |
| `settings.schema.shell.privacy-cam-filter-regex.label` | Camera Filter Regex | Регулярное выражение фильтра камеры | Камерын шүүлтүүрэй regex |
| `settings.schema.shell.privacy-mic-filter-regex.description` | Regex for microphone apps to ignore in privacy indicators and OSDs | Регулярное выражение для приложений микрофона, которые нужно игнорировать в индикаторах конфиденциальности и OSD | Нюуса байдалай тэмдэгүүд ба OSD-до тоогдохогүй микрофоной программануудай regex |
| `settings.schema.shell.privacy-mic-filter-regex.label` | Microphone Filter Regex | Регулярное выражение фильтра микрофона | Микрофоной шүүлтүүрэй regex |
| `settings.schema.shell.privacy-screen-filter-regex.description` | Regex for screen-sharing apps to ignore in privacy indicators and OSDs | Регулярное выражение для приложений демонстрации экрана, которые нужно игнорировать в индикаторах конфиденциальности и OSD | Нюуса байдалай тэмдэгүүд ба OSD-до тоогдохогүй дэлгэс хубаалдаха программануудай regex |
| `settings.schema.shell.privacy-screen-filter-regex.label` | Screen Sharing Filter Regex | Регулярное выражение фильтра демонстрации экрана | Дэлгэс хубаалдалгын шүүлтүүрэй regex |
| `settings.schema.shell.readline-shortcuts.description` | Use readline-style shortcuts in every text field (Ctrl+A moves to the start of the line instead of selecting all) | Использовать сочетания клавиш в стиле readline во всех текстовых полях (Ctrl+A перемещает курсор в начало строки вместо выделения всего) | Текстын талбари бүридэ readline маягай түргэн тобшонуудые хэрэглэхэ (Ctrl+A бултаниие тэмдэглэнгүй, мүрэй эхин руу шэлжүүлнэ) |
| `settings.schema.shell.readline-shortcuts.label` | Readline Shortcuts | Сочетания клавиш readline | Readline түргэн тобшонууд |
| `settings.schema.shell.screen-time-enabled.description` | Track per-app usage and show it in Control Center | Отслеживать использование по приложениям и показывать его в Центре управления | Программа бүриин хэрэглээ тоолоод, Удирдалгын түбтэ харуулха |
| `settings.schema.shell.screen-time-reset.button` | Reset | Сброс | Хаяха |
| `settings.schema.shell.screen-time-reset.description` | Clear stored per-app foreground usage history | Очистить сохранённую историю активного использования по приложениям | Хадгалагдаһан программа бүриин хэрэглээнэй түүхые сэбэрлэхэ |
| `settings.schema.shell.screen-time-reset.label` | Reset Screen Time Data | Сбросить данные об экранном времени | Дэлгэсэй сагай мэдээсэл хаяха |
| `settings.schema.shell.screenshot-annotate.description` | Open the annotation editor on every screenshot; Done applies the save, clipboard, and pipe settings | Открывать редактор аннотаций для каждого снимка экрана; «Готово» применяет настройки сохранения, буфера обмена и передачи команде | Дэлгэсэй зураг бүридэ тэмдэглэлгын редактор нээхэ; «Бэлэн» хадгалха, түр һанаа ба дамжуулгын тохиргоонуудые хэрэглэнэ |
| `settings.schema.shell.screenshot-annotate.label` | Annotate Before Delivering | Аннотировать перед отправкой | Дамжуулхаһаа урид тэмдэглэхэ |
| `settings.schema.shell.screenshot-append-mode-suffix.description` | Append a capture-mode suffix such as -region, -annotated, -window, or -desktop to saved filenames | Добавлять к именам сохраняемых файлов суффикс режима захвата, например -region, -annotated, -window или -desktop. | Хадгалагдаһан файлнуудай нэрэдэ -region, -annotated, -window али -desktop гэхэ мэтэ абалгын гуримай залгалта нэмэхэ |
| `settings.schema.shell.screenshot-append-mode-suffix.label` | Append Mode Suffix | Добавлять суффикс режима. | Гуримай залгалта нэмэхэ |
| `settings.schema.shell.screenshot-close-on-copy.description` | Close after a successful copy from the editor, including when opened directly | Закрывать редактор после успешного копирования, включая случаи, когда он был открыт напрямую | Редакторһоо амжалтатай хуулбарилһанай һүүлдэ хааха, шууд нээгдэһэн үедэшье |
| `settings.schema.shell.screenshot-close-on-copy.label` | Close Editor After Copying | Закрывать редактор после копирования | Хуулбарилһанай һүүлдэ редактор хааха |
| `settings.schema.shell.screenshot-close-on-save.description` | Close after a successful save from the editor, including when opened directly | Закрывать редактор после успешного сохранения, включая случаи, когда он был открыт напрямую | Редакторһоо амжалтатай хадгалһанай һүүлдэ хааха, шууд нээгдэһэн үедэшье |
| `settings.schema.shell.screenshot-close-on-save.label` | Close Editor After Saving | Закрывать редактор после сохранения | Хадгалһанай һүүлдэ редактор хааха |
| `settings.schema.shell.screenshot-confirm-region.description` | After drawing a region, keep the overlay open until you confirm with Enter or Space | После выделения области не закрывать оверлей, пока вы не подтвердите выбор клавишей Enter или Space | Хэһэг зураһанай һүүлдэ Enter али Space дараад баталтар бүрхэбшые нээлтэй байлгаха |
| `settings.schema.shell.screenshot-confirm-region.label` | Confirm Region | Подтвердить регион | Хэһэг баталха |
| `settings.schema.shell.screenshot-copy-on-close.description` | Copy the annotated image to the clipboard when closing the editor with the cancel key or close button | Копировать изображение с аннотациями в буфер обмена при закрытии редактора клавишей отмены или кнопкой закрытия | Болихо тобшо али хааха тобшоор редактор хаахада тэмдэглэгдэһэн зурагые түр һанаанда хуулбарилха |
| `settings.schema.shell.screenshot-copy-on-close.label` | Copy on Close | Копировать при закрытии | Хаахада хуулбарилха |
| `settings.schema.shell.screenshot-copy-to-clipboard.description` | Place the captured PNG on the clipboard selection | Помещать захваченный PNG в буфер обмена | Абагдаһан PNG-ые түр һанаанда табиха |
| `settings.schema.shell.screenshot-copy-to-clipboard.label` | Copy to Clipboard | Копировать в буфер обмена | Түр һанаанда хуулбарилха |
| `settings.schema.shell.screenshot-directory.description` | Folder for saved screenshot files; leave empty to use the standard XDG Pictures directory | Папка для сохранения снимков экрана. Оставьте пустой, чтобы использовать стандартную папку XDG Pictures. | Хадгалагдаһан дэлгэсэй зурагуудай хабтаһан; XDG стандарт Зурагууд хабтаһан хэрэглэхын тула хоосон орхигты |
| `settings.schema.shell.screenshot-directory.label` | Output Directory | Папка сохранения | Гаргалтын хабтаһан |
| `settings.schema.shell.screenshot-directory.placeholder` | XDG Pictures directory | Каталог с изображениями (XDG) | XDG Зурагууд хабтаһан |
| `settings.schema.shell.screenshot-filename-pattern.description` | strftime pattern without extension (the format's extension is added); use %s for unix epoch | Формат даты и времени для имени файла без расширения (оно добавляется автоматически). Используйте %s для времени Unix. | Үргэлжэлэлгүй strftime загбар (хэлбэриин үргэлжэлэл нэмэгдэнэ); unix epoch-до %s хэрэглэгты |
| `settings.schema.shell.screenshot-filename-pattern.label` | Filename Pattern | Шаблон имени файла | Файлай нэрын загбар |
| `settings.schema.shell.screenshot-format.description` | File format for saved screenshots; clipboard copies and pipe commands always receive PNG | Формат файлов для сохранения снимков экрана; копирование в буфер обмена и передача через конвейер всегда используют PNG | Хадгалагдаһан дэлгэсэй зурагуудай файлай хэлбэри; түр һанаанай хуулбари ба дамжуулгын командануудта хододоо PNG ошоно |
| `settings.schema.shell.screenshot-format.label` | File Format | Формат файла | Файлай хэлбэри |
| `settings.schema.shell.screenshot-freeze-screen.description` | Capture the desktop before region selection so moving content stays still | Сделать снимок рабочего стола перед выбором области, чтобы движущийся контент оставался неподвижным | Хэһэг шэлэхэһээ урид ажалай шэрээ абажа, хүдэлжэ байһан агуулга тогтонги байлгаха |
| `settings.schema.shell.screenshot-freeze-screen.label` | Freeze Screen | Заморозить экран | Дэлгэс хүлдөөхэ |
| `settings.schema.shell.screenshot-output.description` | Actions applied after capture, or when you choose Done in the annotation editor. | Действия после захвата экрана или сохранения правок в редакторе. | Зураг абаһанай һүүлдэ, али тэмдэглэлгын редактор соо «Бэлэн» шэлэхэдэ хэрэглэгдэхэ үйлэдэлнүүд. |
| `settings.schema.shell.screenshot-pipe-command.description` | Command run as /bin/sh -lc with the PNG on stdin; for annotators or uploaders (for example: swappy -f - or satty -f -) | Команда запускается как /bin/sh -lc с PNG на stdin; для аннотаторов или загрузчиков (например: swappy -f - или satty -f -) | PNG-ые stdin-дэ абажа, /bin/sh -lc болгон гүйсэдхэгдэхэ команда; тэмдэглэгшэ али ашаалагша программануудта (жэшээлбэл: swappy -f - али satty -f -) |
| `settings.schema.shell.screenshot-pipe-command.label` | Pipe Command | Команда pipe | Дамжуулгын команда |
| `settings.schema.shell.screenshot-pipe-command.placeholder` | swappy -f - | swappy -f - | swappy -f - |
| `settings.schema.shell.screenshot-pipe-to-command.description` | Send the captured PNG to a shell command on stdin | Отправлять захваченный PNG shell-команде через stdin | Абагдаһан PNG-ые stdin-ээр shell командада эльгээхэ |
| `settings.schema.shell.screenshot-pipe-to-command.label` | Pipe to Command | Передать команде | Командада дамжуулха |
| `settings.schema.shell.screenshot-quality.description` | Compression quality for JPEG, WebP, and JPEG XL files; 100 saves WebP and JPEG XL losslessly | Качество сжатия для JPEG, WebP и JPEG XL; значение 100 обеспечивает сохранение WebP и JPEG XL без потерь | JPEG, WebP ба JPEG XL файлнуудай шахалтын шанар; 100 хадаа WebP ба JPEG XL-ые шанар алдангүй хадгална |
| `settings.schema.shell.screenshot-quality.label` | Quality | Качество | Шанар |
| `settings.schema.shell.screenshot-region-border-width.description` | Width of the border around the selected region | Толщина рамки вокруг выделенной области | Шэлэгдэһэн хэһэгэй эргэн тойронхи хүреэгэй үргэн |
| `settings.schema.shell.screenshot-region-border-width.label` | Region Border Width | Толщина рамки выделенной области | Хэһэгэй хүреэгэй үргэн |
| `settings.schema.shell.screenshot-region-dim-opacity.description` | Opacity of the darkened area around the selected region | Непрозрачность затемнения вокруг выделенной области | Шэлэгдэһэн хэһэгэй эргэн тойронхи харанхылагдаһан газарай тунгалаг |
| `settings.schema.shell.screenshot-region-dim-opacity.label` | Region Dim Opacity | Непрозрачность затемнения области | Хэһэгэй бүдэгэй тунгалаг |
| `settings.schema.shell.screenshot-region-modifier.description` | Modifier to move or resize a selected region: left-drag to move, right-drag to resize from the outer thirds (corners resize both axes). None (default) keeps the plain drag-to-adjust behavior. With Space, only Enter confirms the region | Модификатор для перемещения или изменения размера выделенной области: перетаскивание левой кнопкой мыши перемещает область, правой — изменяет её размер от внешних третей (углы позволяют изменять размер по обеим осям). None (по умолчанию) сохраняет обычное поведение настройки области перетаскиванием. При использовании Space подтвердить выделение можно только клавишей Enter. | Шэлэгдэһэн хэһэгые нүүлгэхэ али хэмжээень хубилгаха модификатор: зүүн тобшоор татажа нүүлгэхэ, баруун тобшоор гадаада гурбанай нэгэ хэһэгһээ татажа хэмжээ хубилгаха (булангууд хоёр тэнхэлгээр хубилгана). «Үгы» (анханай) юрын татажа тааруулгые үлөөнэ. Space-тэй үедэ зүгөөр Enter хэһэгые баталана |
| `settings.schema.shell.screenshot-region-modifier.label` | Move/Resize Modifier | Модификатор перемещения и изменения размера | Нүүлгэхэ/хэмжээ хубилгаха модификатор |
| `settings.schema.shell.screenshot-remember-last-region.description` | Pre-select the last region (including after cancel) on the next region screenshot | Предварительно выделять последнюю область (в том числе после отмены) при следующем снимке области | Удаадахи хэһэгэй дэлгэсэй зурагта һүүлшын хэһэгые (болюулһанай һүүлдэшье) урид шэлэхэ |
| `settings.schema.shell.screenshot-remember-last-region.label` | Remember Last Region | Запоминать последнюю область | Һүүлшын хэһэгые һанажа байха |
| `settings.schema.shell.screenshot-save-to-file.description` | Write screenshots to the output directory in the chosen file format | Сохранять снимки экрана в выбранном формате в указанную папку | Дэлгэсэй зурагуудые гаргалтын хабтаһанда шэлэгдэһэн файлай хэлбэреэр бэшэхэ |
| `settings.schema.shell.screenshot-save-to-file.label` | Save to File | Сохранить в файл | Файлда хадгалха |
| `settings.schema.shell.screenshot-show-cursor.description` | Include the mouse pointer in screenshots | Отображать курсор мыши на снимках экрана | Дэлгэсэй зурагуудта хулганын курсорые оруулха |
| `settings.schema.shell.screenshot-show-cursor.label` | Show Cursor | Показать курсор | Курсор харуулха |
| `settings.schema.shell.screenshot-show-region-dimensions.description` | Show the size badge while resizing or moving a region | Показывать размер области при изменении её размера или перемещении | Хэһэгэй хэмжээ хубилгахада али нүүлгэхэдэ хэмжээнэй тэмдэг харуулха |
| `settings.schema.shell.screenshot-show-region-dimensions.label` | Show Region Dimensions | Показывать размеры области | Хэһэгэй хэмжээнүүдые харуулха |
| `settings.schema.shell.screenshot-show-region-hint.description` | Show the confirm hint with keybinds (Copy, Save, Cancel) while confirming a region | Показывать подсказку с горячими клавишами (Копировать, Сохранить, Отмена) при подтверждении выделенной области | Хэһэг баталхада түргэн тобшонуудтай (Хуулбарилха, Хадгалха, Болихо) баталгын заабари харуулха |
| `settings.schema.shell.screenshot-show-region-hint.label` | Show Region Hint | Показывать подсказку для области | Хэһэгэй заабари харуулха |
| `settings.schema.shell.screenshot-skip-annotate-on-copy-save.description` | Copy and Save in the region overlay deliver immediately; Enter and Space still open the editor | «Копировать» и «Сохранить» в оверлее области сразу выдают результат; Enter и Space по-прежнему открывают редактор | Хэһэгэй бүрхэбшэ соохи «Хуулбарилха» ба «Хадгалха» тэрэ дороо дамжуулна; Enter ба Space редакторые теэд лэ нээнэ |
| `settings.schema.shell.screenshot-skip-annotate-on-copy-save.label` | Skip Editor on Copy or Save | Пропускать редактор при копировании или сохранении | Хуулбарилха али хадгалхада редактор алгасаха |
| `settings.schema.shell.settings-expand-all-groups.description` | Open every settings group expanded instead of only the first one on each page | Раскрывать все группы настроек, а не только первую на каждой странице | Хуудаһа бүриин зүгөөр нэгэдэхи бүлэг бэшэ, бүхы тохиргоонуудай бүлэгүүдые задалагдаһаар нээхэ |
| `settings.schema.shell.settings-expand-all-groups.label` | Expand All Settings Groups | Раскрывать все группы настроек | Бүхы тохиргоонуудай бүлэгүүдые задалха |
| `settings.schema.shell.settings-window-translucent.description` | Make the Settings background translucent for compositor effects | Полупрозрачный фон Настроек (для эффектов размытия) | Композиторой эффектнүүдэй тула Тохиргоонуудай дэбисхэрые тунгалаг болгохо |
| `settings.schema.shell.settings-window-translucent.label` | Settings Translucent Background | Полупрозрачный фон Настроек | Тохиргоонуудай тунгалаг дэбисхэр |
| `settings.schema.shell.show-location.description` | Show location name in weather widgets | Показывать название местоположения в виджетах погоды | Уларилай шэнжын виджетнүүдтэ байдаг газарай нэрэ харуулха |
| `settings.schema.shell.show-location.label` | Show Location | Показать местоположение | Байдаг газар харуулха |
| `settings.schema.shell.sync-greeter.button` | Sync Now | Синхронизировать сейчас | Мүнөө таарулха |
| `settings.schema.shell.sync-greeter.description` | Copy the current appearance and monitor arrangement to Noctalia Greeter. Administrator approval is requested unless system policy authorizes passwordless sync for your user. | Скопировать текущий внешний вид и расположение мониторов в Noctalia Greeter. Потребуется подтверждение администратора, если только системная политика не разрешает беспарольную синхронизацию для вашего пользователя. | Мүнөөнэй харагдаса ба мониторнуудай байрлуулгые Noctalia орохо дэлгэсэ руу хуулбарилха. Системын бодолго таны хэрэглэгшэдэ нюуса үгэгүй таарулга зүбшөөгөөгүй һаа, администраторой зүбшөөл эрилтэлэгдэнэ. |
| `settings.schema.shell.telemetry.description` | Sends a small anonymous startup ping with version, OS, compositor, monitor resolutions, RAM, and UI scale | Отправлять небольшой анонимный ping при запуске с версией, ОС, композитором, разрешениями мониторов, RAM и масштабом UI | Хубилбари, ОС, композитор, мониторнуудай нягтал, һанамжа ба интерфейсэй масштабтай нэрэгүй жэжэхэн эхилэлэй дохёо эльгээнэ |
| `settings.schema.shell.telemetry.label` | Anonymous Startup Ping | Анонимный ping при запуске | Нэрэгүй эхилэлэй дохёо |
| `settings.schema.shell.time-format.description` | Default time format for shell UI without its own setting | Формат времени по умолчанию для интерфейса оболочки, если нет отдельной настройки | Өөрын тохиргоогүй оболочкын интерфейсэй анханай сагай хэлбэри |
| `settings.schema.shell.time-format.label` | Time Format | Формат времени | Сагай хэлбэри |
| `settings.schema.shell.umbriel-audio-provider.description` | Share the audio spectrum with Umbriel effects, even without a visualizer widget | Передавать аудиоспектр эффектам Umbriel, даже без виджета визуализатора | Визуализаторой виджетгүйшье, абяанай спектрые Umbriel эффектнүүдтэй хубаалдаха |
| `settings.schema.shell.umbriel-audio-provider.label` | Provide Audio to Umbriel | Передавать звук в Umbriel | Umbriel-дэ абяан үгэхэ |
| `settings.schema.shell.umbriel-overview-close-on-launch.description` | Close the overview when an app launches from the launcher while the umbriel overview is open | Закрывать обзор Umbriel при запуске приложения из лаунчера, пока обзор открыт | umbriel тойм нээлтэй үедэ эхилүүлэгшэһээ программа эхилхэдэ тоймые хааха |
| `settings.schema.shell.umbriel-overview-close-on-launch.label` | Close on Launch | Закрывать при запуске | Эхилүүлхэдэ хааха |
| `settings.schema.shell.umbriel-overview-type-to-launch.description` | Open the launcher when typing in umbriel overview; uses a tiny keyboard-focus surface while overview is open | Открывать лаунчер при вводе текста в обзоре Umbriel; когда обзор открыт, используется небольшая поверхность для фокуса клавиатуры | umbriel тойм соо бэшэхэдэ эхилүүлэгшые нээхэ; тойм нээлтэй үедэ тобшолуурай анхаралай жэжэхэн гадарга хэрэглэнэ |
| `settings.schema.shell.umbriel-overview-type-to-launch.label` | Type to Launch | Введите для запуска | Бэшэжэ эхилүүлхэ |
| `settings.schema.shell.window-switcher-current-workspace-only.description` | List only windows on the active workspace; turn off to include windows from every workspace | Показывать только окна активного рабочего пространства; выключите, чтобы показывать окна со всех рабочих пространств | Зүгөөр идэбхитэй ажалта дайдын сонхонуудые жагсааха; бүхы ажалта дайдануудай сонхонуудые оруулхын тула унтарагты |
| `settings.schema.shell.window-switcher-current-workspace-only.label` | Current Workspace Only | Только текущее рабочее пространство | Зүгөөр мүнөөнэй ажалта дайда |
| `settings.schema.shell.window-switcher-mru.description` | Order windows in the switcher by most recently used rather than workspace and screen layout | Упорядочивать окна в переключателе по последнему использованию, а не по рабочим пространствам и расположению на экране | Һэлгэгшэ соо сонхонуудые ажалта дайда ба дэлгэсэй байрлуулгаар бэшэ, һаяхан хэрэглэгдэһэн дараалалаар табиха |
| `settings.schema.shell.window-switcher-mru.label` | Most Recently Used Order | Порядок по последнему использованию | Һаяхан хэрэглэгдэһэн дараалал |
| `settings.schema.shell.window-switcher-show-all-outputs.description` | List windows from every monitor; turn off to list only windows on the monitor showing the switcher | Показывать окна со всех мониторов; выключите, чтобы показывать только окна монитора, на котором открыт переключатель | Бүхы мониторнуудай сонхонуудые жагсааха; зүгөөр һэлгэгшэ харуулжа байһан мониторой сонхонуудые жагсаахын тула унтарагты |
| `settings.schema.shell.window-switcher-show-all-outputs.label` | Show All Monitors | Показывать все мониторы | Бүхы мониторнуудые харуулха |
| `settings.schema.shell.window-switcher-show-app-icon.description` | Show each application's icon over its window preview; icons are always shown in Icons Only | Show captions below previews, or the selected window title below the icon grid | Программа бүриин тэмдэгые сонхынь уридшалан харалга дээрэ харуулха; «Зүгөөр тэмдэгүүд» гуримда тэмдэгүүд хододоо харагдана |
| `settings.schema.shell.window-switcher-show-app-icon.label` | Show Application Icon | Показывать значок приложения | Программын тэмдэг харуулха |
| `settings.schema.shell.window-switcher-show-caption.description` | Show captions below previews, or the selected window title below the icon grid | Показывать подписи под миниатюрами или название выбранного окна под сеткой значков. | Уридшалан харалгануудай доро бэшэгүүдые, али тэмдэгүүдэй торой доро шэлэгдэһэн сонхын нэрые харуулха |
| `settings.schema.shell.window-switcher-show-caption.label` | Show Caption | Показывать подпись | Бэшэг харуулха |
| `settings.schema.shell.window-switcher-show-count.description` | Show the current position and total window count above the switcher | Показывать текущую позицию и общее число окон над предпросмотрами | Һэлгэгшын дээрэ мүнөөнэй байрлал ба сонхонуудай нийтэ тоо харуулха |
| `settings.schema.shell.window-switcher-show-count.label` | Show Window Count | Показывать число окон | Сонхонуудай тоо харуулха |
| `settings.schema.shell.window-switcher-style.description` | Choose the preview carousel, compact preview strip, preview grid, or icons-only grid | Выберите карусель предварительного просмотра, компактную ленту предпросмотра, сетку предпросмотра или сетку только со значками | Уридшалан харалгын карусель, жэгдэ уридшалан харалгын туузан, уридшалан харалгын тор, али зүгөөр тэмдэгүүдэй тор шэлэхэ |
| `settings.schema.shell.window-switcher-style.label` | Switcher Style | Стиль переключателя | Һэлгэгшын хэб |

## `settings.schema.system`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.schema.system.battery-device-warning-threshold.description` | Override the battery warning threshold for this device (0 disables warnings for this device) | Переопределить порог предупреждения о заряде батареи для этого устройства (0 - отключает предупреждения для этого устройства) | Энэ түхеэрэмжын батарейн һэргылэлгын хизаарые дараха (0 — энэ түхеэрэмжэдэ һэргылэлгэнүүдые унтарааха) |
| `settings.schema.system.battery-device-warning-threshold.label` | {device} Warning Threshold | {device}: порог предупреждения | {device} һэргылэлгын хизаар |
| `settings.schema.system.battery-warning-threshold.description` | System battery percentage at or below which the shell sends a low-battery notification and battery widgets use their warning color (0 disables) | Процент заряда батареи, при котором оболочка отправляет уведомление о низком заряде, а виджеты батареи используют цвет предупреждения (0 - для отключения) | Системын батарейн процент энэ хэмжээндэ хүрэхэдэ али доошоо бууралхада, оболочко батарей бага тухай мэдээсэл эльгээжэ, батарейн виджетнүүд һэргылэлгын үнгэ хэрэглэнэ (0 — унтарааха) |
| `settings.schema.system.battery-warning-threshold.label` | Battery Warning Threshold | Порог предупреждения о батарее | Батарейн һэргылэлгын хизаар |

## `settings.schema.templates`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.schema.templates.builtin-ids.description` | Toggle bundled app templates to render on each theme change | Переключать встроенные шаблоны приложений при каждом изменении темы | Темэ хубилха бүри зурагдаха суурилагдаһан программануудай загбарнуудые аһааха/унтарааха |
| `settings.schema.templates.builtin-ids.empty` | No built-in templates are available. | Встроенных шаблонов нет. | Суурилагдаһан загбар үгы. |
| `settings.schema.templates.builtin-ids.label` | Built-In Templates | Встроенные шаблоны | Суурилагдаһан загбарнууд |
| `settings.schema.templates.community-ids.description` | Browse and enable community templates applied on each theme change | Переключать кешированные шаблоны сообщества при каждом изменении темы | Темэ хубилха бүри хэрэглэгдэхэ олон нийтын загбарнуудые хараха ба аһааха |
| `settings.schema.templates.community-ids.empty` | No community templates are available yet. Enable community templates and refresh the catalog first. | Шаблоны сообщества пока недоступны. Включите шаблоны сообщества и сначала обновите каталог. | Олон нийтын загбарнууд мүнөөдэр үгы. Түрүүн олон нийтын загбарнуудые аһаагаад, каталог шэнэлэгты. |
| `settings.schema.templates.community-ids.label` | Community Templates | Шаблоны сообщества | Олон нийтын загбарнууд |
| `settings.schema.templates.dynamic-output` | Output path is resolved when the template is applied | Путь вывода определяется при применении шаблона | Гаргалтын зам загбар хэрэглэгдэхэдэ тодорхойлогдоно |
| `settings.schema.templates.enable-builtins.description` | Use the bundled catalog of theme templates for apps | Использовать встроенный каталог шаблонов тем для приложений | Программануудай темын загбарнуудай суурилагдаһан каталог хэрэглэхэ |
| `settings.schema.templates.enable-builtins.label` | Enable Built-In Templates | Включить встроенные шаблоны | Суурилагдаһан загбарнуудые аһааха |
| `settings.schema.templates.enable-community-templates.description` | Download and apply templates from the community catalog | Загружать и применять шаблоны из каталога сообщества | Олон нийтын каталогһоо загбарнуудые татажа хэрэглэхэ |
| `settings.schema.templates.enable-community-templates.label` | Enable Community Templates | Включить шаблоны сообщества | Олон нийтын загбарнуудые аһааха |

## `settings.schema.wallpaper`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.schema.wallpaper.automation.description` | Cycle wallpapers automatically on a timer | Автоматическое переключение обоев по таймеру | Дэбисхэр зурагуудые таймераар автоматаар һэлгэхэ |
| `settings.schema.wallpaper.automation.label` | Automatic Rotation | Автоматическая смена | Автоматаар һэлгэхэ |
| `settings.schema.wallpaper.automation-interval.description` | Seconds between wallpaper changes | Секунды между сменой обоев | Дэбисхэр зураг һэлгэлгэнүүдэй хоорондохи секундүүд |
| `settings.schema.wallpaper.automation-interval.label` | Rotation Interval | Интервал смены | Һэлгэлгын үе |
| `settings.schema.wallpaper.automation-order.description` | Pick wallpapers randomly or alphabetically | Выбирать обои случайно или по алфавиту | Дэбисхэр зурагуудые дуратайгаар али үзэгэй дараалалаар шэлэхэ |
| `settings.schema.wallpaper.automation-order.label` | Order | Порядок | Дараалал |
| `settings.schema.wallpaper.automation-pause-on-fullscreen.description` | Hold rotation while a window is fullscreen | Приостанавливать вращение, пока окно открыто в полноэкранном режиме | Сонхо бүтэн дэлгэсэй үедэ һэлгэлгэ зогсоохо |
| `settings.schema.wallpaper.automation-pause-on-fullscreen.label` | Pause in Fullscreen | Приостанавливать в полноэкранном режиме | Бүтэн дэлгэсэй үедэ зогсоохо |
| `settings.schema.wallpaper.automation-recursive.description` | Search nested folders for wallpapers | Искать обои во вложенных папках | Дэбисхэр зурагуудые доторхи хабтаһануудта бэдэрхэ |
| `settings.schema.wallpaper.automation-recursive.label` | Include Subfolders | Включить подпапки | Доторхи хабтаһануудые оруулха |
| `settings.schema.wallpaper.directory.description` | Folder containing wallpapers; leave empty to use the standard XDG Pictures directory | Папка с обоями; оставьте пустым, чтобы использовать стандартный путь (XDG) | Дэбисхэр зурагуудтай хабтаһан; XDG стандарт Зурагууд хабтаһан хэрэглэхын тула хоосон орхигты |
| `settings.schema.wallpaper.directory.label` | Wallpaper Directory | Каталог обоев | Дэбисхэр зурагуудай хабтаһан |
| `settings.schema.wallpaper.directory-dark.description` | Wallpaper folder used in dark theme mode | Папка обоев для тёмного режима темы | Харанхы темын гуримда хэрэглэгдэхэ дэбисхэр зурагуудай хабтаһан |
| `settings.schema.wallpaper.directory-dark.label` | Dark Mode Directory | Каталог тёмного режима | Харанхы гуримай хабтаһан |
| `settings.schema.wallpaper.directory-dark.placeholder` | ~/Pictures/Wallpapers | ~/Pictures/Wallpapers | ~/Pictures/Wallpapers |
| `settings.schema.wallpaper.directory-light.description` | Wallpaper folder used in light theme mode | Папка обоев для светлого режима темы | Гэгээн темын гуримда хэрэглэгдэхэ дэбисхэр зурагуудай хабтаһан |
| `settings.schema.wallpaper.directory-light.label` | Light Mode Directory | Каталог светлого режима | Гэгээн гуримай хабтаһан |
| `settings.schema.wallpaper.directory-light.placeholder` | ~/Pictures/Wallpapers | ~/Pictures/Wallpapers | ~/Pictures/Wallpapers |
| `settings.schema.wallpaper.edge-smoothness.description` | Feathering of transition edges between wallpapers | Смягчение краёв перехода между обоями | Дэбисхэр зурагуудай хоорондохи шэлжэлтын хизаарнуудай зөөлэн бүдэгэрүүлгэ |
| `settings.schema.wallpaper.edge-smoothness.label` | Edge Smoothness | Плавность края | Хизаарай зөөлэн |
| `settings.schema.wallpaper.enabled.description` | Enable the wallpaper service | Включить службу обоев | Дэбисхэр зурагай сервис аһааха |
| `settings.schema.wallpaper.fill-color.description` | Solid color shown behind image in uncovered areas | Сплошной цвет, отображаемый за изображением в незакрытых областях | Зурагай бүрхөөгүй газарнуудта саанаһаань харагдаха нэгэ үнгэ |
| `settings.schema.wallpaper.fill-mode.description` | How wallpapers fit the screen | Как обои подгоняются под экран | Дэбисхэр зурагууд дэлгэсэдэ яажа тааруулагдаха |
| `settings.schema.wallpaper.fill-mode.label` | Fill Mode | Режим заполнения | Дүүргэлгын гурим |
| `settings.schema.wallpaper.monitor-directory.label` | Wallpaper Directory | Каталог обоев | Дэбисхэр зурагуудай хабтаһан |
| `settings.schema.wallpaper.monitor-directory-dark.label` | Dark Mode Directory | Каталог тёмного режима | Харанхы гуримай хабтаһан |
| `settings.schema.wallpaper.monitor-directory-dark.placeholder` | ~/Pictures/Wallpapers | ~/Pictures/Wallpapers | ~/Pictures/Wallpapers |
| `settings.schema.wallpaper.monitor-directory-light.label` | Light Mode Directory | Каталог светлого режима | Гэгээн гуримай хабтаһан |
| `settings.schema.wallpaper.monitor-directory-light.placeholder` | ~/Pictures/Wallpapers | ~/Pictures/Wallpapers | ~/Pictures/Wallpapers |
| `settings.schema.wallpaper.panel.button` | Open Panel | Открыть панель | Самбар нээхэ |
| `settings.schema.wallpaper.panel.description` | Open the wallpaper picker panel | Открыть панель выбора обоев | Дэбисхэр зураг шэлэгшын самбар нээхэ |
| `settings.schema.wallpaper.panel.label` | Wallpaper Panel | Панель обоев | Дэбисхэр зурагай самбар |
| `settings.schema.wallpaper.per-monitor-directories.description` | Use separate wallpaper folders for each monitor | Использовать отдельные папки обоев для каждого монитора | Монитор бүридэ тусгай дэбисхэр зурагай хабтаһан хэрэглэхэ |
| `settings.schema.wallpaper.per-monitor-directories.label` | Per-Monitor Directories | Каталоги для каждого монитора | Монитор бүриин хабтаһанууд |
| `settings.schema.wallpaper.sync-transitions.description` | Use the same transition effect on all monitors when wallpapers change | Использовать одинаковый эффект перехода на всех мониторах при смене обоев | Дэбисхэр зураг хубилхада бүхы мониторнуудта нэгэ шэлжэлтын эффект хэрэглэхэ |
| `settings.schema.wallpaper.sync-transitions.label` | Sync Transitions Across Monitors | Синхронизировать переходы между мониторами | Мониторнуудай шэлжэлтэнүүдые таарулха |
| `settings.schema.wallpaper.transition-duration.description` | Length of the wallpaper change animation in milliseconds | Продолжительность анимации смены обоев в миллисекундах | Дэбисхэр зураг һэлгэлгын анимациин үргэлжэлгэ, миллисекундээр |
| `settings.schema.wallpaper.transition-duration.label` | Transition Duration | Продолжительность перехода | Шэлжэлтын үргэлжэлгэ |
| `settings.schema.wallpaper.transition-on-startup.description` | Play a transition when the shell first shows a wallpaper | Проигрывать переход при первом показе обоев оболочкой | Оболочко түрүүшынхиеэ дэбисхэр зураг харуулхада шэлжэлтэ наадуулха |
| `settings.schema.wallpaper.transition-on-startup.label` | Animate on Startup | Анимация при запуске | Эхилхэдэ анимаци |
| `settings.schema.wallpaper.transitions.description` | Effects available when changing wallpaper (one is picked at random per change) | Эффекты, доступные при смене обоев (один выбирается случайным образом при каждой смене) | Дэбисхэр зураг һэлгэхэдэ хэрэглэгдэхэ эффектнүүд (һэлгэлгэ бүридэ нэгэниинь дуратайгаар шэлэгдэнэ) |
| `settings.schema.wallpaper.transitions.label` | Transition Effects | Эффекты перехода | Шэлжэлтын эффектнүүд |

## `settings.session-actions.countdown-seconds-description`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.session-actions.countdown-seconds-description` | Wait this many seconds before running. Activate again to confirm immediately. 0 runs at once. | Задержка перед запуском в секундах. Повторная активация выполнит действие немедленно. При "0" запуск происходит без задержки. | Гүйсэдхэхэһээ урид энэ хэды секунд хүлеэхэ. Тэрэ дороо баталхын тула дахин идэбхижүүлэгты. 0 — тэрэ дороо гүйсэдхэнэ. |

## `settings.storage-recovery.button`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.storage-recovery.button` | Reset Private Storage | Сброс хранилища | Хубиин хадгаламжа хаяха |

## `settings.storage-recovery.button-confirm`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.storage-recovery.button-confirm` | Confirm Storage Reset | Подтвердить сброс хранилища | Хадгаламжа хаялга баталха |

## `settings.storage-recovery.description`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.storage-recovery.description` | Permanently delete saved clipboard and notification history, notification images, and the calendar event cache, then reopen private storage (a configured key file is never modified) | Безвозвратно удалить сохранённую историю буфера обмена и уведомлений, изображения уведомлений и кэш событий календаря, а затем повторно открыть приватное хранилище (настроенный файл ключа никогда не изменяется) | Хадгалагдаһан түр һанаанай ба мэдээсэлэй түүхэ, мэдээсэлнүүдэй зурагууд ба литын үйлэ ябадалнуудай кэшые байнгаа усадхажа, хубиин хадгаламжые дахин нээхэ (тохируулагдаһан түлхюурэй файл хэзээшье хубилгагдахагүй) |

## `settings.storage-recovery.error-delete`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.storage-recovery.error-delete` | Some private storage files could not be deleted. The storage key was preserved. | Некоторые файлы личного хранилища не удалось удалить. Ключ хранилища сохранён. | Хубиин хадгаламжын зарим файлнууд усадхагдабагүй. Хадгаламжын түлхюур хадгалагдаа. |

## `settings.storage-recovery.error-key`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.storage-recovery.error-key` | Private storage files were deleted, but secure storage could not be reopened. Fix access and retry. | Файлы личного хранилища удалены, но защищённое хранилище не удалось открыть заново. Восстановите доступ и повторите попытку. | Хубиин хадгаламжын файлнууд усадхагдаа, гэбэшье аюулгүй хадгаламжа дахин нээгдэбэгүй. Хүрэлгые заһаад, дахин туршагты. |

## `settings.storage-recovery.label`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.storage-recovery.label` | Recover Private Storage | Восстановить хранилище | Хубиин хадгаламжа һэргээхэ |

## `settings.storage-recovery.success`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.storage-recovery.success` | Private storage was reset successfully. | Сброс хранилища выполнен успешно. | Хубиин хадгаламжа амжалтатай хаягдаа. |

## `settings.templates.documentation`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.templates.documentation` | Documentation | Документация | Документаци |

## `settings.templates.readme`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.templates.readme` | Readme | Файл README | Readme |

## `settings.templates.store`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.templates.store.browse` | Browse Templates | Обзор шаблонов | Загбарнуудые хараха |
| `settings.templates.store.empty` | No templates match your filters | Нет шаблонов, соответствующих заданным фильтрам | Таны шүүлтүүрнүүдтэ таараха загбар үгы |
| `settings.templates.store.enabled-count` | {count} enabled | {count} активно | {count} аһаатай |
| `settings.templates.store.filter-enabled` | Enabled | Активные | Аһаатай |
| `settings.templates.store.results-count` | {count} templates | {count} шаблонов | {count} загбар |
| `settings.templates.store.search-placeholder` | Search templates… | Поиск шаблонов… | Загбарнуудые бэдэрхэ… |
| `settings.templates.store.sort-category-asc` | Sort by category (A-Z) | Сортировать по категории (А-Я) | Категориор илгаха (А-Я) |
| `settings.templates.store.sort-category-desc` | Sort by category (Z-A) | Сортировать по категории (Я-А) | Категориор илгаха (Я-А) |
| `settings.templates.store.title` | Community Templates | Шаблоны сообщества | Олон нийтын загбарнууд |

## `settings.widgets.actions`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.widgets.actions.commands.annotate.description` | Draw on the screen over running apps; press Z or the Freeze button to capture the background | Рисуйте поверх открытых приложений. Нажмите Z или «Заморозить», чтобы захватить фон. | Ажаллажа байһан программануудай дээгүүр дэлгэс дээрэ зураха; дэбисхэр абахын тула Z али «Хүлдөөхэ» тобшо дарагты |
| `settings.widgets.actions.commands.annotate.label` | Annotate screen | Аннотировать экран | Дэлгэс дээрэ тэмдэглэхэ |
| `settings.widgets.actions.commands.bar-auto-hide-set.description` | Set auto-hide state for a bar | Установить состояние автоскрытия для панели | Самбарай автоматаар нюулгын байдал табиха |
| `settings.widgets.actions.commands.bar-auto-hide-set.label` | Set bar auto-hide | Установить автоскрытие панели | Самбарай автоматаар нюулга табиха |
| `settings.widgets.actions.commands.bar-hide.description` | Hide one or all bars and release their layout gaps | Скрыть одну или все панели и освободить занимаемые ими отступы | Нэгэ али бүхы самбарнуудые нюужа, байрлуулгын зайнуудыень сүлөөлхэ |
| `settings.widgets.actions.commands.bar-hide.label` | Hide bar | Скрыть панель | Самбар нюуха |
| `settings.widgets.actions.commands.bar-layer-set.description` | Set one or all bar layers | Установить слой для одной или всех панелей | Нэгэ али бүхы самбарнуудай давхарга табиха |
| `settings.widgets.actions.commands.bar-layer-set.label` | Set bar layer | Установить слой панели | Самбарай давхарга табиха |
| `settings.widgets.actions.commands.bar-reserve-toggle.description` | Toggle reserve space for one or all bars | Переключить резервирование места для одной или всех панелей | Нэгэ али бүхы самбарнуудай нөөсэ зай аһааха/унтарааха |
| `settings.widgets.actions.commands.bar-reserve-toggle.label` | Toggle bar reserved space | Переключить резервирование места панели | Самбарай нөөсэ зай аһааха/унтарааха |
| `settings.widgets.actions.commands.bar-show.description` | Show one or all bars | Показать одну или все панели | Нэгэ али бүхы самбарнуудые харуулха |
| `settings.widgets.actions.commands.bar-show.label` | Show bar | Показать панель | Самбар харуулха |
| `settings.widgets.actions.commands.bar-toggle.description` | Toggle visibility for one or all bars | Переключить видимость одной или всех панелей | Нэгэ али бүхы самбарнуудай харагдаса аһааха/унтарааха |
| `settings.widgets.actions.commands.bar-toggle.label` | Toggle bar | Переключить панель | Самбар аһааха/унтарааха |
| `settings.widgets.actions.commands.bluetooth-disable.description` | Disable Bluetooth | Отключение Bluetooth | Bluetooth унтарааха |
| `settings.widgets.actions.commands.bluetooth-disable.label` | Disable Bluetooth | Отключить Bluetooth | Bluetooth унтарааха |
| `settings.widgets.actions.commands.bluetooth-enable.description` | Enable Bluetooth | Включение Bluetooth | Bluetooth аһааха |
| `settings.widgets.actions.commands.bluetooth-enable.label` | Enable Bluetooth | Включить Bluetooth | Bluetooth аһааха |
| `settings.widgets.actions.commands.bluetooth-status.description` | Print Bluetooth state | Отображение состояния Bluetooth | Bluetooth байдал хэблэхэ |
| `settings.widgets.actions.commands.bluetooth-status.label` | Bluetooth status | Статус Bluetooth | Bluetooth байдал |
| `settings.widgets.actions.commands.bluetooth-toggle.description` | Toggle Bluetooth | Переключение состояния Bluetooth | Bluetooth аһааха/унтарааха |
| `settings.widgets.actions.commands.bluetooth-toggle.label` | Toggle Bluetooth | Переключить Bluetooth | Bluetooth аһааха/унтарааха |
| `settings.widgets.actions.commands.brightness-down.description` | Decrease brightness (defaults to current monitor) | Уменьшить яркость (по умолчанию на текущем мониторе) | Ялагар багадхаха (анханайнь — мүнөөнэй монитор) |
| `settings.widgets.actions.commands.brightness-down.label` | Decrease brightness | Уменьшить яркость | Ялагар багадхаха |
| `settings.widgets.actions.commands.brightness-list-backlight-devices.description` | List available sysfs backlight device names | Вывести список доступных устройств подсветки в sysfs | Хүрэмжэтэй sysfs гэрэлтүүлгын түхеэрэмжэнүүдэй нэрэнүүдые жагсааха |
| `settings.widgets.actions.commands.brightness-list-backlight-devices.label` | List backlight devices | Список устройств | Гэрэлтүүлгын түхеэрэмжэнүүдые жагсааха |
| `settings.widgets.actions.commands.brightness-osd.description` | Show brightness OSD without changing brightness | Показать OSD яркости без изменения её уровня | Ялагар хубилгангүйгөөр ялагарай OSD харуулха |
| `settings.widgets.actions.commands.brightness-osd.label` | Show brightness OSD | Показать OSD яркости | Ялагарай OSD харуулха |
| `settings.widgets.actions.commands.brightness-set.description` | Set brightness (defaults to current monitor) | Установить яркость (по умолчанию для текущего монитора) | Ялагар табиха (анханайнь — мүнөөнэй монитор) |
| `settings.widgets.actions.commands.brightness-set.label` | Set brightness | Установить яркость | Ялагар табиха |
| `settings.widgets.actions.commands.brightness-up.description` | Increase brightness (defaults to current monitor) | Увеличить яркость (по умолчанию на текущем мониторе) | Ялагар ехэдхэхэ (анханайнь — мүнөөнэй монитор) |
| `settings.widgets.actions.commands.brightness-up.label` | Increase brightness | Увеличить яркость | Ялагар ехэдхэхэ |
| `settings.widgets.actions.commands.caffeine-disable.description` | Disable caffeine (idle inhibitor) | Отключить Caffeine (ингибитор простоя) | Кофеин унтарааха (хүдэлгөөнгүй үе хориглогшо) |
| `settings.widgets.actions.commands.caffeine-disable.label` | Disable caffeine | Отключить Caffeine | Кофеин унтарааха |
| `settings.widgets.actions.commands.caffeine-enable.description` | Enable caffeine (idle inhibitor) | Включить Caffeine (ингибитор простоя) | Кофеин аһааха (хүдэлгөөнгүй үе хориглогшо) |
| `settings.widgets.actions.commands.caffeine-enable.label` | Enable caffeine | Включить Caffeine | Кофеин аһааха |
| `settings.widgets.actions.commands.caffeine-toggle.description` | Toggle caffeine (idle inhibitor) | Переключить Caffeine (ингибитор простоя) | Кофеин аһааха/унтарааха (хүдэлгөөнгүй үе хориглогшо) |
| `settings.widgets.actions.commands.caffeine-toggle.label` | Toggle caffeine | Переключить Caffeine | Кофеин аһааха/унтарааха |
| `settings.widgets.actions.commands.clipboard-clear.description` | Clear clipboard history | Очистка истории буфера обмена | Түр һанаанай түүхэ сэбэрлэхэ |
| `settings.widgets.actions.commands.clipboard-clear.label` | Clear clipboard history | Очистить историю буфера обмена | Түр һанаанай түүхэ сэбэрлэхэ |
| `settings.widgets.actions.commands.clipboard-copy.description` | Copy text to the clipboard | Копировать текст в буфер обмена | Текстые түр һанаанда хуулбарилха |
| `settings.widgets.actions.commands.clipboard-copy.label` | Copy to clipboard | Копировать в буфер обмена | Түр һанаанда хуулбарилха |
| `settings.widgets.actions.commands.clipboard-text.description` | Print the most recent clipboard text (empty when the selection holds no text) | Вывести последний текст из буфера обмена (пусто, если в выделении нет текста) | Түр һанаанай эгээл һүүлшын текст хэблэхэ (тэмдэглэгдэһэн юумэн соо текст үгы һаа хоосон) |
| `settings.widgets.actions.commands.clipboard-text.label` | Print clipboard text | Вывести текст буфера обмена | Түр һанаанай текст хэблэхэ |
| `settings.widgets.actions.commands.color-scheme-get.description` | Print active color scheme: <source> <name> (source is builtin, wallpaper, community, or custom) | Вывести активную цветовую схему: <источник> <название> (источник: builtin, wallpaper, community или custom) | Идэбхитэй үнгын схемэ хэблэхэ: <source> <name> (source хадаа builtin, wallpaper, community, али custom) |
| `settings.widgets.actions.commands.color-scheme-get.label` | Get color scheme | Получить цветовую схему | Үнгын схемэ абаха |
| `settings.widgets.actions.commands.color-scheme-set.description` | Set palette source and selection in settings.toml (builtin name, wallpaper generator scheme, community id, or custom scheme folder name) | Установить источник и выбор палитры в settings.toml (имя встроенной схемы, схема генератора обоев, ID схемы сообщества или имя папки пользовательской схемы) | settings.toml соо палитрын эхи үүсэбэри ба шэлэлтэ табиха (суурилагдаһан нэрэ, дэбисхэр зурагай үүсхэгшын схемэ, олон нийтын id, али өөрын схемын хабтаһанай нэрэ) |
| `settings.widgets.actions.commands.color-scheme-set.label` | Set color scheme | Установить цветовую схему | Үнгын схемэ табиха |
| `settings.widgets.actions.commands.config-reload.description` | Reload the config file | Перезагрузка конфигурационного файла | Тохиргоонуудай файл дахин ашаалха |
| `settings.widgets.actions.commands.config-reload.label` | Reload config | Перезагрузить конфигурацию | Тохиргоо дахин ашаалха |
| `settings.widgets.actions.commands.desktop-widgets-edit.description` | Open the desktop widgets editor | Открыть редактор виджетов экрана | Ажалай шэрээнэй виджетнүүдэй редактор нээхэ |
| `settings.widgets.actions.commands.desktop-widgets-edit.label` | Edit desktop widgets | Редактировать виджеты экрана | Ажалай шэрээнэй виджетнүүдые заһаха |
| `settings.widgets.actions.commands.desktop-widgets-exit.description` | Close the desktop widgets editor | Закрыть редактор виджетов экрана | Ажалай шэрээнэй виджетнүүдэй редактор хааха |
| `settings.widgets.actions.commands.desktop-widgets-exit.label` | Exit desktop widget editor | Выйти из редактора виджетов экрана | Ажалай шэрээнэй виджетнүүдэй редакторһоо гараха |
| `settings.widgets.actions.commands.desktop-widgets-hide.description` | Hide desktop widgets now (runtime only; does not change the saved setting) | Скрыть виджеты рабочего стола (только для текущей сессии; сохранённые настройки не изменяются) | Ажалай шэрээнэй виджетнүүдые мүнөө нюуха (зүгөөр ажалай үедэ; хадгалагдаһан тохиргоо хубилхагүй) |
| `settings.widgets.actions.commands.desktop-widgets-hide.label` | Hide desktop widgets | Скрыть виджеты экрана | Ажалай шэрээнэй виджетнүүдые нюуха |
| `settings.widgets.actions.commands.desktop-widgets-show.description` | Show desktop widgets now (runtime only; does not change the saved setting) | Показать виджеты рабочего стола (только для текущей сессии; сохранённые настройки не изменяются) | Ажалай шэрээнэй виджетнүүдые мүнөө харуулха (зүгөөр ажалай үедэ; хадгалагдаһан тохиргоо хубилхагүй) |
| `settings.widgets.actions.commands.desktop-widgets-show.label` | Show desktop widgets | Показать виджеты экрана | Ажалай шэрээнэй виджетнүүдые харуулха |
| `settings.widgets.actions.commands.desktop-widgets-toggle.description` | Toggle desktop widgets visibility (runtime only; does not change the saved setting) | Переключить видимость виджетов рабочего стола (только до перезапуска; не изменяет сохранённую настройку) | Ажалай шэрээнэй виджетнүүдэй харагдаса аһааха/унтарааха (зүгөөр ажалай үедэ; хадгалагдаһан тохиргоо хубилхагүй) |
| `settings.widgets.actions.commands.desktop-widgets-toggle.label` | Toggle desktop widgets | Переключить виджеты рабочего стола | Ажалай шэрээнэй виджетнүүдые аһааха/унтарааха |
| `settings.widgets.actions.commands.desktop-widgets-toggle-edit.description` | Toggle desktop widgets edit mode | Переключить режим редактирования виджетов рабочего стола | Ажалай шэрээнэй виджетнүүдэй заһалгын гурим аһааха/унтарааха |
| `settings.widgets.actions.commands.desktop-widgets-toggle-edit.label` | Toggle desktop widget editor | Переключить редактор виджетов рабочего стола | Ажалай шэрээнэй виджетнүүдэй редактор аһааха/унтарааха |
| `settings.widgets.actions.commands.dock-hide.description` | Hide the dock (persists override) | Скрыть док (переопределение сохраняется) | Докые нюуха (тусгай тохиргоо хадгалагдана) |
| `settings.widgets.actions.commands.dock-hide.label` | Hide dock | Скрыть док | Док нюуха |
| `settings.widgets.actions.commands.dock-reload.description` | Reload dock configuration | Перезагрузка конфигурации дока | Докой тохиргоо дахин ашаалха |
| `settings.widgets.actions.commands.dock-reload.label` | Reload dock | Перезагрузить док | Док дахин ашаалха |
| `settings.widgets.actions.commands.dock-show.description` | Show the dock (persists override) | Показать док (переопределение сохраняется) | Докые харуулха (тусгай тохиргоо хадгалагдана) |
| `settings.widgets.actions.commands.dock-show.label` | Show dock | Показать док | Док харуулха |
| `settings.widgets.actions.commands.dock-toggle.description` | Toggle dock visibility (persists override) | Переключить видимость дока (переопределение сохраняется) | Докой харагдаса аһааха/унтарааха (тусгай тохиргоо хадгалагдана) |
| `settings.widgets.actions.commands.dock-toggle.label` | Toggle dock | Переключить док | Док аһааха/унтарааха |
| `settings.widgets.actions.commands.dpms-off.description` | Turn monitors off | Отключает мониторы | Мониторнуудые унтарааха |
| `settings.widgets.actions.commands.dpms-off.label` | Turn monitors off | Отключить мониторы | Мониторнуудые унтарааха |
| `settings.widgets.actions.commands.dpms-on.description` | Turn monitors on | Включить мониторы | Мониторнуудые аһааха |
| `settings.widgets.actions.commands.dpms-on.label` | Turn monitors on | Включить мониторы | Мониторнуудые аһааха |
| `settings.widgets.actions.commands.effects-profile-set.description` | Set the EasyEffects output or input profile | Установить профиль вывода или ввода EasyEffects | EasyEffects гаргалтын али оруулгын профиль табиха |
| `settings.widgets.actions.commands.effects-profile-set.label` | Set EasyEffects profile | Установить профиль EasyEffects | EasyEffects профиль табиха |
| `settings.widgets.actions.commands.greeter-sync.description` | Sync wallpaper, colors, and monitor layout to Noctalia Greeter | Синхронизировать обои, цвета и расположение мониторов с Noctalia Greeter | Дэбисхэр зураг, үнгэнүүд ба мониторнуудай байрлуулгые Noctalia орохо дэлгэсэтэй таарулха |
| `settings.widgets.actions.commands.greeter-sync.label` | Sync greeter appearance | Синхронизировать внешний вид Greeter | Орохо дэлгэсэй харагдаса таарулха |
| `settings.widgets.actions.commands.keyboard-backlight-down.description` | Decrease all keyboard backlights by 5% | Уменьшить яркость всей подсветки клавиатуры на 5% | Тобшолуурай бүхы гэрэлтүүлгые 5%-аар багадхаха |
| `settings.widgets.actions.commands.keyboard-backlight-down.label` | Decrease keyboard backlight | Уменьшить подсветку клавиатуры | Тобшолуурай гэрэлтүүлгэ багадхаха |
| `settings.widgets.actions.commands.keyboard-backlight-osd.description` | Show keyboard backlight OSD without changing brightness | Показать OSD подсветки клавиатуры без изменения яркости | Ялагар хубилгангүйгөөр тобшолуурай гэрэлтүүлгын OSD харуулха |
| `settings.widgets.actions.commands.keyboard-backlight-osd.label` | Show keyboard backlight OSD | Показать OSD подсветки клавиатуры | Тобшолуурай гэрэлтүүлгын OSD харуулха |
| `settings.widgets.actions.commands.keyboard-backlight-set.description` | Set all keyboard backlights (0-100 percentage) | Установить подсветку всех клавиатур (0–100 процентов) | Тобшолуурай бүхы гэрэлтүүлгые табиха (0-100 процент) |
| `settings.widgets.actions.commands.keyboard-backlight-set.label` | Set keyboard backlight | Установить подсветку клавиатуры | Тобшолуурай гэрэлтүүлгэ табиха |
| `settings.widgets.actions.commands.keyboard-backlight-toggle.description` | Toggle all keyboard backlights on/off | Включить или выключить подсветку всех клавиатур | Тобшолуурай бүхы гэрэлтүүлгые аһааха/унтарааха |
| `settings.widgets.actions.commands.keyboard-backlight-toggle.label` | Toggle keyboard backlight | Переключить подсветку клавиатуры | Тобшолуурай гэрэлтүүлгэ аһааха/унтарааха |
| `settings.widgets.actions.commands.keyboard-backlight-up.description` | Increase all keyboard backlights by 5% | Увеличить яркость всей подсветки клавиатуры на 5% | Тобшолуурай бүхы гэрэлтүүлгые 5%-аар ехэдхэхэ |
| `settings.widgets.actions.commands.keyboard-backlight-up.label` | Increase keyboard backlight | Увеличить подсветку клавиатуры | Тобшолуурай гэрэлтүүлгэ ехэдхэхэ |
| `settings.widgets.actions.commands.keyboard-layout-cycle.description` | Switch to the next keyboard layout | Переключиться на следующую раскладку клавиатуры | Тобшолуурай удаадахи хубаари руу һэлгэхэ |
| `settings.widgets.actions.commands.keyboard-layout-cycle.label` | Cycle keyboard layout | Переключить раскладку клавиатуры | Тобшолуурай хубаари ээлжээгээр һэлгэхэ |
| `settings.widgets.actions.commands.lockscreen-widgets-edit.description` | Open the lockscreen widgets editor | Открыть редактор виджетов экрана блокировки | Түгжэлгын дэлгэсэй виджетнүүдэй редактор нээхэ |
| `settings.widgets.actions.commands.lockscreen-widgets-edit.label` | Edit lockscreen widgets | Редактировать виджеты экрана блокировки | Түгжэлгын дэлгэсэй виджетнүүдые заһаха |
| `settings.widgets.actions.commands.lockscreen-widgets-exit.description` | Close the lockscreen widgets editor | Закрыть редактор виджетов экрана блокировки | Түгжэлгын дэлгэсэй виджетнүүдэй редактор хааха |
| `settings.widgets.actions.commands.lockscreen-widgets-exit.label` | Exit lockscreen widget editor | Выйти из редактора виджетов экрана блокировки | Түгжэлгын дэлгэсэй виджетнүүдэй редакторһоо гараха |
| `settings.widgets.actions.commands.lockscreen-widgets-toggle-edit.description` | Toggle lockscreen widgets edit mode | Переключить режим редактирования виджетов экрана блокировки | Түгжэлгын дэлгэсэй виджетнүүдэй заһалгын гурим аһааха/унтарааха |
| `settings.widgets.actions.commands.lockscreen-widgets-toggle-edit.label` | Toggle lockscreen widget editor | Переключить редактор виджетов экрана блокировки | Түгжэлгын дэлгэсэй виджетнүүдэй редактор аһааха/унтарааха |
| `settings.widgets.actions.commands.log-level-set.description` | Set the console log level | Установить уровень журналирования консоли | Консолиин журналай түбшэн табиха |
| `settings.widgets.actions.commands.log-level-set.label` | Set log level | Установить уровень журнала | Журналай түбшэн табиха |
| `settings.widgets.actions.commands.log-level-status.description` | Print the current console log level | Вывести текущий уровень журналирования консоли | Консолиин мүнөөнэй журналай түбшэн хэблэхэ |
| `settings.widgets.actions.commands.log-level-status.label` | Print log level | Вывести уровень журнала | Журналай түбшэн хэблэхэ |
| `settings.widgets.actions.commands.media.description` | Control active media playback | Управление активным воспроизведением медиа | Идэбхитэй медиа наадуулга удирдаха |
| `settings.widgets.actions.commands.media.label` | Media control | Управление медиа | Медиа удирдалга |
| `settings.widgets.actions.commands.mic-mute.description` | Toggle microphone mute | Переключить заглушение микрофона | Микрофоной абяа аһааха/унтарааха |
| `settings.widgets.actions.commands.mic-mute.label` | Toggle microphone mute | Переключить заглушение микрофона | Микрофоной абяа аһааха/унтарааха |
| `settings.widgets.actions.commands.mic-volume-down.description` | Decrease microphone volume | Уменьшить громкость микрофона | Микрофоной шангадал багадхаха |
| `settings.widgets.actions.commands.mic-volume-down.label` | Decrease microphone volume | Уменьшить громкость микрофона | Микрофоной шангадал багадхаха |
| `settings.widgets.actions.commands.mic-volume-osd.description` | Show the microphone volume OSD without changing volume (defaults to the current volume) | Показать OSD громкости микрофона без изменения громкости (по умолчанию — текущая громкость) | Шангадал хубилгангүйгөөр микрофоной шангадалай OSD харуулха (анханайнь — мүнөөнэй шангадал) |
| `settings.widgets.actions.commands.mic-volume-osd.label` | Show microphone OSD | Показать OSD микрофона | Микрофоной OSD харуулха |
| `settings.widgets.actions.commands.mic-volume-set.description` | Set microphone volume | Установить громкость микрофона | Микрофоной шангадал табиха |
| `settings.widgets.actions.commands.mic-volume-set.label` | Set microphone volume | Установить громкость микрофона | Микрофоной шангадал табиха |
| `settings.widgets.actions.commands.mic-volume-up.description` | Increase microphone volume | Увеличить громкость микрофона | Микрофоной шангадал ехэдхэхэ |
| `settings.widgets.actions.commands.mic-volume-up.label` | Increase microphone volume | Увеличить громкость микрофона | Микрофоной шангадал ехэдхэхэ |
| `settings.widgets.actions.commands.network-toggle.description` | Disconnect the active network, or reconnect when nothing is connected | Отключить активную сеть или переподключиться, если ничего не подключено | Идэбхитэй һүлжээнһээ һалгаха, али юуншье холбоогүй һаа дахин холбохо |
| `settings.widgets.actions.commands.network-toggle.label` | Toggle network connection | Переключить сетевое подключение | Һүлжээнэй холболго аһааха/унтарааха |
| `settings.widgets.actions.commands.nightlight-disable.description` | Disable night light schedule | Отключить расписание ночного света | Һүниин гэрэлэй хуури унтарааха |
| `settings.widgets.actions.commands.nightlight-disable.label` | Disable night light | Отключить ночной свет | Һүниин гэрэл унтарааха |
| `settings.widgets.actions.commands.nightlight-enable.description` | Enable night light schedule | Включить расписание ночного света | Һүниин гэрэлэй хуури аһааха |
| `settings.widgets.actions.commands.nightlight-enable.label` | Enable night light | Включить ночной свет | Һүниин гэрэл аһааха |
| `settings.widgets.actions.commands.nightlight-force-toggle.description` | Toggle forced night light mode | Переключить принудительный режим ночного света | Һүниин гэрэлэй албадалгын гурим аһааха/унтарааха |
| `settings.widgets.actions.commands.nightlight-force-toggle.label` | Toggle forced night light | Переключить принудительный ночной свет | Албадалгын һүниин гэрэл аһааха/унтарааха |
| `settings.widgets.actions.commands.nightlight-toggle.description` | Toggle night light schedule | Переключить расписание ночного света | Һүниин гэрэлэй хуури аһааха/унтарааха |
| `settings.widgets.actions.commands.nightlight-toggle.label` | Toggle night light | Переключить ночной свет | Һүниин гэрэл аһааха/унтарааха |
| `settings.widgets.actions.commands.notification-clear-active.description` | Dismiss all currently active notifications | Закрыть все текущие активные уведомления | Мүнөө идэбхитэй бүхы мэдээсэлнүүдые хааха |
| `settings.widgets.actions.commands.notification-clear-active.label` | Dismiss active notifications | Закрыть активные уведомления | Идэбхитэй мэдээсэлнүүдые хааха |
| `settings.widgets.actions.commands.notification-clear-history.description` | Clear notification history | Очистить историю уведомлений | Мэдээсэлэй түүхэ сэбэрлэхэ |
| `settings.widgets.actions.commands.notification-clear-history.label` | Clear notification history | Очистить историю уведомлений | Мэдээсэлэй түүхэ сэбэрлэхэ |
| `settings.widgets.actions.commands.notification-dnd-set.description` | Set notification Do Not Disturb state | Установить состояние режима «Не беспокоить» | Мэдээсэлнүүдэй «Бү һаад хэ» байдал табиха |
| `settings.widgets.actions.commands.notification-dnd-set.label` | Set Do Not Disturb | Установить «Не беспокоить» | «Бү һаад хэ» табиха |
| `settings.widgets.actions.commands.notification-dnd-status.description` | Print notification Do Not Disturb state | Вывести состояние режима «Не беспокоить» | Мэдээсэлнүүдэй «Бү һаад хэ» байдал хэблэхэ |
| `settings.widgets.actions.commands.notification-dnd-status.label` | Do Not Disturb status | Статус «Не беспокоить» | «Бү һаад хэ» байдал |
| `settings.widgets.actions.commands.notification-dnd-toggle.description` | Toggle notification Do Not Disturb state | Переключить режим «Не беспокоить» | Мэдээсэлнүүдэй «Бү һаад хэ» байдал аһааха/унтарааха |
| `settings.widgets.actions.commands.notification-dnd-toggle.label` | Toggle Do Not Disturb | Переключить «Не беспокоить» | «Бү һаад хэ» аһааха/унтарааха |
| `settings.widgets.actions.commands.notification-invoke-latest.description` | Invoke the default action of the most recent active notification | Выполнить действие по умолчанию для последнего активного уведомления | Эгээл һүүлшын идэбхитэй мэдээсэлэй анханай үйлэдэл дуудаха |
| `settings.widgets.actions.commands.notification-invoke-latest.label` | Invoke latest notification action | Выполнить действие последнего уведомления | Һүүлшын мэдээсэлэй үйлэдэл дуудаха |
| `settings.widgets.actions.commands.notification-show.description` | Show an internal Noctalia notification | Показать внутреннее уведомление Noctalia | Noctalia-гай дотоодо мэдээсэл харуулха |
| `settings.widgets.actions.commands.notification-show.label` | Show a notification | Показать уведомление | Мэдээсэл харуулха |
| `settings.widgets.actions.commands.osd-disable.description` | Disable OSD popups | Отключить всплывающие окна OSD | OSD сонхонуудые унтарааха |
| `settings.widgets.actions.commands.osd-disable.label` | Disable OSD | Отключить OSD | OSD унтарааха |
| `settings.widgets.actions.commands.osd-enable.description` | Enable OSD popups | Включить всплывающие окна OSD | OSD сонхонуудые аһааха |
| `settings.widgets.actions.commands.osd-enable.label` | Enable OSD | Включить OSD | OSD аһааха |
| `settings.widgets.actions.commands.osd-show.description` | Show a custom OSD popup | Показать пользовательское OSD-уведомление | Өөрын OSD сонхо харуулха |
| `settings.widgets.actions.commands.osd-show.label` | Show custom OSD | Показывать пользовательские OSD-уведомления | Өөрын OSD харуулха |
| `settings.widgets.actions.commands.osd-toggle.description` | Toggle OSD popups | Переключить всплывающие окна OSD | OSD сонхонуудые аһааха/унтарааха |
| `settings.widgets.actions.commands.osd-toggle.label` | Toggle OSD | Переключить OSD | OSD аһааха/унтарааха |
| `settings.widgets.actions.commands.panel-close.description` | Close the active panel, or close the named panel if it is active | Закрыть активную панель или указанную панель, если она активна | Идэбхитэй самбарые хааха, али нэрлэгдэһэн самбар идэбхитэй һаа тэрэниие хааха |
| `settings.widgets.actions.commands.panel-close.label` | Close panel | Закрыть панель | Самбар хааха |
| `settings.widgets.actions.commands.panel-open.description` | Open a panel by id, optionally with context (e.g. launcher /emo, control-center audio) | Открыть панель по ID, при желании с контекстом (например, launcher /emo, control-center audio) | Самбарые id-гаарнь нээхэ, хүсэбэл контексттэй (жэшээлбэл, launcher /emo, control-center audio) |
| `settings.widgets.actions.commands.panel-open.label` | Open panel | Открыть панель | Самбар нээхэ |
| `settings.widgets.actions.commands.panel-toggle.description` | Toggle a panel by id, optionally with context (e.g. launcher /emo, control-center audio) | Переключить панель по ID, при желании с контекстом (например, launcher /emo, control-center audio) | Самбарые id-гаарнь аһааха/хааха, хүсэбэл контексттэй (жэшээлбэл, launcher /emo, control-center audio) |
| `settings.widgets.actions.commands.panel-toggle.label` | Toggle panel | Переключить панель | Самбар аһааха/хааха |
| `settings.widgets.actions.commands.plugin.description` | Dispatch an event to a plugin entry | Отправить событие записи плагина | Плагинай бэшэлгэдэ үйлэ ябадал эльгээхэ |
| `settings.widgets.actions.commands.plugin.label` | Send plugin event | Отправить событие плагину | Плагинда үйлэ ябадал эльгээхэ |
| `settings.widgets.actions.commands.plugins.description` | Manage plugins and sources (list/enable/disable/update, source list/add/remove) | Управление плагинами и источниками (список/включение/отключение/обновление; источники: список/добавить/удалить) | Плагинууд ба эхи үүсэбэринүүдые удирдаха (list/enable/disable/update, source list/add/remove) |
| `settings.widgets.actions.commands.plugins.label` | Manage plugins | Управление плагинами | Плагинуудые удирдаха |
| `settings.widgets.actions.commands.power-cycle.description` | Step through UPower's ordered profile list, forward by default (wraps) | Перебирать упорядоченный список профилей UPower, по умолчанию вперёд (циклически) | UPower-ой дараалагдаһан профилиин жагсаалтаар шэлжэхэ, анханайнь урагшаа (эхиндээ бусана) |
| `settings.widgets.actions.commands.power-cycle.label` | Cycle power profile | Переключить профиль питания | Тэжээлгын профиль ээлжээгээр һэлгэхэ |
| `settings.widgets.actions.commands.power-set.description` | Set the UPower power profile (e.g. performance, balanced, power-saver) | Установить профиль питания UPower (например, performance, balanced, power-saver) | UPower тэжээлгын профиль табиха (жэшээлбэл, performance, balanced, power-saver) |
| `settings.widgets.actions.commands.power-set.label` | Set power profile | Установить профиль питания | Тэжээлгын профиль табиха |
| `settings.widgets.actions.commands.screenshot-annotate.description` | Freeze the screen and annotate it, then copy or save | Заморозить экран и аннотировать его, затем скопировать или сохранить | Дэлгэсые хүлдөөжэ тэмдэглээд, хуулбарилха али хадгалха |
| `settings.widgets.actions.commands.screenshot-annotate.label` | Annotate screenshot | Аннотировать снимок экрана | Дэлгэсэй зураг тэмдэглэхэ |
| `settings.widgets.actions.commands.screenshot-fullscreen.description` | Capture the focused monitor by default, pick interactively with pick, or all outputs with all | По умолчанию захватывает монитор в фокусе; pick — интерактивный выбор монитора, all — все мониторы | Анханайнь анхаралай түбтэ байһан мониторые абаха, pick-ээр харилсан шэлэхэ, али all-аар бүхы гаргалтануудые абаха |
| `settings.widgets.actions.commands.screenshot-fullscreen.label` | Fullscreen screenshot | Снимок всего экрана | Бүтэн дэлгэсэй зураг |
| `settings.widgets.actions.commands.screenshot-region.description` | Start an interactive region screenshot | Начать интерактивный снимок области | Хэһэгэй дэлгэсэй зураг харилсан эхилүүлхэ |
| `settings.widgets.actions.commands.screenshot-region.label` | Region screenshot | Снимок области | Хэһэгэй зураг |
| `settings.widgets.actions.commands.screenshot-window.description` | Capture the focused window | Захватить активное окно | Анхаралай түбтэ байһан сонхые абаха |
| `settings.widgets.actions.commands.screenshot-window.label` | Window screenshot | Снимок окна | Сонхын зураг |
| `settings.widgets.actions.commands.session.description` | Run a built-in session action | Выполнить встроенное действие сеанса | Суурилагдаһан сеансай үйлэдэл гүйсэдхэхэ |
| `settings.widgets.actions.commands.session.label` | Session action | Действие сеанса | Сеансай үйлэдэл |
| `settings.widgets.actions.commands.settings-close.description` | Close the settings window | Закрыть окно настроек | Тохиргоонуудай сонхо хааха |
| `settings.widgets.actions.commands.settings-close.label` | Close settings | Закрыть настройки | Тохиргоо хааха |
| `settings.widgets.actions.commands.settings-open.description` | Open the settings window, or focus it if already open, optionally at a specific section | Открыть окно настроек или перевести на него фокус, если оно уже открыто; при желании — на определённом разделе | Тохиргоонуудай сонхо нээхэ, али нээлтэй һаа анхаралай түбтэ оруулха, хүсэбэл тодорхой хэһэгтэ |
| `settings.widgets.actions.commands.settings-open.label` | Open settings | Открыть настройки | Тохиргоо нээхэ |
| `settings.widgets.actions.commands.settings-open-plugin.description` | Open the settings window at a plugin's settings (e.g. noctalia/notes) | Открыть окно настроек на настройках плагина (например, noctalia/notes) | Тохиргоонуудай сонхые плагинай тохиргоонуудта нээхэ (жэшээлбэл, noctalia/notes) |
| `settings.widgets.actions.commands.settings-open-plugin.label` | Open plugin settings | Открыть настройки плагина | Плагинай тохиргоо нээхэ |
| `settings.widgets.actions.commands.settings-open-widget.description` | Open the settings window at a bar widget; from a widget gesture, targets that widget | Открыть окно настроек на виджете панели; при вызове из жеста виджета открывает настройки этого виджета | Тохиргоонуудай сонхые самбарай виджетдэ нээхэ; виджедэй дохёоһоо гүйсэдхэхэдэ тэрэ виджедые зорилго болгоно |
| `settings.widgets.actions.commands.settings-open-widget.label` | Open widget settings | Открыть настройки виджета | Виджедэй тохиргоо нээхэ |
| `settings.widgets.actions.commands.settings-toggle.description` | Toggle the settings window, optionally at a specific section | Переключить окно настроек, при желании — на определённом разделе | Тохиргоонуудай сонхо аһааха/хааха, хүсэбэл тодорхой хэһэгтэ |
| `settings.widgets.actions.commands.settings-toggle.label` | Toggle settings | Переключить настройки | Тохиргоо аһааха/хааха |
| `settings.widgets.actions.commands.status.description` | Print current state as JSON | Вывести текущее состояние в формате JSON | Мүнөөнэй байдал JSON болгон хэблэхэ |
| `settings.widgets.actions.commands.status.label` | Print status | Вывести статус | Байдал хэблэхэ |
| `settings.widgets.actions.commands.taskbar-cycle.description` | Step to the adjacent task or workspace group in the invoking taskbar | Перейти к соседней задаче или группе рабочего пространства в вызывающей панели задач | Дуудаһан даалгабари самбар соо хажуудахи даалгабари али ажалта дайдын бүлэг руу шэлжэхэ |
| `settings.widgets.actions.commands.taskbar-cycle.label` | Cycle taskbar | Переключить панель задач | Даалгабари самбараар шэлжэхэ |
| `settings.widgets.actions.commands.templates-apply.description` | Apply configured theme templates for the current palette | Применить настроенные шаблоны тем для текущей палитры | Мүнөөнэй палитрада тохируулагдаһан темын загбарнуудые хэрэглэхэ |
| `settings.widgets.actions.commands.templates-apply.label` | Apply theme templates | Применить шаблоны тем | Темын загбарнуудые хэрэглэхэ |
| `settings.widgets.actions.commands.theme-mode-get.description` | Print the current resolved theme mode | Вывести текущий применяемый режим темы | Мүнөөнэй темын гурим хэблэхэ |
| `settings.widgets.actions.commands.theme-mode-get.label` | Get theme mode | Получить режим темы | Темын гурим абаха |
| `settings.widgets.actions.commands.theme-mode-set.description` | Set theme mode and persist to settings.toml | Установить режим темы с сохранением в settings.toml | Темын гурим табижа, settings.toml-да хадгалха |
| `settings.widgets.actions.commands.theme-mode-set.label` | Set theme mode | Установить режим темы | Темын гурим табиха |
| `settings.widgets.actions.commands.theme-mode-toggle.description` | Toggle theme mode between dark and light | Переключать режим темы между тёмным и светлым | Темын гуримые харанхы ба гэгээн хоорондо һэлгэхэ |
| `settings.widgets.actions.commands.theme-mode-toggle.label` | Toggle theme mode | Переключить режим темы | Темын гурим һэлгэхэ |
| `settings.widgets.actions.commands.volume-down.description` | Decrease speaker volume | Уменьшить громкость динамиков | Шанга дуугарагшын шангадал багадхаха |
| `settings.widgets.actions.commands.volume-down.label` | Decrease volume | Уменьшить громкость | Шангадал багадхаха |
| `settings.widgets.actions.commands.volume-mute.description` | Toggle speaker mute | Переключить заглушение динамиков | Шанга дуугарагшын абяа аһааха/унтарааха |
| `settings.widgets.actions.commands.volume-mute.label` | Toggle mute | Переключить заглушение | Абяа аһааха/унтарааха |
| `settings.widgets.actions.commands.volume-osd.description` | Show the volume OSD without changing volume (defaults to the current volume) | Показать OSD громкости без изменения громкости (по умолчанию — текущая громкость) | Шангадал хубилгангүйгөөр шангадалай OSD харуулха (анханайнь — мүнөөнэй шангадал) |
| `settings.widgets.actions.commands.volume-osd.label` | Show volume OSD | Показать OSD громкости | Шангадалай OSD харуулха |
| `settings.widgets.actions.commands.volume-set.description` | Set speaker volume | Установить громкость динамиков | Шанга дуугарагшын шангадал табиха |
| `settings.widgets.actions.commands.volume-set.label` | Set volume | Установить громкость | Шангадал табиха |
| `settings.widgets.actions.commands.volume-up.description` | Increase speaker volume | Увеличить громкость динамиков | Шанга дуугарагшын шангадал ехэдхэхэ |
| `settings.widgets.actions.commands.volume-up.label` | Increase volume | Увеличить громкость | Шангадал ехэдхэхэ |
| `settings.widgets.actions.commands.wallpaper-get.description` | Print default wallpaper path, or effective path for an output | Вывести путь к обоям по умолчанию или фактический путь для монитора | Анханай дэбисхэр зурагай зам, али гаргалтын хүсэтэй зам хэблэхэ |
| `settings.widgets.actions.commands.wallpaper-get.label` | Get wallpaper | Получить обои | Дэбисхэр зураг абаха |
| `settings.widgets.actions.commands.wallpaper-next.description` | Switch to the next wallpaper immediately | Немедленно переключиться на следующие обои | Удаадахи дэбисхэр зураг руу тэрэ дороо һэлгэхэ |
| `settings.widgets.actions.commands.wallpaper-next.label` | Next wallpaper | Следующие обои | Удаадахи дэбисхэр зураг |
| `settings.widgets.actions.commands.wallpaper-previous.description` | Switch to the previous wallpaper immediately | Немедленно переключиться на предыдущие обои | Урдахи дэбисхэр зураг руу тэрэ дороо һэлгэхэ |
| `settings.widgets.actions.commands.wallpaper-previous.label` | Previous wallpaper | Предыдущие обои | Урдахи дэбисхэр зураг |
| `settings.widgets.actions.commands.wallpaper-random.description` | Switch to a random wallpaper immediately | Немедленно переключиться на случайные обои | Дуратай дэбисхэр зураг руу тэрэ дороо һэлгэхэ |
| `settings.widgets.actions.commands.wallpaper-random.label` | Random wallpaper | Случайные обои | Дуратай дэбисхэр зураг |
| `settings.widgets.actions.commands.wallpaper-set.description` | Set wallpaper for all or a specific output (persisted) | Установить обои для всех или конкретного монитора (сохраняется) | Бүхы али тодорхой гаргалтада дэбисхэр зураг табиха (хадгалагдана) |
| `settings.widgets.actions.commands.wallpaper-set.label` | Set wallpaper | Установить обои | Дэбисхэр зураг табиха |
| `settings.widgets.actions.commands.wifi-disable.description` | Disable Wi-Fi | Отключить Wi-Fi | Wi-Fi унтарааха |
| `settings.widgets.actions.commands.wifi-disable.label` | Disable Wi-Fi | Отключить Wi-Fi | Wi-Fi унтарааха |
| `settings.widgets.actions.commands.wifi-enable.description` | Enable Wi-Fi | Включить Wi-Fi | Wi-Fi аһааха |
| `settings.widgets.actions.commands.wifi-enable.label` | Enable Wi-Fi | Включить Wi-Fi | Wi-Fi аһааха |
| `settings.widgets.actions.commands.wifi-status.description` | Print Wi-Fi state | Вывести состояние Wi-Fi | Wi-Fi байдал хэблэхэ |
| `settings.widgets.actions.commands.wifi-status.label` | Wi-Fi status | Статус Wi-Fi | Wi-Fi байдал |
| `settings.widgets.actions.commands.wifi-toggle.description` | Toggle Wi-Fi | Переключить Wi-Fi | Wi-Fi аһааха/унтарааха |
| `settings.widgets.actions.commands.wifi-toggle.label` | Toggle Wi-Fi | Переключить Wi-Fi | Wi-Fi аһааха/унтарааха |
| `settings.widgets.actions.commands.window-switcher.description` | Open or close the window switcher overlay | Открыть или закрыть оверлей переключения окон | Сонхо һэлгэгшын бүрхэбшэ нээхэ али хааха |
| `settings.widgets.actions.commands.window-switcher.label` | Window switcher | Переключение окон | Сонхо һэлгэгшэ |
| `settings.widgets.actions.commands.workspace-alert-add.description` | Add a workspace alert (by number, name, or id) | Добавить оповещение рабочего пространства (по номеру, имени или ID) | Ажалта дайдын һэргылэлгэ нэмэхэ (дугаараар, нэрээр, али id-гаар) |
| `settings.widgets.actions.commands.workspace-alert-add.label` | Add workspace alert | Добавить оповещение рабочего пространства | Ажалта дайдын һэргылэлгэ нэмэхэ |
| `settings.widgets.actions.commands.workspace-alert-add-window.description` | Add a workspace alert for a window | Добавить оповещение рабочего пространства для окна | Сонхын ажалта дайдын һэргылэлгэ нэмэхэ |
| `settings.widgets.actions.commands.workspace-alert-add-window.label` | Add window workspace alert | Добавить оповещение для окна | Сонхын ажалта дайдын һэргылэлгэ нэмэхэ |
| `settings.widgets.actions.commands.workspace-alert-clear.description` | Clear a workspace alert | Снять оповещение рабочего пространства | Ажалта дайдын һэргылэлгэ сэбэрлэхэ |
| `settings.widgets.actions.commands.workspace-alert-clear.label` | Clear workspace alert | Снять оповещение рабочего пространства | Ажалта дайдын һэргылэлгэ сэбэрлэхэ |
| `settings.widgets.actions.commands.workspace-alert-clear-all.description` | Clear all workspace alerts | Снять все оповещения рабочих пространств | Ажалта дайдануудай бүхы һэргылэлгэнүүдые сэбэрлэхэ |
| `settings.widgets.actions.commands.workspace-alert-clear-all.label` | Clear all workspace alerts | Снять все оповещения рабочих пространств | Ажалта дайдануудай бүхы һэргылэлгэнүүдые сэбэрлэхэ |
| `settings.widgets.actions.commands.workspace-alert-status.description` | Print workspace alerts | Вывести оповещения рабочих пространств | Ажалта дайдануудай һэргылэлгэнүүдые хэблэхэ |
| `settings.widgets.actions.commands.workspace-alert-status.label` | Workspace alert status | Статус оповещений рабочих пространств | Ажалта дайдын һэргылэлгын байдал |
| `settings.widgets.actions.commands.workspace-switch.description` | Switch to the adjacent workspace on the target monitor (stops at both ends) | Переключиться на соседнее рабочее пространство на целевом мониторе (останавливается на краях) | Зорилгото монитор дээрэ хажуудахи ажалта дайда руу һэлгэхэ (хоёр захада зогсоно) |
| `settings.widgets.actions.commands.workspace-switch.label` | Switch workspace | Переключить рабочее пространство | Ажалта дайда һэлгэхэ |
| `settings.widgets.actions.run-command` | Run a command… | Выполнить команду… | Команда гүйсэдхэхэ… |
| `settings.widgets.actions.unset` | Not set | Не задано | Табигдаагүй |

## `settings.widgets.gestures`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.widgets.gestures.back` | Back Button | Кнопка «Назад» | «Һөөргөө» тобшо |
| `settings.widgets.gestures.forward` | Forward Button | Кнопка «Вперёд» | «Урагшаа» тобшо |
| `settings.widgets.gestures.left` | Left Click | Левый клик | Зүүн тобшо дараха |
| `settings.widgets.gestures.middle` | Middle Click | Средний клик | Дунда тобшо дараха |
| `settings.widgets.gestures.right` | Right Click | Правый клик | Баруун тобшо дараха |
| `settings.widgets.gestures.scroll-down` | Scroll Down | Прокрутка вниз | Доошоо эрьюулхэ |
| `settings.widgets.gestures.scroll-left` | Scroll Left | Прокрутка влево | Зүүн тээшэ эрьюулхэ |
| `settings.widgets.gestures.scroll-right` | Scroll Right | Прокрутка вправо | Баруун тээшэ эрьюулхэ |
| `settings.widgets.gestures.scroll-up` | Scroll Up | Прокрутка вверх | Дээшээ эрьюулхэ |

## `settings.widgets.instances`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.widgets.instances.input-volume` | Input Volume | Входная громкость | Оруулгын шангадал |
| `settings.widgets.instances.network-rx` | Network RX | Сеть RX | Һүлжээн RX |
| `settings.widgets.instances.network-tx` | Network TX | Сеть TX | Һүлжээн TX |
| `settings.widgets.instances.output-volume` | Output Volume | Громкость выхода | Гаргалтын шангадал |

## `settings.widgets.map-placeholders`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.widgets.map-placeholders.effects-profile-name` | Profile name | Имя профиля | Профилиин нэрэ |
| `settings.widgets.map-placeholders.glyph-name` | Glyph name | Имя глифа | Глифэй нэрэ |
| `settings.widgets.map-placeholders.key` | Key | Ключ | Түлхюур |
| `settings.widgets.map-placeholders.layout-name` | Layout name | Имя раскладки | Хубаариин нэрэ |
| `settings.widgets.map-placeholders.value` | Value | Значение | Ута |

## `settings.widgets.options`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.widgets.options.after` | After | После | Һүүлдэ |
| `settings.widgets.options.always` | Always | Всегда | Хододоо |
| `settings.widgets.options.before` | Before | До | Урда |
| `settings.widgets.options.both` | Both | Оба | Хоёулаа |
| `settings.widgets.options.count` | Count | Счётчик | Тоо |
| `settings.widgets.options.cpu-temp` | CPU Temperature | Температура ЦП | Процессорой температура |
| `settings.widgets.options.dots` | Dots | Точки | Сэгүүд |
| `settings.widgets.options.focus-hint` | Focus Hint | Активный | Анхаралай заабари |
| `settings.widgets.options.gpu-temp` | GPU Temperature | Температура GPU | GPU температура |
| `settings.widgets.options.graphic` | Graphic | Графический | График |
| `settings.widgets.options.hidden` | Hidden | Скрыто | Нюугдаһан |
| `settings.widgets.options.icon-and-text` | Icon and Text | Значок и текст | Тэмдэг ба текст |
| `settings.widgets.options.icon-only` | Icon Only | Только значок | Зүгөөр тэмдэг |
| `settings.widgets.options.icons` | Icons | Иконки | Тэмдэгүүд |
| `settings.widgets.options.id` | ID | ID | ID |
| `settings.widgets.options.instance` | Per Placement | Для размещения | Байрлал бүридэ |
| `settings.widgets.options.minimal` | Minimal | Минимальный | Хамагай бага |
| `settings.widgets.options.net-rx` | Network RX | Сеть RX | Һүлжээн RX |
| `settings.widgets.options.net-tx` | Network TX | Сеть TX | Һүлжээн TX |
| `settings.widgets.options.on-hover` | On Hover | При наведении | Курсор асарахада |
| `settings.widgets.options.percent` | Percent | Процент | Процент |
| `settings.widgets.options.ram-used` | RAM Used | Использовано RAM | Хэрэглэгдэһэн һанамжа |
| `settings.widgets.options.scroll-gesture` | Once per Gesture | Один на жест | Дохёо бүридэ нэгэ дахин |
| `settings.widgets.options.scroll-steps` | Every Step | Каждый шаг | Алхам бүридэ |
| `settings.widgets.options.shared` | Shared | Общий | Хамта |
| `settings.widgets.options.short` | Short | Короткий | Богони |
| `settings.widgets.options.symbolic` | Symbolic | Символьные | Тэмдэгэй |
| `settings.widgets.options.text` | Text | Текст | Текст |
| `settings.widgets.options.text-only` | Text Only | Только текст | Зүгөөр текст |
| `settings.widgets.options.time` | Time | Время | Саг |
| `settings.widgets.options.workspace-label-corner` | Corner | В углу | Булан |
| `settings.widgets.options.workspace-label-inside` | Inside Pill | Внутри плашки | Таблетка соо |

## `settings.widgets.settings`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.widgets.settings.actions.description` | What each mouse gesture does on this widget; pick a command, run a shell command, or disable it | Что делает каждый жест мыши на этом виджете; выберите команду, укажите shell-команду или отключите действие | Энэ виджет дээрэ хулганын дохёо бүхэн юу хэхэ; команда шэлэгты, shell команда гүйсэдхэгты, али унтарагты |
| `settings.widgets.settings.actions.label` | Gesture Actions | Действия жестов | Дохёонуудай үйлэдэлнүүд |
| `settings.widgets.settings.active-color.description` | Color used for active privacy indicators; fixed hex colors are also supported | Цвет активных индикаторов конфиденциальности; также поддерживаются фиксированные HEX-цвета | Идэбхитэй нюуса байдалай тэмдэгүүдэй үнгэ; тогтомол hex үнгэнүүд мүн дэмжэгдэнэ |
| `settings.widgets.settings.active-color.label` | Active Color | Цвет в активности | Идэбхитэй үнгэ |
| `settings.widgets.settings.active-indicator-color.description` | Color of the indicator below the active window icon | Цвет индикатора под значком активного окна | Идэбхитэй сонхын тэмдэгэй доро байһан заагшын үнгэ |
| `settings.widgets.settings.active-indicator-color.label` | Active Indicator Color | Цвет индикатора активного окна | Идэбхитэй заагшын үнгэ |
| `settings.widgets.settings.active-opacity.description` | Opacity of the icon for the active (focused) window | Непрозрачность значка активного окна (в фокусе) | Идэбхитэй (анхаралай түбтэ байһан) сонхын тэмдэгэй тунгалаг |
| `settings.widgets.settings.active-opacity.label` | Active Icon Opacity | Непрозрачность активного значка | Идэбхитэй тэмдэгэй тунгалаг |
| `settings.widgets.settings.active-pill-size.description` | Minimum active workspace pill length along the bar, as a multiple of pill thickness | Минимальная длина плашки активного рабочего пространства вдоль панели, кратная толщине плашки | Идэбхитэй ажалта дайдын таблеткын самбар дагуу доодо урта, таблеткын зузаанай дахилтаар |
| `settings.widgets.settings.active-pill-size.label` | Active Pill Size | Размер активной плашки | Идэбхитэй таблеткын хэмжээ |
| `settings.widgets.settings.active-pill-size.workspaces-description` | Minimum active workspace pill length along the bar, as a multiple of pill thickness; labels may expand beyond this | Минимальная длина плашки активного рабочего пространства вдоль панели, кратная толщине плашки; метки могут выходить за этот предел | Идэбхитэй ажалта дайдын таблеткын самбар дагуу доодо урта, таблеткын зузаанай дахилтаар; бэшэгүүд үүнһээ уртаар болохо |
| `settings.widgets.settings.album-art-only.description` | Show only the album artwork without the track title | Показывать только обложку альбома без названия трека | Трегэй нэрэгүйгөөр зүгөөр альбомой зураг харуулха |
| `settings.widgets.settings.album-art-only.label` | Album Art Only | Только обложка альбома | Зүгөөр альбомой зураг |
| `settings.widgets.settings.anchor.description` | Pin this widget as the center alignment anchor | Закрепить этот виджет как якорь выравнивания по центру | Энэ виджедые голдохи тэгшэлгын тулгуур болгон тогтоохо |
| `settings.widgets.settings.anchor.label` | Anchor | Якорь | Тулгуур |
| `settings.widgets.settings.art-size.description` | Media artwork size in pixels | Размер медиа-изображения в пикселях | Медиа зурагай хэмжээ, пикселээр |
| `settings.widgets.settings.art-size.label` | Art Size | Размер обложки | Зурагай хэмжээ |
| `settings.widgets.settings.artist-first.description` | Show the artist before the track title (Artist - Title) | Показывать исполнителя перед названием трека (Исполнитель - Название) | Трегэй нэрэһээ урид дуушаниие харуулха (Дуушан - Нэрэ) |
| `settings.widgets.settings.artist-first.label` | Artist First | Сначала исполнитель | Дуушан түрүүн |
| `settings.widgets.settings.bands.description` | Number of visualizer bands | Количество полос визуализатора | Визуализаторой полосануудай тоо |
| `settings.widgets.settings.cam-filter-regex.description` | Regular expression for camera process names to ignore | Регулярное выражение для игнорируемых имён процессов камеры | Тоогдохогүй камерын процессуудай нэрэнүүдэй регуляр илэрхэйлэл |
| `settings.widgets.settings.cam-filter-regex.label` | Camera Filter Regex | Регулярное выражение фильтра камеры | Камерын шүүлтүүрэй regex |
| `settings.widgets.settings.capsule.description` | Draw a capsule behind this widget | Рисовать капсулу за этим виджетом | Энэ виджедэй саана капсула зураха |
| `settings.widgets.settings.capsule-border.description` | Color role for the capsule outline; fixed hex colors are also supported | Цвет контура капсулы; также поддерживаются фиксированные HEX-цвета | Капсулын хүреэгэй үнгын үүргэ; тогтомол hex үнгэнүүд мүн дэмжэгдэнэ |
| `settings.widgets.settings.capsule-border.label` | Capsule Border | Граница капсулы | Капсулын хүреэ |
| `settings.widgets.settings.capsule-border-width.description` | Thickness of the capsule outline in pixels; only drawn when a capsule border color is set | Толщина контура капсулы в пикселях; рисуется, только если задан цвет границы капсулы | Капсулын хүреэгэй зузаан, пикселээр; капсулын хүреэгэй үнгэ тохируулагдаһан хадаа зурагдаха |
| `settings.widgets.settings.capsule-border-width.label` | Capsule Border Width | Ширина границы капсулы | Капсулын хүреэгэй үргэн |
| `settings.widgets.settings.capsule-fill.description` | Color role for the capsule background; fixed hex colors are also supported | Цвет фона капсулы; также поддерживаются фиксированные HEX-цвета | Капсулын дэбисхэрэй үнгын үүргэ; тогтомол hex үнгэнүүд мүн дэмжэгдэнэ |
| `settings.widgets.settings.capsule-fill.label` | Capsule Fill | Заливка капсулы | Капсулын дүүргэлгэ |
| `settings.widgets.settings.capsule-foreground.description` | Color role for content inside the capsule; fixed hex colors are also supported | Цвет содержимого внутри капсулы; также поддерживаются фиксированные HEX-цвета | Капсула доторхи агуулгын үнгын үүргэ; тогтомол hex үнгэнүүд мүн дэмжэгдэнэ |
| `settings.widgets.settings.capsule-foreground.label` | Capsule Foreground | Передний план капсулы | Капсулын урда үнгэ |
| `settings.widgets.settings.capsule-opacity.description` | Opacity of the capsule background | Непрозрачность фона капсулы | Капсулын дэбисхэрэй тунгалаг |
| `settings.widgets.settings.capsule-opacity.label` | Capsule Opacity | Непрозрачность капсулы | Капсулын тунгалаг |
| `settings.widgets.settings.capsule-padding.description` | Inner padding inside the capsule | Внутренний отступ внутри капсулы | Капсулын дотоодо зай |
| `settings.widgets.settings.capsule-padding.label` | Capsule Padding | Отступ капсулы | Капсулын дотоодо зай |
| `settings.widgets.settings.capsule-radius.description` | Corner radius for this widget capsule; leave blank for automatic pill shape, or set 0 for square corners | Радиус углов этой капсулы виджета; оставьте пустым для автоматической формы плашки или укажите 0 для квадратных углов | Энэ виджедэй капсулын булангай радиус; автоматаар таблетка хэлбэридэ хоосон орхигты, дүрбэлжэн булангуудта 0 табигты |
| `settings.widgets.settings.capsule-radius.label` | Capsule Radius | Радиус капсулы | Капсулын радиус |
| `settings.widgets.settings.capsule-radius.taskbar-description` | Corner radius for the widget capsule, workspace disc indicators, and workspace group capsules; leave blank for automatic pill shape, or set 0 for square corners | Радиус углов для капсулы виджетов, индикаторов рабочих пространств и капсул групп рабочих пространств; оставьте пустым для автоматической формы плашки или укажите 0 для квадратных углов | Виджедэй капсула, ажалта дайдануудай тойрог заагшад ба ажалта дайдануудай бүлэгэй капсулануудай булангай радиус; автоматаар таблетка хэлбэридэ хоосон орхигты, дүрбэлжэн булангуудта 0 табигты |
| `settings.widgets.settings.capsule-radius.workspaces-description` | Corner radius for this widget capsule and workspace pills; leave blank for automatic pill shape, or set 0 for square corners | Радиус углов для этой капсулы виджета и плашек рабочих пространств; оставьте пустым для автоматической формы плашки или укажите 0 для квадратных углов | Энэ виджедэй капсула ба ажалта дайдануудай таблеткануудай булангай радиус; автоматаар таблетка хэлбэридэ хоосон орхигты, дүрбэлжэн булангуудта 0 табигты |
| `settings.widgets.settings.centered.description` | Center visualizer bars instead of aligning them to the edge | Центрировать полосы визуализатора, а не выравнивать их по краю | Визуализаторой полосануудые хизаарта бэшэ, голдо тэгшэлхэ |
| `settings.widgets.settings.change-color-on-hover.description` | Change a workspace's fill and label colors while the pointer hovers over it | Менять цвет заливки и метки рабочего пространства при наведении на него указателя | Курсор дээрээ байхада ажалта дайдын дүүргэлгын ба бэшэгэй үнгэнүүдые хубилгаха |
| `settings.widgets.settings.change-color-on-hover.label` | Change Color on Hover | Менять цвет при наведении | Курсор асарахада үнгэ хубилгаха |
| `settings.widgets.settings.color.description` | Color role for this widget's icon and label; fixed hex colors are also supported | Цвет значка и текста виджета; также поддерживаются фиксированные HEX-цвета | Энэ виджедэй тэмдэгэй ба бэшэгэй үнгын үүргэ; тогтомол hex үнгэнүүд мүн дэмжэгдэнэ |
| `settings.widgets.settings.color-1.description` | First gradient color in the visualizer | Первый градиентный цвет в визуализаторе | Визуализаторой градиентын нэгэдэхи үнгэ |
| `settings.widgets.settings.color-2.description` | Second gradient color in the visualizer | Второй градиентный цвет в визуализаторе | Визуализаторой градиентын хоёрдохи үнгэ |
| `settings.widgets.settings.colorize-icons.description` | Recolor this widget's application icons using the shared App Icon Color from Appearance | Изменять цвета значков приложений этого виджета, используя общий цвет значков приложений из раздела «Внешний вид» | Энэ виджедэй программануудай тэмдэгүүдые Харагдасаһаа хамта «Программын тэмдэгэй үнгөөр» дахин будаха |
| `settings.widgets.settings.colorize-icons.label` | Colorize App Icons | Раскрашивать значки приложений | Программын тэмдэгүүдые будаха |
| `settings.widgets.settings.custom-image.description` | Path to a custom image; leave empty to use the icon glyph | Путь к пользовательскому изображению; оставьте пустым, чтобы использовать глиф значка | Өөрын зурагай зам; тэмдэгэй глиф хэрэглэхын тула хоосон орхигты |
| `settings.widgets.settings.custom-image.dialog-title` | Select Custom Image | Выберите собственное изображение | Өөрын зураг шэлэхэ |
| `settings.widgets.settings.custom-image.label` | Custom Image | Пользовательское изображение | Өөрын зураг |
| `settings.widgets.settings.custom-image-colorize.description` | Tint the custom image with the widget Icon Color setting | Тонировать пользовательское изображение цветом из настроек виджета | Өөрын зурагые виджедэй «Тэмдэгэй үнгэ» тохиргоогоор үнгэлхэ |
| `settings.widgets.settings.custom-image-colorize.label` | Colorize Custom Image | Раскрасить собственное изображение | Өөрын зураг будаха |
| `settings.widgets.settings.custom-label.description` | Custom text shown with this widget; leave empty to hide it | Пользовательский текст, отображаемый в этом виджете; оставьте пустым, чтобы скрыть его. | Энэ виджеттэй хамта харуулагдаха өөрын текст; нюухын тула хоосон орхигты |
| `settings.widgets.settings.custom-label.label` | Custom Label | Пользовательская метка | Өөрын бэшэг |
| `settings.widgets.settings.detached-panel.description` | Open the drawer as a floating panel instead of anchoring it to the bar edge | Открывать как плавающую панель с собственным фоном вместо присоединения к панели | Шургуулгые самбарай хизаарта залгангүй, хүбөөрэ самбар болгон нээхэ |
| `settings.widgets.settings.device.description` | Device to monitor or control | Устройство для мониторинга или управления | Хинаха али удирдаха түхеэрэмжэ |
| `settings.widgets.settings.display.active-window-description` | Icon, title, or both on horizontal bars; vertical bars stay icon-only | Значок, заголовок или оба варианта на горизонтальных панелях; вертикальные панели остаются только со значками | Хэбтээ самбарнууд дээрэ тэмдэг, нэрэ али хоёулаа; босоо самбарнууд дээрэ зүгөөр тэмдэг |
| `settings.widgets.settings.display.description` | Display mode for this widget | Режим отображения этого виджета | Энэ виджедэй харуулгын гурим |
| `settings.widgets.settings.display-mode.description` | Render the battery as a graphical shape, a Tabler icon, or label only | Отображать батарею как графическую форму, глиф Tabler или только текст | Батарейе график хэлбэреэр, Tabler тэмдэгөөр, али зүгөөр бэшэгээр харуулха |
| `settings.widgets.settings.display-mode.label` | Display Mode | Режим отображения | Харуулгын гурим |
| `settings.widgets.settings.drawer.description` | Show a tray button in the bar and open items in a panel | Показывать кнопку трея на панели и открывать элементы в выдвижной панели | Самбар дээрэ трейн тобшо харуулжа, элементнүүдые самбар соо нээхэ |
| `settings.widgets.settings.drawer.label` | Use Drawer Panel | Использовать выдвижную панель | Шургуулгын самбар хэрэглэхэ |
| `settings.widgets.settings.drawer-background-opacity.description` | Background opacity of the detached drawer panel | Непрозрачность фона отдельной панели выдвижного меню | Һалгаһан шургуулгын самбарай дэбисхэрэй тунгалаг |
| `settings.widgets.settings.drawer-background-opacity.label` | Drawer Background Opacity | Непрозрачность фона панели | Шургуулгын дэбисхэрэй тунгалаг |
| `settings.widgets.settings.drawer-columns.description` | Number of tray icons per row in the drawer panel | Количество значков трея в строке выдвижной панели | Шургуулгын самбар соо мүр бүриин трейн тэмдэгүүдэй тоо |
| `settings.widgets.settings.drawer-item-size.description` | Size of tray icons inside the drawer panel in pixels | Размер значков трея внутри выдвижной панели в пикселях | Шургуулгын самбар доторхи трейн тэмдэгүүдэй хэмжээ, пикселээр |
| `settings.widgets.settings.drawer-item-size.label` | Drawer Icon Size | Размер значков выдвижной панели | Шургуулгын тэмдэгэй хэмжээ |
| `settings.widgets.settings.effects-profile-glyphs.description` | Map EasyEffects profile names to icon glyphs | Сопоставление имён профилей EasyEffects с глифами значков | EasyEffects профилиин нэрэнүүдые тэмдэгэй глифүүдтэ тааруулха |
| `settings.widgets.settings.effects-profile-glyphs.label` | Effects Profile Glyphs | Глифы профилей эффектов | Эффектнүүдэй профилиин глифүүд |
| `settings.widgets.settings.empty-color.description` | Color role used for empty workspaces; fixed hex colors are also supported | Цвет пустых рабочих пространств; также поддерживаются фиксированные HEX-цвета | Хоосон ажалта дайдануудта хэрэглэгдэхэ үнгын үүргэ; тогтомол hex үнгэнүүд мүн дэмжэгдэнэ |
| `settings.widgets.settings.empty-color.label` | Empty Color | Цвет пустых | Хоосон үнгэ |
| `settings.widgets.settings.empty-label.description` | Text shown when no window is focused; leave empty to show "No active window" | Текст, отображаемый, когда ни одно окно не находится в фокусе; оставьте пустым, чтобы показывать «Нет активного окна». | Ямаршье сонхо анхаралай түбтэ үгы үедэ харуулагдаха текст; "Идэбхитэй сонхо үгы" харуулхын тула хоосон орхигты |
| `settings.widgets.settings.empty-label.label` | Empty Label | Текст при отсутствии содержимого | Хоосон бэшэг |
| `settings.widgets.settings.enable-scroll.description` | Allow mouse wheel and trackpad scroll actions on this widget | Разрешить прокрутку колесом мыши и на трекпаде для этого виджета | Энэ виджет дээрэ хулганын дугуй ба тачпадай эрьюулгын үйлэдэлнүүдые зүбшөөхэ |
| `settings.widgets.settings.enable-scroll.label` | Enable Scroll | Включить прокрутку | Эрьюулгэ аһааха |
| `settings.widgets.settings.expand.description` | Grow into an equal share of the start or end lane's free space; elsewhere the spacer keeps its length | Растягиваться, занимая равную долю свободного пространства в начальной или конечной части панели. В остальных случаях сохранять исходную длину. | Эхилэлэй али түгэсхэлэй эгнээнэй сүлөө зайн тэгшэ хубида томо болохо; бусад газарта зай тусгаарлагша уртаа хадгална |
| `settings.widgets.settings.focused-color.description` | Color role used for the focused workspace; fixed hex colors are also supported | Цвет активного рабочего пространства; также поддерживаются фиксированные HEX-цвета | Анхаралай түбтэ байһан ажалта дайдада хэрэглэгдэхэ үнгын үүргэ; тогтомол hex үнгэнүүд мүн дэмжэгдэнэ |
| `settings.widgets.settings.focused-color.label` | Focused Color | Цвет активного | Анхаралай түбэй үнгэ |
| `settings.widgets.settings.focused-output-only.description` | Only highlight the active workspace on the focused monitor | Подсвечивать активное рабочее пространство только на мониторе в фокусе | Зүгөөр анхаралай түбтэ байһан монитор дээрэ идэбхитэй ажалта дайдые тодоруулха |
| `settings.widgets.settings.focused-output-only.label` | Highlight Focused Monitor Only | Подсвечивать только монитор в фокусе | Зүгөөр анхаралай түбтэ байһан мониторые тодоруулха |
| `settings.widgets.settings.focused-output-only.taskbar-description` | Only highlight the active workspace on the monitor that has keyboard or pointer focus; active workspaces on other monitors use the occupied color and the inactive capsule style | Подсвечивать только активное рабочее пространство на мониторе с фокусом клавиатуры или указателя; активные рабочие пространства на других мониторах используют цвет занятых и стиль неактивной капсулы | Зүгөөр тобшолуурай али курсорой анхаралтай монитор дээрэ идэбхитэй ажалта дайдые тодоруулха; бусад мониторнууд дээрэхи идэбхитэй ажалта дайданууд эзэлэгдэһэн үнгэ ба идэбхигүй капсулын хэб хэрэглэнэ |
| `settings.widgets.settings.focused-output-only.workspaces-description` | Only highlight the active workspace on the monitor that has keyboard or pointer focus; other monitors show their active workspace as occupied instead | Подсвечивать активное рабочее пространство только на мониторе с фокусом клавиатуры или указателя; на остальных мониторах активное рабочее пространство показывается как занятое | Зүгөөр тобшолуурай али курсорой анхаралтай монитор дээрэ идэбхитэй ажалта дайдые тодоруулха; бусад мониторнууд идэбхитэй ажалта дайдаяа эзэлэгдэһэн болгон харуулна |
| `settings.widgets.settings.font-family.description` | Typeface for this widget; leave empty to inherit the bar font | Шрифт для этого виджета; оставьте пустым чтобы использовать шрифт панели | Энэ виджедэй үзэгэй хэб; самбарай үзэгэй хэб залгамжалхын тула хоосон орхигты |
| `settings.widgets.settings.font-family.label` | Font Family | Семейство шрифтов | Үзэгэй хэб |
| `settings.widgets.settings.font-scale.description` | Scale multiplier for text in this widget, independent of the widget's overall scale | Множитель масштаба текста в этом виджете, независимый от общего масштаба виджета | Энэ виджедэй текстын масштабай коэффициент, виджедэй юрэнхы масштабһаа үл хамааран |
| `settings.widgets.settings.font-scale.label` | Font Scale | Масштаб шрифта | Үзэгэй масштаб |
| `settings.widgets.settings.font-weight.description` | Default inherits the bar font weight | По умолчанию наследует насыщенность шрифта панели | «Анханай» — самбарай үзэгэй зузаан залгамжална |
| `settings.widgets.settings.font-weight.label` | Font Weight | Насыщенность шрифта | Үзэгэй зузаан |
| `settings.widgets.settings.format.description` | Time format string | Строка формата времени | Сагай хэлбэриин мүр |
| `settings.widgets.settings.glyph.description` | Icon glyph name | Имя глифа значка | Тэмдэгэй глифэй нэрэ |
| `settings.widgets.settings.glyph.sysmon-description` | Custom icon glyph; leave empty to use the icon for the selected stat | Пользовательский глиф значка; оставьте пустым, чтобы использовать значок выбранного показателя | Өөрын тэмдэгэй глиф; шэлэгдэһэн статистикын тэмдэг хэрэглэхын тула хоосон орхигты |
| `settings.widgets.settings.glyph.tray-description` | Custom tray glyph; leave empty for a chevron pointing toward the drawer or peek reveal | Пользовательский символ в системном трее; оставьте пустым, чтобы использовать стрелку, указывающую на выдвижную панель или раскрываемое значение | Трейн өөрын глиф; шургуулга али харуулга тээшэ заажа байһан шевронда хоосон орхигты |
| `settings.widgets.settings.glyph.volume-description` | Custom icon glyph; leave empty to use the built-in dynamic icons | Пользовательский глиф значка; оставьте пустым, чтобы использовать встроенные динамические значки | Өөрын тэмдэгэй глиф; суурилагдаһан динамическа тэмдэгүүд хэрэглэхын тула хоосон орхигты |
| `settings.widgets.settings.glyph-position.description` | Place the glyph before or after the value; with Peek on, the value reveals on the other side | Разместить символ перед значением или после него; при включённом режиме Peek значение отображается с противоположной стороны | Глифые утын урда али һүүлдэ табиха; «Харуулга» аһаатай үедэ ута нүгөө талада харагдана |
| `settings.widgets.settings.glyph-position.label` | Glyph Position | Позиция глифа | Глифэй байрлал |
| `settings.widgets.settings.glyph-position.sysmon-description` | Place the glyph or custom image and custom label relative to the value or visualization | Расположение символа или пользовательского изображения и подписи относительно значения или визуализации | Глиф али өөрын зураг ба өөрын бэшэгые утада али визуализацида харисуулан табиха |
| `settings.widgets.settings.group-by-workspace.description` | Group taskbar icons into workspace capsules when compositor data is available | Группировать значки панели задач в капсулы рабочих пространств, когда доступны данные композитора | Композиторой мэдээсэл хүрэмжэтэй үедэ даалгабари самбарай тэмдэгүүдые ажалта дайдануудай капсулануудта бүлэглэхэ |
| `settings.widgets.settings.group-by-workspace.label` | Group by Workspace | Группировать по рабочему пространству | Ажалта дайдаар бүлэглэхэ |
| `settings.widgets.settings.group-single-icon-per-app.description` | When grouping by workspace with icons, collapse multiple windows from the same app into one icon with a count badge | При группировке по рабочему пространству сворачивать несколько окон одного приложения в один значок со счётчиком | Тэмдэгүүдтэй ажалта дайдаар бүлэглэхэдэ нэгэ программын хэдэн сонхые тоотой тэмдэгтэй нэгэ тэмдэг болгохо |
| `settings.widgets.settings.group-single-icon-per-app.label` | Single Icon per App | Один значок для каждого приложения | Программа бүридэ нэгэ тэмдэг |
| `settings.widgets.settings.height.description` | Widget height in pixels | Высота виджета в пикселях | Виджедэй үндэр, пикселээр |
| `settings.widgets.settings.height.label` | Height | Высота | Үндэр |
| `settings.widgets.settings.hidden.description` | Tray item IDs to hide | ID элементов трея, которые нужно скрыть | Нюугдаха трейн элементнүүдэй ID |
| `settings.widgets.settings.hidden.label` | Hidden Items | Скрытые элементы | Нюугдаһан элементнүүд |
| `settings.widgets.settings.hidden-workspaces.description` | Workspace names whose windows are left out of the taskbar unless that workspace is active | Названия рабочих пространств, окна которых скрыты на панели задач, пока соответствующее пространство не активно | Идэбхитэй бэшэ үедэ сонхонуудынь даалгабари самбарта оруулагдахагүй ажалта дайдануудай нэрэнүүд |
| `settings.widgets.settings.hidden-workspaces.label` | Hidden Workspaces | Скрытые рабочие пространства | Нюугдаһан ажалта дайданууд |
| `settings.widgets.settings.hide-album-art.description` | Hide the album artwork | Скрыть обложку альбома | Альбомой зураг нюуха |
| `settings.widgets.settings.hide-album-art.label` | Hide Album Art | Скрыть обложку альбома | Альбомой зураг нюуха |
| `settings.widgets.settings.hide-artist.description` | Hide the artist name and only show the track title | Скрыть имя исполнителя и показывать только название трека | Дуушанай нэрые нюужа, зүгөөр трегэй нэрые харуулха |
| `settings.widgets.settings.hide-artist.label` | Hide Artist | Скрыть исполнителя | Дуушаниие нюуха |
| `settings.widgets.settings.hide-empty-workspaces.description` | When grouping by workspace, omit capsules that have no running windows in the taskbar list. | При группировке по рабочему пространству исключать из списка панели задач капсулы без открытых окон. | Ажалта дайдаар бүлэглэхэдэ даалгабари самбарай жагсаалтада ажаллажа байһан сонхогүй капсулануудые орхихо. |
| `settings.widgets.settings.hide-empty-workspaces.label` | Hide Empty Workspaces | Скрывать пустые рабочие пространства | Хоосон ажалта дайдануудые нюуха |
| `settings.widgets.settings.hide-inactive.description` | Hide inactive privacy icons and hide the widget when nothing is active | Скрывать неактивные значки конфиденциальности и весь виджет, когда ничего не активно | Идэбхигүй нюуса байдалай тэмдэгүүдые нюужа, юуншье идэбхитэй бэшэ үедэ виджедые нюуха |
| `settings.widgets.settings.hide-inactive.label` | Hide Inactive | Скрыть, когда неактивен | Идэбхигүйе нюуха |
| `settings.widgets.settings.hide-label-when-muted.description` | Hide the volume percentage while the device is muted, leaving only the mute icon | Скрывать процент громкости при выключенном звуке, оставляя только значок отключения звука | Түхеэрэмжын абяа унтараатай үедэ шангадалай процентые нюужа, зүгөөр абяа унтараалгын тэмдэг үлөөхэ |
| `settings.widgets.settings.hide-label-when-muted.label` | Hide Label When Muted | Скрывать подпись при выключенном звуке | Абяа унтараатай үедэ бэшэг нюуха |
| `settings.widgets.settings.hide-passive.description` | Hide tray items whose StatusNotifierItem status is Passive | Скрывать элементы трея, у которых статус StatusNotifierItem равен Passive | StatusNotifierItem байдалынь Passive трейн элементнүүдые нюуха |
| `settings.widgets.settings.hide-passive.label` | Hide Passive Items | Скрывать пассивные элементы | Идэбхигүй элементнүүдые нюуха |
| `settings.widgets.settings.hide-when-adapter-off.description` | Hide the Bluetooth widget when adapter is powered off | Скрывать виджет Bluetooth, когда адаптер выключен | Адаптер унтараатай үедэ Bluetooth виджедые нюуха |
| `settings.widgets.settings.hide-when-adapter-off.label` | Hide When Adapter Off | Скрывать при выключенном адаптере | Адаптер унтараатай үедэ нюуха |
| `settings.widgets.settings.hide-when-empty.description` | Hide workspace pills when there are no open windows | Скрывать плашки рабочих пространств, когда нет открытых окон | Нээлтэй сонхо үгы үедэ ажалта дайдануудай таблеткануудые нюуха |
| `settings.widgets.settings.hide-when-empty.label` | Hide When Empty | Скрывать, когда пусто | Хоосон үедэ нюуха |
| `settings.widgets.settings.hide-when-empty.workspaces-description` | Hide workspace pills that have no open windows | Скрывать плашки рабочих пространств без открытых окон | Нээлтэй сонхогүй ажалта дайдануудай таблеткануудые нюуха |
| `settings.widgets.settings.hide-when-full.description` | Hide the battery widget when fully charged | Скрывать виджет батареи при полной зарядке | Бүрин заряд абаһан үедэ батарейн виджедые нюуха |
| `settings.widgets.settings.hide-when-full.label` | Hide When Full | Скрывать при полной зарядке | Дүүрэн үедэ нюуха |
| `settings.widgets.settings.hide-when-idle.description` | Hide the widget while the active MPRIS player is paused or stopped | Скрывать виджет, когда активный MPRIS-плеер приостановлен или остановлен | Идэбхитэй MPRIS плеер зогсоогдоһон али тогтоогдоһон үедэ виджедые нюуха |
| `settings.widgets.settings.hide-when-idle.label` | Hide When Idle | Скрывать при бездействии | Хүдэлгөөнгүй үедэ нюуха |
| `settings.widgets.settings.hide-when-inactive.description` | Hide the microphone widget while no application is capturing audio | Скрывать виджет микрофона, пока ни одно приложение не захватывает звук | Ямаршье программа абяан бэшэжэ байхагүй үедэ микрофоной виджедые нюуха |
| `settings.widgets.settings.hide-when-inactive.label` | Hide When Inactive | Скрывать, когда неактивен | Идэбхигүй үедэ нюуха |
| `settings.widgets.settings.hide-when-no-connected-device.description` | Hide the Bluetooth widget when no device is connected | Скрывать виджет Bluetooth, когда нет подключённых устройств | Ямаршье түхеэрэмжэ холбоогүй үедэ Bluetooth виджедые нюуха |
| `settings.widgets.settings.hide-when-no-connected-device.label` | Hide When No Connected Device | Скрывать, когда нет подключённого устройства | Холбоотой түхеэрэмжэ үгы үедэ нюуха |
| `settings.widgets.settings.hide-when-no-media.description` | Hide the media widget when no MPRIS player is active | Скрывать медиа-виджет, когда нет активного проигрывателя MPRIS | Идэбхитэй MPRIS плеер үгы үедэ медиа виджедые нюуха |
| `settings.widgets.settings.hide-when-no-unread.description` | Hide the notifications widget when there are no unread notifications | Скрывать виджет уведомлений, если нет непрочитанных уведомлений | Уншаагүй мэдээсэл үгы үедэ мэдээсэлнүүдэй виджедые нюуха |
| `settings.widgets.settings.hide-when-no-unread.label` | Hide When No New | Скрывать, когда нет новых | Шэнэ үгы үедэ нюуха |
| `settings.widgets.settings.hide-when-off.description` | Hide the lock key indicator when inactive | Скрывать индикатор lock-клавиши, когда он неактивен | Идэбхигүй үедэ түгжэлгын тобшын заагшые нюуха |
| `settings.widgets.settings.hide-when-off.label` | Hide When Off | Скрывать, когда выключено | Унтараатай үедэ нюуха |
| `settings.widgets.settings.hide-when-plugged.description` | Hide the battery widget while connected to AC power | Скрывать виджет батареи при подключении к сети | Сүлжээндэ залгаатай үедэ батарейн виджедые нюуха |
| `settings.widgets.settings.hide-when-plugged.label` | Hide When Plugged In | Скрывать при подключении | Залгаатай үедэ нюуха |
| `settings.widgets.settings.hide-when-single-layout.description` | Hide the keyboard layout widget unless more than one layout is configured | Скрывать виджет раскладки клавиатуры, если настроена только одна раскладка | Нэгэһээ олон хубаари тохируулагдаагүй һаа тобшолуурай хубаариин виджедые нюуха |
| `settings.widgets.settings.hide-when-single-layout.label` | Hide When Single Layout | Скрывать при одной раскладке | Нэгэ хубааритай үедэ нюуха |
| `settings.widgets.settings.highlight-color.description` | Color reached at or above the critical threshold | Цвет, применяемый на критическом пороге или выше | Шухала хизаарта хүрэхэдэ али дээшээ гарахада хүрэхэ үнгэ |
| `settings.widgets.settings.hot-reload.description` | Reload the scripted widget when its source changes | Перезагружать скриптовый виджет при изменении его исходника | Скриптын виджедэй эхи код хубилхада тэрэниие дахин ашаалха |
| `settings.widgets.settings.hot-reload.label` | Hot Reload | Горячая перезагрузка | Шууд дахин ашаалха |
| `settings.widgets.settings.icon-color.description` | Overrides the widget color for icons only; fixed hex colors are also supported | Переопределяет цвет только для иконок виджетов; также поддерживаются фиксированные HEX цвета | Зүгөөр тэмдэгүүдтэ виджедэй үнгые дарана; тогтомол hex үнгэнүүд мүн дэмжэгдэнэ |
| `settings.widgets.settings.icon-color.label` | Icon Color | Цвет иконки | Тэмдэгэй үнгэ |
| `settings.widgets.settings.icon-override-blacklist.description` | List of tray icons to exclude from icon overrides | Список значков системного трея, для которых не следует применять переопределение значков | Тэмдэг дарахаһаа хасагдаха трейн тэмдэгүүдэй жагсаалта |
| `settings.widgets.settings.icon-override-blacklist.label` | Icon Override Blacklist | Чёрный список значков | Тэмдэг дарахын хара жагсаалта |
| `settings.widgets.settings.icon-scale.description` | Scale of taskbar application icons relative to their default size | Масштаб значков приложений панели задач относительно их размера по умолчанию | Даалгабари самбарай программануудай тэмдэгүүдэй анханай хэмжээндэ харисуулһан масштаб |
| `settings.widgets.settings.icon-scale.label` | Icon Scale | Масштаб значков | Тэмдэгэй масштаб |
| `settings.widgets.settings.icon-size.description` | Icon size in pixels | Размер значка в пикселях | Тэмдэгэй хэмжээ, пикселээр |
| `settings.widgets.settings.icon-size.label` | Icon Size | Размер значка | Тэмдэгэй хэмжээ |
| `settings.widgets.settings.icon-spacing.description` | Spacing between privacy indicator icons in pixels | Расстояние между значками индикаторов конфиденциальности в пикселях | Нюуса байдалай заагшын тэмдэгүүдэй хоорондохи зай, пикселээр |
| `settings.widgets.settings.icon-spacing.label` | Icon Spacing | Расстояние между значками | Тэмдэгүүдэй хоорондохи зай |
| `settings.widgets.settings.icon-type.description` | Select the type of icons to use in the tray | Выберите тип значков для использования в системном трее | Трейдэ хэрэглэгдэхэ тэмдэгүүдэй түхэл шэлэхэ |
| `settings.widgets.settings.icon-type.label` | Icon Type | Тип значков | Тэмдэгэй түхэл |
| `settings.widgets.settings.inactive-color.description` | Color used for inactive privacy indicators; fixed hex colors are also supported | Цвет неактивных индикаторов конфиденциальности; также поддерживаются фиксированные HEX-цвета | Идэбхигүй нюуса байдалай тэмдэгүүдэй үнгэ; тогтомол hex үнгэнүүд мүн дэмжэгдэнэ |
| `settings.widgets.settings.inactive-color.label` | Inactive Color | Цвет вне активности | Идэбхигүй үнгэ |
| `settings.widgets.settings.inactive-opacity.description` | Opacity of icons for inactive (unfocused) windows | Непрозрачность значков неактивных окон (не в фокусе) | Идэбхигүй (анхаралай түбтэ бэшэ) сонхонуудай тэмдэгүүдэй тунгалаг |
| `settings.widgets.settings.inactive-opacity.label` | Inactive Icon Opacity | Непрозрачность неактивного значка | Идэбхигүй тэмдэгэй тунгалаг |
| `settings.widgets.settings.inactive-pill-size.description` | Minimum inactive workspace pill length along the bar, as a multiple of pill thickness | Минимальная длина плашки неактивного рабочего пространства вдоль панели, кратная толщине плашки | Идэбхигүй ажалта дайдын таблеткын самбар дагуу доодо урта, таблеткын зузаанай дахилтаар |
| `settings.widgets.settings.inactive-pill-size.label` | Inactive Pill Size | Размер неактивной плашки | Идэбхигүй таблеткын хэмжээ |
| `settings.widgets.settings.inactive-pill-size.workspaces-description` | Minimum inactive workspace pill length along the bar, as a multiple of pill thickness; labels may expand beyond this | Минимальная длина плашки неактивного рабочего пространства вдоль панели, кратная толщине плашки; метки могут выходить за этот предел | Идэбхигүй ажалта дайдын таблеткын самбар дагуу доодо урта, таблеткын зузаанай дахилтаар; бэшэгүүд үүнһээ уртаар болохо |
| `settings.widgets.settings.interactive.description` | Allow pointer hover, clicks, scrolls, and tooltips for this widget | Разрешите наведение курсора, щелчки, прокрутку и всплывающие подсказки для этого виджета | Энэ виджедтэ курсор асаралга, дарха, эрьюулгэ ба зүбшөөлгэнүүдые зүбшөөхэ |
| `settings.widgets.settings.interactive.label` | Interactive | Интерактивный | Харилсаатай |
| `settings.widgets.settings.interface.description` | Network interface to monitor; leave empty to use the total across physical interfaces | Сетевой интерфейс для мониторинга; оставьте поле пустым, чтобы отображать суммарную статистику по всем физическим интерфейсам | Хинаха һүлжээнэй интерфейс; физическа интерфейснүүдэй нийтэ тоо хэрэглэхын тула хоосон орхигты |
| `settings.widgets.settings.item-spacing.description` | Space between taskbar items when workspace grouping is off | Расстояние между элементами панели задач, когда группировка по рабочим пространствам отключена | Ажалта дайдаар бүлэглэлгэ унтараатай үедэ даалгабари самбарай элементнүүдэй хоорондохи зай |
| `settings.widgets.settings.item-spacing.label` | Item Spacing | Расстояние между элементами | Элементнүүдэй хоорондохи зай |
| `settings.widgets.settings.label.description` | Optional static text shown on this button | Необязательный статический текст, отображаемый на этой кнопке | Энэ тобшо дээрэ харуулагдаха дуратай тогтомол текст |
| `settings.widgets.settings.label-content.description` | What the battery label shows: charge percentage, time remaining, or power draw | Что показывает метка батареи: процент заряда, оставшееся время или потребление энергии | Батарейн бэшэг юу харуулха: заряадай процент, үлэһэн саг, али тэжээлгын хэрэглээн |
| `settings.widgets.settings.label-content.label` | Label Content | Содержимое метки | Бэшэгэй агуулга |
| `settings.widgets.settings.label-min-width.description` | Minimum label width in pixels to prevent resizing | Минимальная ширина метки в пикселях, чтобы избежать изменения размера | Хэмжээ хубилхагүйн тула бэшэгэй доодо үргэн, пикселээр |
| `settings.widgets.settings.label-show-units.description` | Show units like percent / GiB / °C | Показывать единицы измерения, такие как проценты / ГиБ / °C | Процент / GiB / °C гэхэ мэтэ хэмжүүрнүүдые харуулха |
| `settings.widgets.settings.label-show-units.label` | Show Units | Показывать единицы измерения | Хэмжүүрнүүдые харуулха |
| `settings.widgets.settings.label-source.description` | What workspace labels show | Какую метку пространства показывать | Ажалта дайдануудай бэшэгүүд юу харуулха |
| `settings.widgets.settings.label-source.label` | Label Source | Источник метки | Бэшэгэй эхи үүсэбэри |
| `settings.widgets.settings.labels-only-when-occupied.description` | Hide workspace labels on empty, inactive workspaces | Скрывать метки пустых неактивных рабочих пространств | Хоосон, идэбхигүй ажалта дайдануудай бэшэгүүдые нюуха |
| `settings.widgets.settings.labels-only-when-occupied.label` | Labels Only When Occupied | Метки только для занятых | Зүгөөр эзэлэгдэһэн үедэ бэшэгүүд |
| `settings.widgets.settings.labels-only-when-occupied.workspaces-description` | Show workspace ID or name labels on workspaces with open windows and on the active workspace even when it is empty; other empty tags stay unlabeled | Показывать идентификатор или метку на рабочих пространствах с открытыми окнами и на активном пространстве, даже если оно пустое; остальные пустые пространства остаются без меток | Нээлтэй сонхонуудтай ажалта дайданууд дээрэ ба идэбхитэй ажалта дайда хоосоншье һаа, ажалта дайдын ID али нэрэ харуулха; бусад хоосон тэгүүд бэшэггүй үлэнэ |
| `settings.widgets.settings.length.description` | Spacer length in pixels | Длина разделителя в пикселях | Зай тусгаарлагшын урта, пикселээр |
| `settings.widgets.settings.length.label` | Length | Длина | Урта |
| `settings.widgets.settings.match-adjacent-spacing.description` | Widen gaps between inline tray icons to match the visual spacing of neighboring bar widgets (includes capsule padding) | Увеличивать промежутки между встроенными значками трея до визуального интервала соседних виджетов панели (с учётом отступов капсулы) | Самбарай хажуудахи виджетнүүдэй харагдаха зайтай тааруулхын тула трейн тэмдэгүүдэй хоорондохи зайе ехэдхэхэ (капсулын дотоодо зай оролсоно) |
| `settings.widgets.settings.match-adjacent-spacing.label` | Match Adjacent Widget Spacing | Как у соседних виджетов | Хажуудахи виджетнүүдэй зайтай тааруулха |
| `settings.widgets.settings.max-label-chars.description` | Maximum number of characters to show for workspace names | Максимальное количество символов для имён рабочих пространств | Ажалта дайдануудай нэрэнүүдтэ харуулагдаха тэмдэгүүдэй дээдэ тоо |
| `settings.widgets.settings.max-label-chars.label` | Max Label Characters | Максимум символов в метке | Бэшэгэй тэмдэгүүдэй дээдэ тоо |
| `settings.widgets.settings.max-label-chars.workspaces-description` | Maximum characters for non-numeric workspace labels | Максимальное количество символов для меток рабочего пространства | Тоогүй ажалта дайдануудай бэшэгүүдэй тэмдэгүүдэй дээдэ тоо |
| `settings.widgets.settings.max-length.description` | Maximum widget length in pixels | Максимальная длина виджета в пикселях | Виджедэй дээдэ урта, пикселээр |
| `settings.widgets.settings.max-length.label` | Max Length | Максимальная длина | Дээдэ урта |
| `settings.widgets.settings.mic-filter-regex.description` | Regular expression for microphone app names to ignore | Регулярное выражение для игнорируемых имён приложений микрофона | Тоогдохогүй микрофоной программануудай нэрэнүүдэй регуляр илэрхэйлэл |
| `settings.widgets.settings.mic-filter-regex.label` | Microphone Filter Regex | Регулярное выражение фильтра микрофона | Микрофоной шүүлтүүрэй regex |
| `settings.widgets.settings.min-length.description` | Minimum widget length in pixels | Минимальная длина виджета в пикселях | Виджедэй доодо урта, пикселээр |
| `settings.widgets.settings.min-length.label` | Min Length | Минимальная длина | Доодо урта |
| `settings.widgets.settings.minimal.description` | Show workspace ID or name labels only, without animated pills | Показывать только идентификатор или имя рабочего пространства, без анимированных плашек | Анимацитай таблеткануудгүйгөөр зүгөөр ажалта дайдын ID али нэрэ харуулха |
| `settings.widgets.settings.minimal.label` | Minimal Style | Минимальный стиль | Хамагай бага хэб |
| `settings.widgets.settings.minimal.taskbar-description` | Text-only workspace labels without colored disc backgrounds | Только текстовые метки рабочих пространств, без цветных круглых фонов | Үнгэтэй тойрог дэбисхэргүй, зүгөөр текстэй ажалта дайдануудай бэшэгүүд |
| `settings.widgets.settings.mirrored.description` | Mirror the visualizer around its center | Отражать визуализатор относительно центра | Визуализаторые түбөөрнь толилхо |
| `settings.widgets.settings.mute-color.description` | Color role used for the icon and label when muted; fixed hex colors are also supported | Цветовая роль значка и метки при заглушении; также поддерживаются фиксированные HEX-цвета | Абяа унтараатай үедэ тэмдэгэй ба бэшэгэй үнгын үүргэ; тогтомол hex үнгэнүүд мүн дэмжэгдэнэ |
| `settings.widgets.settings.mute-color.label` | Mute Color | Цвет заглушения | Абяа унтараалгын үнгэ |
| `settings.widgets.settings.mute-glyph.description` | Icon glyph used when muted or at 0% volume; leave empty to use the built-in mute icon | Глиф значка при заглушении или нулевой громкости; оставьте пустым, чтобы использовать встроенный значок заглушения | Абяа унтараатай али 0% шангадалтай үедэ хэрэглэгдэхэ тэмдэгэй глиф; суурилагдаһан тэмдэг хэрэглэхын тула хоосон орхигты |
| `settings.widgets.settings.mute-glyph.label` | Mute Glyph | Глиф заглушения | Абяа унтараалгын глиф |
| `settings.widgets.settings.network-speed-compact.description` | Use short unit suffixes such as 1.2M instead of 1.2 MB/s | Использовать короткие суффиксы единиц, например 1.2M вместо 1.2 МБ/с | 1.2 MB/s орондо 1.2M гэхэ мэтэ богони хэмжүүрнүүдые хэрэглэхэ |
| `settings.widgets.settings.network-speed-decimal-places.description` | Number of decimal places shown for compact network speeds, from 0 to 3 | Количество знаков после запятой для компактного отображения скорости сети (от 0 до 3) | Жэгдэ һүлжээнэй хурдануудта харуулагдаха бутархай тоонуудай тоо, 0-һөө 3 хүрэтэр |
| `settings.widgets.settings.network-speed-unit.description` | Unit used for network receive and transmit speeds; Auto switches between B/s, kB/s, MB/s, and GB/s | Единица измерения скорости приёма и передачи по сети; «Авто» переключается между Б/с, кБ/с, МБ/с и ГБ/с | Һүлжээнэй абалгын ба эльгээлгын хурданай хэмжүүр; «Авто» B/s, kB/s, MB/s ба GB/s хоорондо һэлгэнэ |
| `settings.widgets.settings.occupied-color.description` | Color role used for occupied workspaces; fixed hex colors are also supported | Цвет занятых рабочих пространств; также поддерживаются фиксированные HEX-цвета | Эзэлэгдэһэн ажалта дайдануудта хэрэглэгдэхэ үнгын үүргэ; тогтомол hex үнгэнүүд мүн дэмжэгдэнэ |
| `settings.widgets.settings.occupied-color.label` | Occupied Color | Цвет занятых | Эзэлэгдэһэн үнгэ |
| `settings.widgets.settings.only-active-workspace.description` | Hide windows on inactive workspaces | Скрывать окна на неактивных рабочих пространствах | Идэбхигүй ажалта дайдануудай сонхонуудые нюуха |
| `settings.widgets.settings.only-active-workspace.label` | Only Active Workspace | Только активное рабочее пространство | Зүгөөр идэбхитэй ажалта дайда |
| `settings.widgets.settings.path.description` | Path used by disk statistics | Путь, используемый статистикой диска | Дискын статистикада хэрэглэгдэхэ зам |
| `settings.widgets.settings.path.label` | Path | Путь | Зам |
| `settings.widgets.settings.peek.description` | Show only the glyph; the value slides out while the pointer hovers the widget | Показывать только символ; значение выдвигается при наведении указателя на виджет | Зүгөөр глиф харуулха; курсор виджет дээрэ байхада ута гулсажа гарана |
| `settings.widgets.settings.peek.label` | Peek | Предпросмотр | Харуулга |
| `settings.widgets.settings.peek-delay-ms.description` | Hover time in milliseconds before the value starts sliding out; 0 reveals at once | Время в миллисекундах, в течение которого указатель должен находиться над виджетом, прежде чем значение начнёт выдвигаться; 0 — показать сразу | Ута гулсажа гарахаһаа урид курсор барилгын саг, миллисекундээр; 0 — тэрэ дороо харуулна |
| `settings.widgets.settings.peek-delay-ms.label` | Peek Delay | Задержка раскрытия | Харуулгын хүлеэлгэ |
| `settings.widgets.settings.pill-scale.description` | Adjust the scale of workspace pills | Настроить масштаб плашек рабочих пространств | Ажалта дайдануудай таблеткануудай масштаб тааруулха |
| `settings.widgets.settings.pill-scale.label` | Pill Scale | Масштаб плашек | Таблеткын масштаб |
| `settings.widgets.settings.pill-scale.workspaces-description` | Adjust the scale of workspace pills | Настроить масштаб плашек рабочих пространств | Ажалта дайдануудай таблеткануудай масштаб тааруулха |
| `settings.widgets.settings.pinned.description` | Tray item IDs that stay visible in the bar when drawer mode is enabled | ID элементов трея, которые остаются видимыми на панели при включённом режиме выдвижной панели | Шургуулгын гурим аһаатай үедэ самбар дээрэ харагдажа үлэхэ трейн элементнүүдэй ID |
| `settings.widgets.settings.pinned.label` | Pinned Items | Закреплённые элементы | Тогтоогдоһон элементнүүд |
| `settings.widgets.settings.pinned.taskbar-description` | Desktop apps that stay on the taskbar when not running; ignored while Group by Workspace is on | Приложения, которые остаются на панели задач, когда не запущены; игнорируется, если включена группировка по рабочим пространствам | Ажаллажа байхагүй үедэшье даалгабари самбар дээрэ үлэхэ программанууд; «Ажалта дайдаар бүлэглэхэ» аһаатай үедэ тоогдохогүй |
| `settings.widgets.settings.pinned-opacity.description` | Opacity of pinned apps that are not currently running | Непрозрачность закреплённых приложений, которые сейчас не запущены | Мүнөө ажаллажа байхагүй тогтоогдоһон программануудай тунгалаг |
| `settings.widgets.settings.pinned-opacity.label` | Pinned App Opacity | Непрозрачность закреплённых приложений | Тогтоогдоһон программын тунгалаг |
| `settings.widgets.settings.prefer-symbolic-icons.description` | Prefer -symbolic variants from the active icon theme when available, falling back to regular application icons | Использовать варианты значков с суффиксом `-symbolic` из активной темы значков, если они доступны; в противном случае использовать обычные значки приложений. | Хүрэмжэтэй үедэ идэбхитэй тэмдэгэй темэһээ -symbolic хубилбаринуудые түрүүлэн хэрэглэжэ, үгы һаа юрын программын тэмдэгүүдые хэрэглэхэ |
| `settings.widgets.settings.prefer-symbolic-icons.label` | Prefer Symbolic Icons | Предпочитать символьные значки | Тэмдэгэй хэбэй тэмдэгүүдые түрүүлхэ |
| `settings.widgets.settings.reversed.description` | Reverse the low-to-high frequency order of the bars | Расположить полосы в обратном порядке: от высоких частот к низким | Полосануудай бага дабтамжаһаа үндэр дабтамжа хүрэтэр дараалал урбуулха |
| `settings.widgets.settings.rotate-album-art.description` | Rotate the album artwork while media is playing | Вращать обложку альбома во время воспроизведения | Медиа наадажа байхада альбомой зурагые эрьюулхэ |
| `settings.widgets.settings.rotate-album-art.label` | Rotate Album Art | Вращать обложку альбома | Альбомой зураг эрьюулхэ |
| `settings.widgets.settings.scale.description` | Scale this widget relative to the bar content scale | Масштаб этого виджета относительно масштаба содержимого панели | Энэ виджедые самбарай агуулгын масштабтай харисуулан масштаблаха |
| `settings.widgets.settings.scope.description` | Run one script runtime per live widget placement, or share one runtime across bars with the same widget ID | Запускать отдельную среду выполнения скрипта для каждого активного виджета или использовать общую среду для всех панелей с одинаковым ID виджета | Виджедэй амиды байрлал бүридэ нэгэ скриптын орширол эхилүүлхэ, али нэгэ виджедэй ID-тай самбарнуудта нэгэ орширол хубаалдаха |
| `settings.widgets.settings.scope.label` | Runtime Scope | Область выполнения | Ажаллалгын хүрээ |
| `settings.widgets.settings.script.description` | Path to the lua script | Путь к lua-скрипту | Lua скриптын зам |
| `settings.widgets.settings.script.label` | Script | Скрипт | Скрипт |
| `settings.widgets.settings.scroll-repeat.description` | Choose whether scroll actions follow command semantics, run once per gesture, or repeat for every scroll step | Выберите, следуют ли действия прокрутки семантике команды, выполняются один раз за жест или повторяются на каждом шаге прокрутки | Эрьюулгын үйлэдэлнүүд командын утые дахаха, дохёо бүридэ нэгэ дахин гүйсэдхэгдэхэ, али эрьюулгын алхам бүридэ дабтагдахые шэлэхэ |
| `settings.widgets.settings.scroll-repeat.label` | Scroll Repeat | Повтор прокрутки | Эрьюулгын дабталга |
| `settings.widgets.settings.separator.description` | Text between workspace indicators; leave empty for no separator or extra spacing | Текст между индикаторами рабочих пространств; оставьте поле пустым, чтобы убрать разделитель и дополнительные отступы.1 | Ажалта дайдануудай заагшадай хоорондохи текст; тусгаарлагшагүй ба нэмэлтэ зайгүй байхын тула хоосон орхигты |
| `settings.widgets.settings.separator.label` | Separator | Разделитель | Тусгаарлагша |
| `settings.widgets.settings.separator-color.description` | Color role used for workspace separators; fixed hex colors are also supported | Цветовая роль, используемая для разделителей рабочих пространств. Также поддерживаются фиксированные HEX-цвета | Ажалта дайдануудай тусгаарлагшадта хэрэглэгдэхэ үнгын үүргэ; тогтомол hex үнгэнүүд мүн дэмжэгдэнэ |
| `settings.widgets.settings.separator-color.label` | Separator Color | Цвет разделителя | Тусгаарлагшын үнгэ |
| `settings.widgets.settings.show-active-indicator.description` | Show a small dot below the active window icon in the taskbar | Показывать небольшую точку под значком активного окна на панели задач | Даалгабари самбарта идэбхитэй сонхын тэмдэгэй доро жэжэхэн сэг харуулха |
| `settings.widgets.settings.show-active-indicator.label` | Active Window Indicator | Индикатор активного окна | Идэбхитэй сонхын заагша |
| `settings.widgets.settings.show-all-outputs.description` | Include windows from every monitor on this widget | Включать окна со всех мониторов в этот виджет | Энэ виджет дээрэ бүхы мониторнуудай сонхонуудые оруулха |
| `settings.widgets.settings.show-all-outputs.label` | Show All Monitors | Показывать все мониторы | Бүхы мониторнуудые харуулха |
| `settings.widgets.settings.show-caps-lock.description` | Show Caps Lock state | Показывать состояние Caps Lock | Caps Lock байдал харуулха |
| `settings.widgets.settings.show-caps-lock.label` | Show Caps Lock | Показать Caps Lock | Caps Lock харуулха |
| `settings.widgets.settings.show-condition.description` | Show weather condition text | Показывать текст погодного состояния | Уларилай шэнжын байдалай текст харуулха |
| `settings.widgets.settings.show-condition.label` | Show Condition | Показывать состояние | Байдал харуулха |
| `settings.widgets.settings.show-cpu-cores.description` | Replace the single CPU gauge with one small gauge per logical core | Заменить один индикатор загрузки ЦП отдельными маленькими индикаторами для каждого логического ядра | Процессорой ганса хэмжүүрые логическа ядро бүриин жэжэхэн хэмжүүрээр һэлгэхэ |
| `settings.widgets.settings.show-cpu-cores.label` | Show Per-Core Usage | Показывать загрузку каждого ядра | Ядро бүриин хэрэглээ харуулха |
| `settings.widgets.settings.show-empty-label.description` | Show placeholder text when no window is focused instead of hiding the widget | Показывать текст-заполнитель, когда ни одно окно не находится в фокусе, вместо того, чтобы скрывать виджет | Ямаршье сонхо анхаралай түбтэ үгы үедэ виджедые нюунгүй, орлуулгын текст харуулха |
| `settings.widgets.settings.show-empty-label.label` | Show Empty Label | Показать пустой ярлык | Хоосон бэшэг харуулха |
| `settings.widgets.settings.show-glyph.description` | Show the widget glyph or custom image | Показывать глиф виджета или пользовательское изображение | Виджедэй глиф али өөрын зураг харуулха |
| `settings.widgets.settings.show-glyph.label` | Show Glyph | Показать глиф | Глиф харуулха |
| `settings.widgets.settings.show-icons.description` | Show the focused app icon on the active pill | Показывать значок приложения в фокусе на активной плашке | Идэбхитэй таблетка дээрэ анхаралай түбтэ байһан программын тэмдэг харуулха |
| `settings.widgets.settings.show-icons.label` | Show Icons | Показывать значки | Тэмдэгүүдые харуулха |
| `settings.widgets.settings.show-label.description` | Show the widget's text label | Показывать текстовую метку виджета | Виджедэй текстэн бэшэг харуулха |
| `settings.widgets.settings.show-labels.description` | Show text labels on workspaces | Показывать текстовые метки на плашках | Ажалта дайданууд дээрэ текстэн бэшэгүүдые харуулха |
| `settings.widgets.settings.show-labels.label` | Show Labels | Показывать метки | Бэшэгүүдые харуулха |
| `settings.widgets.settings.show-num-lock.description` | Show Num Lock state | Показывать состояние Num Lock | Num Lock байдал харуулха |
| `settings.widgets.settings.show-num-lock.label` | Show Num Lock | Показать Num Lock | Num Lock харуулха |
| `settings.widgets.settings.show-progress.description` | Fill the widget background to show playback progress | Заполнять фон виджета для отображения прогресса воспроизведения | Наадуулгын ябаса харуулхын тула виджедэй дэбисхэрые дүүргэхэ |
| `settings.widgets.settings.show-progress.label` | Show Playback Progress | Показывать прогресс воспроизведения | Наадуулгын ябаса харуулха |
| `settings.widgets.settings.show-running.description` | Show running windows that are not in the pinned list | Показывать запущенные окна, которых нет в списке закреплённых | Тогтоогдоһон жагсаалтада үгы ажаллажа байһан сонхонуудые харуулха |
| `settings.widgets.settings.show-running.label` | Show Running | Показывать запущенные окна | Ажаллажа байһаниие харуулха |
| `settings.widgets.settings.show-scroll-lock.description` | Show Scroll Lock state | Показывать состояние Scroll Lock | Scroll Lock байдал харуулха |
| `settings.widgets.settings.show-scroll-lock.label` | Show Scroll Lock | Показывать Scroll Lock | Scroll Lock харуулха |
| `settings.widgets.settings.show-temperature.description` | Show current temperature text | Показывать текст текущей температуры | Мүнөөнэй температурын текст харуулха |
| `settings.widgets.settings.show-temperature.label` | Show Temperature | Показывать температуру | Температура харуулха |
| `settings.widgets.settings.show-tooltip.description` | Show this widget's tooltip on hover | Показывать всплывающую подсказку этого виджета при наведении курсора | Курсор асарахада энэ виджедэй зүбшөөлгэ харуулха |
| `settings.widgets.settings.show-tooltip.label` | Show Tooltip | Показывать подсказку | Зүбшөөлгэ харуулха |
| `settings.widgets.settings.show-unlock-hint.description` | Show the status card above the login box for unlock hints and auth prompts; errors and Caps Lock warnings still appear when this is off | Показывать карточку состояния над полем входа для подсказок разблокировки и запросов аутентификации; ошибки и предупреждения о Caps Lock отображаются, даже если этот параметр отключён | Түгжээһээ гаргалгын заабари ба баталгаажуулгын асуудалнуудта орохо талбариин дээрэ байдалай карточка харуулха; унтараатайшье һаа, алдуунууд ба Caps Lock һэргылэлгэнүүд харагдана |
| `settings.widgets.settings.show-value.description` | Show the current value next to the visualization | Показывать текущее значение рядом с визуализацией | Визуализациин хажууда мүнөөнэй утые харуулха |
| `settings.widgets.settings.show-value.label` | Show Value | Показывать значение | Ута харуулха |
| `settings.widgets.settings.show-vpn-label.description` | Replaces network label with VPN label in Replace mode; adds VPN label next to VPN icon in Both mode | В режиме «Заменить» меняет метку сети на метку VPN; в режиме «Оба» добавляет метку VPN рядом со значком VPN | «Һэлгэхэ» гуримда һүлжээнэй бэшэгые VPN бэшэгээр һэлгэнэ; «Хоёулаа» гуримда VPN тэмдэгэй хажууда VPN бэшэг нэмэнэ |
| `settings.widgets.settings.show-wave.description` | Display as a filled-area wave instead of discrete bars | Отображать в виде сплошной волны вместо отдельных полос | Тусгаар полосануудай орондо дүүргэгдэһэн долгин болгон харуулха |
| `settings.widgets.settings.show-when-idle.description` | Keep the visualizer visible even when no media is playing | Оставлять визуализатор видимым, даже когда медиа не воспроизводится | Медиа наадажа байхагүй үедэшье визуализаторые харуулжа байха |
| `settings.widgets.settings.show-when-unavailable.description` | Keep the brightness widget visible when this monitor has no brightness control | Оставлять виджет яркости видимым, когда на этом мониторе нет управления яркостью | Энэ мониторто ялагарай удирдалга үгышье һаа, ялагарай виджедые харуулжа байха |
| `settings.widgets.settings.show-when-unavailable.label` | Show When Unavailable | Показывать, когда недоступно | Хүрэмжэгүй үедэ харуулха |
| `settings.widgets.settings.show-window-title.description` | Show the window title next to its icon (only on horizontal bars) | Показывать заголовок окна рядом с его значком (только на горизонтальных панелях) | Сонхын нэрые тэмдэгэйнь хажууда харуулха (зүгөөр хэбтээ самбарнууд дээрэ) |
| `settings.widgets.settings.show-window-title.label` | Show Window Title | Показывать заголовок окна | Сонхын нэрэ харуулха |
| `settings.widgets.settings.show-workspace-label.description` | Show the small workspace tag on grouped taskbar capsules; turn off for icon-only groups | Показывать небольшую метку рабочего пространства на сгруппированных капсулах панели задач; отключите для групп только со значками | Даалгабари самбарай бүлэглэгдэһэн капсуланууд дээрэ ажалта дайдын жэжэхэн тэг харуулха; зүгөөр тэмдэгтэй бүлэгүүдтэ унтарагты |
| `settings.widgets.settings.show-workspace-label.label` | Workspace Capsule Label | Метка капсулы рабочего пространства | Ажалта дайдын капсулын бэшэг |
| `settings.widgets.settings.stat.description` | System statistic to display | Системная статистика для отображения | Харуулагдаха системын статистика |
| `settings.widgets.settings.style.description` | Workspace switcher appearance | Внешний вид переключателя рабочих пространств | Ажалта дайда һэлгэгшын харагдаса |
| `settings.widgets.settings.style.workspaces-description` | Regular shows animated pills; Minimal is text-only labels; Focus Hint uses dots for inactive workspaces and an expanded active pill with the focused app icon | Обычный - анимированные плашки; Минимальный - только текстовые метки; Активный - точки для неактивных пространств и расширенная плашка с иконкой активного приложения | «Юрын» — анимацитай таблеткануудые харуулна; «Хамагай бага» — зүгөөр текстэн бэшэгүүд; «Анхаралай заабари» — идэбхигүй ажалта дайдануудта сэгүүд, идэбхитэйдэ анхаралай түбтэ байһан программын тэмдэгтэй томо таблетка хэрэглэнэ |
| `settings.widgets.settings.taskbar-max-width.description` | Total width budget in pixels; window titles shrink to fit and hide when too narrow | Общий лимит ширины в пикселях; заголовки окон сжимаются по размеру и скрываются, если места слишком мало | Нийтэ үргэнэй хизаар, пикселээр; сонхонуудай нэрэнүүд таарахаар багадажа, хэтэ нариихан болоходоо нюугдана |
| `settings.widgets.settings.taskbar-max-width.label` | Taskbar Max Width | Максимальная ширина панели задач | Даалгабари самбарай дээдэ үргэн |
| `settings.widgets.settings.text.description` | Text shown on the bar | Текст, отображаемый на панели | Самбар дээрэ харуулагдаха текст |
| `settings.widgets.settings.text.label` | Text | Текст | Текст |
| `settings.widgets.settings.timezone.description` | Timezone identifier (e.g. Europe/Berlin) to use for this clock; leave empty to use system local time | Идентификатор часового пояса (например, Europe/Berlin) для этих часов; оставьте пустым, чтобы использовать системное местное время | Энэ сагта хэрэглэгдэхэ сагай бүсэй тодорхойлогшо (жэшээлбэл, Europe/Berlin); системын локальна саг хэрэглэхын тула хоосон орхигты |
| `settings.widgets.settings.title-scroll.description` | When the widget title should scroll | Когда заголовок виджета должен прокручиваться | Виджедэй нэрэ хэзээ гүйлгэгдэхэ |
| `settings.widgets.settings.title-scroll.label` | Title Scroll | Прокрутка заголовка | Нэрын гүйлгэлгэ |
| `settings.widgets.settings.tooltip.description` | Tooltip shown when hovering this button | Подсказка, отображаемая при наведении на эту кнопку | Энэ тобшо дээрэ курсор асарахада харуулагдаха зүбшөөлгэ |
| `settings.widgets.settings.tooltip.label` | Tooltip | Подсказка | Зүбшөөлгэ |
| `settings.widgets.settings.tooltip-format.description` | Optional format for the tooltip | Необязательный формат всплывающей подсказки | Зүбшөөлгын дуратай хэлбэри |
| `settings.widgets.settings.tooltip-format.label` | Tooltip Format | Формат подсказки | Зүбшөөлгын хэлбэри |
| `settings.widgets.settings.type.description` | Built-in widget type for this named widget | Тип встроенного виджета для этого именованного виджета | Нэрэтэй энэ виджедэй суурилагдаһан түхэл |
| `settings.widgets.settings.urgent-color.description` | Color role used for urgent workspaces; fixed hex colors are also supported | Цветовая роль для срочных рабочих пространств; также поддерживаются фиксированные HEX-цвета | Яаралтай ажалта дайдануудта хэрэглэгдэхэ үнгын үүргэ; тогтомол hex үнгэнүүд мүн дэмжэгдэнэ |
| `settings.widgets.settings.urgent-color.label` | Urgent Color | Цвет срочных | Яаралтай үнгэ |
| `settings.widgets.settings.vertical-format.description` | Optional format used on vertical bars | Дополнительный формат для вертикальных панелей | Босоо самбарнууд дээрэ хэрэглэгдэхэ дуратай хэлбэри |
| `settings.widgets.settings.vertical-format.label` | Vertical Format | Вертикальный формат | Босоо хэлбэри |
| `settings.widgets.settings.visualization.description` | Gauge, graph, or no data visualization | Gauge, график или без визуализации данных | Хэмжүүр, график, али визуализацигүй |
| `settings.widgets.settings.visualization.label` | Visualization | Визуализация | Визуализаци |
| `settings.widgets.settings.vpn-status.description` | How to display VPN status: Replace swaps the network icon for a VPN shield, Both shows them side by side, Hidden disables the VPN indicator | Как отображать статус VPN: «Заменить» меняет значок сети на щит VPN, «Оба» показывает их рядом, «Скрыто» отключает индикатор VPN | VPN байдал яажа харуулха: «Һэлгэхэ» — һүлжээнэй тэмдэгые VPN хамгаалалтын тэмдэгээр һэлгэнэ, «Хоёулаа» — хажуу хажуугаар харуулна, «Нюугдаһан» — VPN заагшые унтараана |
| `settings.widgets.settings.vpn-status.label` | VPN Status | Статус VPN | VPN байдал |
| `settings.widgets.settings.warning-color.description` | Color applied when charge is at or below the System battery warning threshold | Цвет, применяемый, когда заряд на уровне системного порога предупреждения о батарее или ниже | Заряд Системын батарейн һэргылэлгын хизаарта хүрэхэдэ али доошоо бууралхада хэрэглэгдэхэ үнгэ |
| `settings.widgets.settings.warning-color.label` | Warning Color | Цвет предупреждения | Һэргылэлгын үнгэ |
| `settings.widgets.settings.width.description` | Widget width in pixels | Ширина виджета в пикселях | Виджедэй үргэн, пикселээр |
| `settings.widgets.settings.width.label` | Width | Ширина | Үргэн |
| `settings.widgets.settings.window-title-max-width.description` | Maximum width in pixels for window titles | Максимальная ширина заголовков окон в пикселях | Сонхонуудай нэрэнүүдэй дээдэ үргэн, пикселээр |
| `settings.widgets.settings.window-title-max-width.label` | Window Title Max Width | Максимальная ширина заголовка окна | Сонхын нэрын дээдэ үргэн |
| `settings.widgets.settings.workspace-group-active-border-color.description` | Border color for the active workspace | Цвет рамки активного рабочего пространства | Идэбхитэй ажалта дайдын хүреэгэй үнгэ |
| `settings.widgets.settings.workspace-group-active-border-color.label` | Active Border Color | Цвет рамки активного рабочего пространства | Идэбхитэй хүреэгэй үнгэ |
| `settings.widgets.settings.workspace-group-capsule.description` | Draw the background and border around each grouped workspace. Turn off to keep icon grouping and workspace disc labels only. | Рисовать фон и границу вокруг каждого сгруппированного рабочего пространства. Отключите, чтобы оставить только группировку значков и метки плашек рабочих пространств. | Бүлэглэгдэһэн ажалта дайда бүриин эргэн тойронь дэбисхэр ба хүреэ зураха. Зүгөөр тэмдэгүүдэй бүлэглэлгэ ба ажалта дайдын тойрог бэшэгүүдые үлөөхын тула унтарагты. |
| `settings.widgets.settings.workspace-group-capsule.label` | Workspace Group Capsule | Капсула группы рабочего пространства | Ажалта дайдын бүлэгэй капсула |
| `settings.widgets.settings.workspace-group-content.description` | What each workspace group shows: app icons, a window count, or dots (up to five, then +N for the rest) | Что показывает каждая группа рабочего пространства: значки приложений, счётчик окон или точки (до пяти, далее +N для остальных) | Ажалта дайдын бүлэг бүхэн юу харуулха: программануудай тэмдэгүүд, сонхонуудай тоо, али сэгүүд (табан хүрэтэр, бусадынь +N) |
| `settings.widgets.settings.workspace-group-content.label` | Group Content | Содержимое группы | Бүлэгэй агуулга |
| `settings.widgets.settings.workspace-group-inactive-border-color.description` | Border color for inactive workspaces | Цвет рамки неактивных рабочих пространств | Идэбхигүй ажалта дайдануудай хүреэгэй үнгэ |
| `settings.widgets.settings.workspace-group-inactive-border-color.label` | Inactive Border Color | Цвет рамки неактивных рабочих пространств | Идэбхигүй хүреэгэй үнгэ |
| `settings.widgets.settings.workspace-label-placement.description` | Corner, centered on the edge, or inside the pill | В углу, по центру края или внутри плашки | Булан, хизаарай голдо, али таблетка соо |
| `settings.widgets.settings.workspace-label-placement.label` | Workspace Label Placement | Размещение метки рабочего пространства | Ажалта дайдын бэшэгэй байрлал |
| `settings.widgets.settings.workspace-monitors.all` | All Monitors | Все мониторы | Бүхы мониторнууд |
| `settings.widgets.settings.workspace-monitors.description` | Choose which monitors' workspaces appear in this widget, in order. Leave empty to show only the workspaces from the monitor hosting the bar | Выберите, рабочие пространства каких мониторов будут отображаться в этом виджете и в каком порядке. Оставьте поле пустым, чтобы показывать только рабочие пространства монитора, на котором расположена панель. | Ямар мониторнуудай ажалта дайданууд энэ виджедтэ ямар дараалалаар харагдахые шэлэхэ. Зүгөөр самбар байһан мониторой ажалта дайдануудые харуулхын тула хоосон орхигты |
| `settings.widgets.settings.workspace-monitors.label` | Workspace Monitors | Мониторы рабочих пространств | Ажалта дайдануудай мониторнууд |

## `settings.widgets.types`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.widgets.types.active-window` | Active Window | Активное окно | Идэбхитэй сонхо |
| `settings.widgets.types.custom-button` | Custom Button | Пользовательская кнопка | Өөрын тобшо |
| `settings.widgets.types.lock-keys` | Lock Keys | Lock-клавиши | Түгжэлгын тобшонууд |
| `settings.widgets.types.privacy` | Privacy Indicator | Индикатор конфиденциальности | Нюуса байдалай заагша |
| `settings.widgets.types.scripted` | Scripted | Скриптовый | Скриптэй |
| `settings.widgets.types.spacer` | Spacer | Разделитель | Зай тусгаарлагша |
| `settings.widgets.types.taskbar` | Taskbar | Панель задач | Даалгабари самбар |
| `settings.widgets.types.test` | Test | Тест | Туршалга |
| `settings.widgets.types.text` | Text | Текст | Текст |
| `settings.widgets.types.theme-mode` | Theme Mode | Режим темы | Темын гурим |
| `settings.widgets.types.tray` | Tray | Трей | Трей |

## `settings.window.export-config`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.window.export-config` | Export Config… | Экспортировать конфигурацию… | Тохиргоо экспортлохо… |

## `settings.window.export-config-saved`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.window.export-config-saved` | Config export saved. | Экспорт конфигурации сохранён. | Тохиргоонуудай экспорт хадгалагдаа. |

## `settings.window.filter-overridden`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.window.filter-overridden` | Overridden | Измененные | Хубилгагдаһан |

## `settings.window.legacy-config-warning`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.window.legacy-config-warning` | Legacy setting: {issue}. Edit this source entry; Noctalia is applying the replacement only temporarily. Run noctalia config validate to list every required change. | Устаревшая настройка: {issue}. Отредактируйте эту запись в исходном файле; Noctalia применяет замену только временно. Выполните «noctalia config validate», чтобы просмотреть список всех необходимых изменений. | Хуушан тохиргоо: {issue}. Энэ эхи бэшэлгые заһагты; Noctalia һэлгэлгые зүгөөр түр зуура хэрэглэжэ байна. Бүхы хэрэгтэй хубилалтануудые жагсаахын тула noctalia config validate гүйсэдхэгты. |

## `settings.window.native-title`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.window.native-title` | Noctalia Settings | Настройки Noctalia | Noctalia-гай тохиргоо |

## `settings.window.no-results`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.window.no-results` | No settings found | Настройки не найдены | Тохиргоо олдобогүй |

## `settings.window.no-results-hint`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.window.no-results-hint` | Try a different setting name or config key. | Попробуйте другое имя параметра или ключ конфигурации. | Тохиргоонай өөр нэрэ али тохиргоонай түлхюур туршагты. |

## `settings.window.offline-mode-notice`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.window.offline-mode-notice.appearance` | Community palette downloads will not work. | Загрузка палитр сообщества работать не будет. | Олон нийтын палитранууд татаха ажалламжагүй болохо. |
| `settings.window.offline-mode-notice.calendar` | Calendar account sync will not work. | Синхронизация учётных записей календаря работать не будет. | Литын бүридхэлгын бэшэгүүдые таарулха ажалламжагүй болохо. |
| `settings.window.offline-mode-notice.calendar-account` | Calendar discovery and sync will not work. | Обнаружение календарей и синхронизация работать не будут. | Литэнүүдые олохо ба таарулха ажалламжагүй болохо. |
| `settings.window.offline-mode-notice.disable-hint` | Disable Offline Mode in the Security section. | Отключите автономный режим в разделе «Безопасность». | Аюулгүй байдал хэһэгтэ Офлайн гуримые унтарагты. |
| `settings.window.offline-mode-notice.launcher` | Currency exchange rate fetching will not work. | Загрузка курсов валют работать не будет. | Валютын ханшануудые абаха ажалламжагүй болохо. |
| `settings.window.offline-mode-notice.location` | Weather and location lookups will not work. | Запросы погоды и местоположения работать не будут. | Уларилай шэнжэ ба байдаг газар бэдэрхэ ажалламжагүй болохо. |
| `settings.window.offline-mode-notice.plugin-store` | Remote plugin catalog and download requests will not work. | Обращение к удалённому каталогу плагинов и загрузка работать не будут. | Плагинуудай алсын каталог ба татаха асуудалнууд ажалламжагүй болохо. |
| `settings.window.offline-mode-notice.plugins` | Plugin HTTP requests will not work. Git sources can still update. | HTTP-запросы плагинов работать не будут. Git-источники по-прежнему могут обновляться. | Плагинуудай HTTP асуудалнууд ажалламжагүй болохо. Git эхи үүсэбэринүүд теэд лэ шэнэлэгдэжэ шадаха. |
| `settings.window.offline-mode-notice.security` | External IP lookup and telemetry will not work. | Определение внешнего IP и телеметрия работать не будут. | Гадаада IP бэдэрэлгэ ба телеметри ажалламжагүй болохо. |
| `settings.window.offline-mode-notice.template-store` | Community template downloads will not work. | Загрузка шаблонов сообщества работать не будет. | Олон нийтын загбарнууд татаха ажалламжагүй болохо. |
| `settings.window.offline-mode-notice.templates` | Community template downloads and updates will not work. | Загрузка и обновление шаблонов сообщества работать не будут. | Олон нийтын загбарнууд татаха ба шэнэлхэ ажалламжагүй болохо. |
| `settings.window.offline-mode-notice.title` | Offline Mode | Автономный режим | Офлайн гурим |

## `settings.window.reset-page`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.window.reset-page` | Reset Page | Сбросить страницу | Хуудаһа хаяха |

## `settings.window.reset-page-confirm`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.window.reset-page-confirm` | Confirm Reset | Подтвердить сброс | Хаялга баталха |

## `settings.window.search-placeholder`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.window.search-placeholder` | Search settings… | Поиск настроек… | Тохиргоонуудые бэдэрхэ… |

## `settings.window.search-truncated`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.window.search-truncated` | Showing the first {count} matches. Refine your search to narrow results. | Показаны первые {count} совпадений. Уточните запрос, чтобы сузить результаты. | Эхиний {count} таарал харуулагдана. Үрэ дүнгүүдые нариихан болгохын тула бэдэрэлгээ тодорхой болгогты. |

## `settings.window.support-report`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.window.support-report` | Support Report | Отчёт поддержки | Туһаламжын тайлан |

## `settings.window.support-report-saved`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.window.support-report-saved` | Support report saved. | Отчёт поддержки сохранён. | Туһаламжын тайлан хадгалагдаа. |

## `settings.window.support-report-title`

| Ключ | en | ru | bua |
|---|---|---|---|
| `settings.window.support-report-title` | Save Support Report | Сохранить отчёт поддержки | Туһаламжын тайлан хадгалха |
