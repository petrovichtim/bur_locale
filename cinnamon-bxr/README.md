# Бурятская локализация Cinnamon

Локализация рабочего окружения **Cinnamon** (флагман Linux Mint) на бурятский язык (`bxr`).

---

## Компоненты

| Файл | Назначение |
|---|---|
| `cinnamon.po` | Топ-панель, обзор окон, меню |
| `nemo.po` | Файловый менеджер Nemo |
| `cinnamon-control-center.po` | Параметры системы |
| `cinnamon-settings-daemon.po` | Демон настроек |
| `cinnamon-session.po` | Сессия / выход |
| `cinnamon-screensaver.po` | Блокировка экрана |
| `muffin.po` | Оконный менеджер (форк Mutter) |
| `xed.po` | Текстовый редактор |
| `cinnamon-bxr-master.po` | Мастер-словарь (2632 пары) |

---

## Установка

```bash
cd cinnamon-bxr
sudo ./install.sh
```

---

## Активация

### Через GUI
**Меню → Параметры → Параметры языка** (или `cinnamon-settings region`):

1. Кнопка **Добавить язык**
2. Выбрать **Buryat / Буряад хэлэн**
3. Переместить в начало списка
4. Применить → Выйти из сессии → Войти заново

### Через терминал
```bash
sudo localectl set-locale LANG=bxr_RU.UTF-8
```

или в `~/.profile`:
```bash
export LANGUAGE=bxr:ru:en
```

### Быстрая проверка
```bash
LANGUAGE=bxr:ru:en nemo
```

---

## Особенности Cinnamon

- **Файловый менеджер** называется **Nemo** (не Nautilus, как в GNOME).
- **Оконный менеджер** — **Muffin** (форк Mutter).
- Cinnamon использует **GNOME-инфраструктуру** (GTK, gsettings), поэтому работают также строки из `gtk30.po` и других GNOME-компонентов — установите параллельно `gnome-bxr`, если хотите более полное покрытие.
- После смены языка Cinnamon перезапускается полностью при следующем входе.

---

См. также:
- Полная UI-инструкция: `../docs/ui-installation-guide.md`
- Главный README репозитория: `../README.md`
