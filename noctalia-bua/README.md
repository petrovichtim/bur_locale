# Noctalia (niri shell) — бурятский перевод (`bua`)

Перевод интерфейса [Noctalia](https://noctalia.dev) 5.x (оболочка niri в CachyOS) на бурятский язык.

## Файлы
| Файл | Назначение |
|---|---|
| `bua.json` | Каталог для установки: полная структура ключей `en.json`. Все 3 401 строки на бурятском (100 %), русских и английских подстановок нет. 1 797 — черновик, ждут вычитки носителем |
| `bua.only.json` | Только переведённые на бурятский ключи (для вычитки и для upstream) |
| `untranslated.tsv` | Ключи, ещё не переведённые на бурятский (key / en / ru); сейчас пуст |
| `NEW_STRINGS_FOR_REVIEW.md` | 1 797 строк от 14 декабря 2026 в виде en / ru / bua: черновик, ждут вычитки носителем |
| `stats.json` | Статистика покрытия по разделам |
| `build.py` | Сборка `bua.json` из `upstream/en.json`, `upstream/ru.json` (Noctalia v5.6.0) и `work/*.tsv`; проверка плейсхолдеров |
| `work/*.tsv` | Исходные переводы: `индекс<TAB>перевод`, индексы указывают на `work/batches.json`, `work/batch_s1.json` и `work/batch_s2.json` |
| `install-noctalia-bua.sh` | Ставит `bua.json` в `/usr/share/noctalia/assets/translations/` (sudo, с резервной копией) |
| `noctalia-lang.sh` | Переключает язык Noctalia: `bua`, `ru`, `en`, `auto` (ключ `[shell] lang` в `~/.config/noctalia/config.toml`) |

## Покрытие
Полностью на бурятском: панель, центр управления, лаунчер, экран блокировки, уведомления, OSD, питание и сессия, календарь, погода, обои, буфер обмена, виджеты рабочего стола, общие кнопки (`auth`, `bar`, `control-center`, `launcher`, `lockscreen`, `notifications`, `osd`, `power`, `session`, `ui` и др.).
Окно настроек (`settings.*`) переведено полностью: 2 400 из 2 400 строк, включая длинные описания. Покрытие каталога — 100 %. 1 797 строк, добавленных 14 декабря 2026 (`work/s2_*.tsv`, индексы указывают на `work/batch_s2.json`), — черновик, ждут вычитки носителем ([NEW_STRINGS_FOR_REVIEW.md](NEW_STRINGS_FOR_REVIEW.md)).

Проверка (`python3 build.py`): 0 ошибок JSON, 0 отсутствующих ключей, 0 расхождений плейсхолдеров (`{…}`, `%1`, `\n`, `$(…)`).

## Как Noctalia выбирает язык
Список языков не зашит в коде загрузчика: Noctalia ищет файл `<datadir>/noctalia/assets/translations/<lang>.json`.
- `[shell] lang = "bua"` в `~/.config/noctalia/config.toml` (`noctalia-lang.sh bua`), **или**
- пустой `lang` и локаль `bua_RU.UTF-8` в `LC_ALL`, `LC_MESSAGES` или `LANG` (теги `bua-RU` и `bua` подставляются автоматически).

Выпадающий список языков в настройках Noctalia **зашит в бинарник** (`src/shell/settings/supported_languages.h`, 29 языков), поэтому «Буряад» появится в нём только после принятия перевода в upstream (noctalia-dev/noctalia) или пересборки. Для загрузки перевода это не мешает.

## Установка
```bash
bash install-noctalia-bua.sh      # sudo запросится сам
noctalia-lang.sh bua              # включить; noctalia-lang.sh auto — вернуть выбор по локали
```
Если язык не сменился сразу, перезапустите оболочку: `pkill noctalia; noctalia -d` (или перезайдите в сессию).


## Пересборка
`upstream/en.json` и `upstream/ru.json` в репозиторий не включены (сторонние файлы, ~560 КБ); `build.py` ждёт их в `noctalia-bua/upstream/`:
```bash
mkdir -p upstream && for f in en ru; do
  curl -fsSL -o upstream/$f.json https://raw.githubusercontent.com/noctalia-dev/noctalia/v5.6.0/assets/translations/$f.json
done
python3 build.py
```

## Терминология
Короткие подписи сверены с [`GLOSSARY.md`](../GLOSSARY.md) (блоки 1–14 одобрены носителем 13 декабря 2026, блоки 15–19 — 14 декабря 2026): Тохиргоо (Settings), Болихо (Cancel), Хадагалха (Save), Хааха (Close), Бэдэрхэ (Search), Һүлжээн (Network), Батарей (Battery), Нюуса үгэ (Password), Түгжэхэ (Lock), Унтарааха (Shut down), Дахин эхилүүлхэ (Reboot), Унтуулха (Suspend), Сеансһаа гараха (Log out), Мэдээсэлнүүд (Notifications), Дэбисхэр зураг (Wallpaper), Ажалта дайда (Workspace), Литэ (Calendar), Уларилай шэнжэ (Weather).
Остальной текст каталога по-прежнему черновик: перед отправкой в upstream его должен вычитать носитель языка.
