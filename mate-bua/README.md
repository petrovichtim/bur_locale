# Бурятская локализация MATE

Локализация рабочего окружения **MATE** (классический GNOME 2) на бурятский язык (`bua`).

Используется в Ubuntu MATE, Linux Mint MATE Edition, и как лёгкая альтернатива в других дистрибутивах.

---

## Компоненты

| Файл | Назначение |
|---|---|
| `mate-panel.po` | Панель задач |
| `caja.po` | Файловый менеджер |
| `marco.po` | Оконный менеджер (форк Metacity) |
| `mate-control-center.po` | Центр управления |
| `mate-terminal.po` | Терминал |
| `mate-session-manager.po` | Менеджер сессии |
| `mate-screensaver.po` | Хранитель экрана / блокировка |
| `mate-power-manager.po` | Управление питанием |
| `mate-desktop.po` | Рабочий стол |
| `pluma.po` | Текстовый редактор |
| `mate-bua-master.po` | Мастер-словарь (2632 пары) |

---

## Установка

```bash
cd mate-bua
sudo ./install.sh
```

---

## Активация

### Через GUI
**Система → Центр управления → Поддержка языков** (или команда `mate-language-properties`):

1. Кнопка **Установить/Удалить языки**
2. Выбрать Buryat (если есть в списке)
3. Переместить в начало
4. Выйти и войти заново

### Через терминал
```bash
sudo localectl set-locale LANG=bua_RU.UTF-8
```

или в `~/.profile`:
```bash
export LANGUAGE=bua:ru:en
```

### Быстрая проверка
```bash
LANGUAGE=bua:ru:en caja
```

---

## Особенности MATE

- **Файловый менеджер** — **Caja** (форк Nautilus 2).
- **Оконный менеджер** — **Marco** (форк Metacity).
- **Редактор** — **Pluma** (форк gedit 2).
- MATE использует **GTK-инфраструктуру**, поэтому строки из `gtk30.po` тоже работают — поставьте параллельно `gnome-bua` для расширенного покрытия.

---

См. также:
- Полная UI-инструкция: `../docs/ui-installation-guide.md`
- Главный README репозитория: `../README.md`
