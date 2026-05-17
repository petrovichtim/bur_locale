# Бурятская локализация Budgie

Локализация современного GTK-окружения **Budgie** на бурятский язык (`bxr`).

Используется в **Ubuntu Budgie**, **Solus**, и как опция в Fedora/openSUSE.

---

## Компоненты

| Файл | Назначение |
|---|---|
| `budgie-desktop.po` | Рабочий стол / панель |
| `budgie-control-center.po` | Параметры (форк gnome-control-center) |
| `budgie-screensaver.po` | Хранитель экрана |
| `raven.po` | Боковая панель уведомлений |
| `budgie-mutter.po` | Оконный менеджер |
| `gnome-terminal.po` | Терминал (Budgie использует GNOME Terminal) |
| `budgie-bxr-master.po` | Мастер-словарь (2632 пары) |

---

## Установка

```bash
cd budgie-bxr
sudo ./install.sh
```

---

## Активация

### Через GUI
**Budgie Settings → Language and Region** (или `budgie-control-center region`):

1. Поле **Язык**
2. Выбрать **Buryat / Буряад хэлэн**
3. Перезайти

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
LANGUAGE=bxr:ru:en nautilus
```

---

## Особенности Budgie

- **Budgie построен на GNOME-стеке** (GTK, gsettings, mutter), поэтому **большая часть строк наследуется из `gnome-bxr`**. Рекомендуется ставить обе локализации параллельно:
  ```bash
  cd ../gnome-bxr && sudo ./install.sh
  cd ../budgie-bxr && sudo ./install.sh
  ```
- **Файловый менеджер** — обычно **Nautilus** (см. `gnome-bxr/po/nautilus.po`).
- **Боковая панель** — **Raven** (Budgie-специфичная, с переключателями и уведомлениями).
- Budgie 11+ переходит на собственный Qt-стек, но текущая версия (Budgie 10.x) остаётся на GTK.

---

См. также:
- Полная UI-инструкция: `../docs/ui-installation-guide.md`
- Главный README репозитория: `../README.md`
