# Бурятская локализация LXQt

Локализация лёгкого Qt-окружения **LXQt** на бурятский язык (`bxr`).

Используется в **Lubuntu**, Manjaro LXQt и других дистрибутивах для слабых машин.

---

## Компоненты

| Файл | Назначение |
|---|---|
| `lxqt-panel.po` | Панель задач |
| `lxqt-config.po` | Параметры |
| `pcmanfm-qt.po` | Файловый менеджер |
| `qterminal.po` | Терминал |
| `lxqt-session.po` | Сессия / выход |
| `lxqt-runner.po` | Быстрый запуск (Alt+F2) |
| `lxqt-powermanagement.po` | Управление питанием |
| `lxqt-notificationd.po` | Уведомления |
| `lxqt-openssh-askpass.po` | SSH ввод пароля |
| `lxqt-policykit.po` | Запрос прав |
| `lxqt-bxr-master.po` | Мастер-словарь (2632 пары) |

---

## Установка

```bash
cd lxqt-bxr
sudo ./install.sh
```

---

## Активация

### Через терминал (рекомендуется для LXQt)
```bash
sudo localectl set-locale LANG=bxr_RU.UTF-8
```

или в `~/.profile`:
```bash
export LANG=bxr_RU.UTF-8
export LANGUAGE=bxr:ru:en
```

### Через GUI
**Меню → Параметры → Locale** (`lxqt-config-locale`):

Выберите Buryat в списке (если есть в `iso-codes`). Если нет — используйте способ через `~/.profile`.

### Быстрая проверка
```bash
LANGUAGE=bxr:ru:en pcmanfm-qt
```

---

## Особенности LXQt

- **LXQt = Qt + минимализм.** Использует базовые Qt-библиотеки, поэтому при сборе строк хорошо отрабатывают и переводы из `kde-bxr` (особенно общие диалоги Qt).
- **Файловый менеджер** — **PCManFM-Qt** (Qt-версия классического PCManFM).
- **Терминал** — **QTerminal**.
- **Очень мало текста**: LXQt минималистичен, поэтому полная локализация достижима небольшими усилиями.

---

См. также:
- Полная UI-инструкция: `../docs/ui-installation-guide.md`
- Главный README репозитория: `../README.md`
