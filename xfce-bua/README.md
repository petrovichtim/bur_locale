# Бурятская локализация XFCE

Локализация рабочего окружения XFCE на бурятский язык (`bua`).

Источник переводов:
- Microsoft IT Glossary (бурятский) — 2 626 одобренных терминов
- Microsoft Buryat Style Guide — правила перевода UI
- Ручной набор UI-строк (Save, Open, Close и т.д.)

---

## Состав

```
xfce-bua/
├── locale/
│   └── bua_RU                    ← определение системного locale
├── po/
│   ├── xfce-bua-master.po        ← мастер EN→БУР (2632 строки)
│   ├── xfce4-panel.po            ← панель
│   ├── xfwm4.po                  ← оконный менеджер
│   ├── thunar.po                 ← файловый менеджер
│   ├── xfce4-settings.po         ← параметры
│   ├── xfce4-terminal.po         ← терминал
│   ├── xfce4-session.po          ← сессия (выход, блокировка)
│   ├── xfce4-appfinder.po        ← запуск приложений
│   ├── xfce4-power-manager.po    ← питание
│   ├── mousepad.po               ← редактор
│   └── xfdesktop.po              ← рабочий стол
├── en_bua_dict.json              ← English → Buryat словарь
├── compile.sh                    ← .po → .mo
├── install.sh                    ← полная установка
└── README.md
```

---

## Установка (одной командой)

```bash
cd xfce-bua
sudo ./install.sh
```

Скрипт делает:
1. Регистрирует locale `bua_RU.UTF-8`
2. Компилирует все `.po` в `.mo` и кладёт в `/usr/share/locale/bua/LC_MESSAGES/`
3. Создаёт `/usr/share/locale/bua/entry.desktop`

---

## Установка пошагово

### 1. Системный locale

```bash
sudo cp locale/bua_RU /usr/share/i18n/locales/bua_RU
echo "bua_RU.UTF-8 UTF-8" | sudo tee -a /etc/locale.gen
sudo locale-gen
locale -a | grep bua
```

### 2. Компиляция

```bash
sudo ./compile.sh
```

---

## Активация бурятского в XFCE

XFCE подхватывает язык из системного locale через стандартный механизм gettext.

### Способ 1 — `~/.xprofile` (рекомендуемый)

XFCE читает `~/.xprofile` при старте сессии:

```bash
cat >> ~/.xprofile <<'EOF'
export LANG=bua_RU.UTF-8
export LANGUAGE=bua:ru:en
EOF
```

Выйти из XFCE и зайти заново.

### Способ 2 — системно через `localectl`

```bash
sudo localectl set-locale LANG=bua_RU.UTF-8
```

После повторного входа сессия XFCE будет на бурятском.

### Способ 3 — быстрый тест на лету

```bash
LANGUAGE=bua:ru:en thunar &
LANGUAGE=bua:ru:en xfce4-settings-manager &

# Для перезапуска панели с новым языком:
killall xfce4-panel
LANGUAGE=bua:ru:en xfce4-panel &
```

### Способ 4 — диспетчер настроек XFCE

Если в системе установлен пакет `iso-codes` с записью для `bua`:

**Параметры → Сеанс и запуск → Дополнительно → Переменные среды:**
```
LANG = bua_RU.UTF-8
LANGUAGE = bua:ru:en
```

---

## Проверка

```bash
# Проверить, что .mo установлены
ls /usr/share/locale/bua/LC_MESSAGES/

# Тестовый запуск
LANGUAGE=bua:ru:en thunar
# Меню: Файл, Заһалга, Үзүүлгэ, Зэбсэгүүд, Туһаламжа
```

---

## Перезапуск панели XFCE

После смены языка панель не подхватит новые строки автоматически.
Перезапустить:
```bash
xfce4-panel -r
```

Это обновит панель без выхода из сессии.

---

## Откат

```bash
sudo rm -rf /usr/share/locale/bua
sudo rm /usr/share/i18n/locales/bua_RU
sudo sed -i '/^bua_RU.UTF-8/d' /etc/locale.gen
sudo locale-gen
sudo localectl set-locale LANG=ru_RU.UTF-8
# Удалить также строки из ~/.xprofile
```

---

## Особенности XFCE

- XFCE использует **системный gettext** напрямую — никаких прослоек.
  Если файлы `.mo` лежат в `/usr/share/locale/bua/LC_MESSAGES/` и `$LANGUAGE=bua` — перевод работает.
- **xfce4-panel** надо перезапускать (`xfce4-panel -r`) после смены языка.
- **xfwm4** (оконный менеджер) подхватит язык только после полного логаута.
- **Thunar** — закройте все окна и запустите заново.

---

## Расширение словаря

Источник переводов — `vocabulary.json` в родительской папке (16 357 слов).
Чтобы добавить новые термины:

1. Дописать пары в `vocabulary.json`
2. Перезапустить генератор файлов
3. Пересобрать `.mo`:
   ```bash
   sudo ./compile.sh
   ```

---

## Коды языка

| Стандарт | Код |
|---|---|
| ISO 639-3 | `bua` |
| ISO 639-2 | `bua` |
| BCP 47 | `bua-RU` |
| Locale | `bua_RU.UTF-8` |
