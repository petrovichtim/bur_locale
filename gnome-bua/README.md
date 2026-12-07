# Бурятская локализация GNOME

Локализация рабочего окружения GNOME на бурятский язык (`bua`).

Источник переводов:
- Microsoft IT Glossary (бурятский) — 2 626 одобренных терминов
- Microsoft Buryat Style Guide — правила перевода UI
- Ручной набор UI-строк (Save, Open, Close и т.д.)

---

## Состав

```
gnome-bua/
├── locale/
│   └── bua_RU                    ← определение системного locale
├── po/
│   ├── gnome-bua-master.po       ← мастер EN→БУР (2632 строки)
│   ├── gnome-shell.po            ← рабочий стол GNOME
│   ├── nautilus.po               ← файловый менеджер
│   ├── gnome-control-center.po   ← параметры системы
│   ├── gnome-terminal.po         ← терминал
│   ├── mutter.po                 ← оконный менеджер
│   ├── gnome-session.po          ← сессия / выход
│   ├── gedit.po                  ← редактор
│   ├── gtk30.po, gtk40.po        ← общие GTK строки (диалоги, кнопки)
│   └── glib20.po                 ← базовые сообщения
├── en_bua_dict.json              ← English → Buryat словарь
├── compile.sh                    ← .po → .mo
├── install.sh                    ← полная установка
└── README.md
```

---

## Установка (одной командой)

```bash
cd gnome-bua
sudo ./install.sh
```

Скрипт делает:
1. Регистрирует locale `bua_RU.UTF-8` (`/usr/share/i18n/locales/bua_RU` → `/etc/locale.gen` → `locale-gen`)
2. Компилирует все `.po` в `.mo` и кладёт в `/usr/share/locale/bua/LC_MESSAGES/`
3. Создаёт `/usr/share/locale/bua/entry.desktop` (метаданные языка)

---

## Установка пошагово

### 1. Системный locale

```bash
sudo cp locale/bua_RU /usr/share/i18n/locales/bua_RU
echo "bua_RU.UTF-8 UTF-8" | sudo tee -a /etc/locale.gen
sudo locale-gen
locale -a | grep bua   # должно быть: bua_RU.utf8
```

### 2. Компиляция переводов

```bash
sudo ./compile.sh
```

В `/usr/share/locale/bua/LC_MESSAGES/` появятся:
```
gnome-shell.mo
nautilus.mo
gnome-control-center.mo
gnome-terminal.mo
mutter.mo
gedit.mo
gtk30.mo
gtk40.mo
glib20.mo
...
gnome-bua-master.mo
```

---

## Активация бурятского в GNOME

GNOME, в отличие от KDE, **не показывает в GUI** языки, которых нет в базе `iso-codes`.
Поэтому проще всего активировать через переменные окружения.

### Способ 1 — через `localectl` (системно)

```bash
sudo localectl set-locale LANG=bua_RU.UTF-8
```

После перезагрузки или повторного входа GNOME запустится с бурятской локалью.
Если строка не переведена — gettext откатится на `ru`, потом на `en`.

### Способ 2 — для пользователя (`~/.profile` или `~/.bash_profile`)

```bash
cat >> ~/.profile <<'EOF'
export LANG=bua_RU.UTF-8
export LANGUAGE=bua:ru:en
EOF
```

Выйти и зайти заново (или перезагрузиться).

### Способ 3 — быстрый тест без перезагрузки

```bash
LANGUAGE=bua:ru:en nautilus
LANGUAGE=bua:ru:en gnome-terminal
```

В отдельной программе сразу появятся бурятские строки.

### Способ 4 — GDM (экран входа)

В `/etc/environment`:
```
LANG=bua_RU.UTF-8
LANGUAGE=bua:ru:en
```

Это применит локаль ко всем сессиям, включая логин-экран.

---

## Проверка

```bash
# Проверить, что .mo установлены
ls /usr/share/locale/bua/LC_MESSAGES/

# Проверить, что locale зарегистрирован
locale -a | grep bua

# Запустить файловый менеджер с бурятским
LANGUAGE=bua:ru:en nautilus &
# Меню: Файл, Заһалга, Үзүүлгэ, Туһаламжа
```

---

## Откат

```bash
sudo rm -rf /usr/share/locale/bua
sudo rm /usr/share/i18n/locales/bua_RU
sudo sed -i '/^bua_RU.UTF-8/d' /etc/locale.gen
sudo locale-gen
sudo localectl set-locale LANG=ru_RU.UTF-8   # или ваш предыдущий
```

---

## Особенности GNOME

- **gnome-shell** показывает топ-панель и обзор окон («Activities»).
  Перезапустить: `Alt+F2` → ввести `r` → Enter (на X11).
  На Wayland — выйти из сессии и зайти заново.
- **AccountsService** хранит язык пользователя в `/var/lib/AccountsService/users/<user>`.
  Если язык не подхватывается — отредактировать поле `Language=bua_RU.UTF-8` в этом файле.
- **GTK-приложения** (gedit, evolution, etc.) подхватывают перевод автоматически из `gtk30.mo` и собственных `.mo`.

---

## Расширение словаря

Все переводы берутся из `vocabulary.json` в родительской папке.
Чтобы добавить новые строки:

1. Дописать пары в `vocabulary.json`
2. Перезапустить генератор (в родительской папке)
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
