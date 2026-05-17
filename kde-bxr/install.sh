#!/bin/bash
# Установка бурятской локали и переводов в KDE Plasma
set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

if [ "$EUID" -ne 0 ]; then
    echo "Требуются права root. Запустите: sudo $0"
    exit 1
fi

echo "=== 1. Установка locale bxr_RU ==="
cp "$SCRIPT_DIR/locale/bxr_RU" /usr/share/i18n/locales/bxr_RU

if ! grep -q "^bxr_RU.UTF-8" /etc/locale.gen 2>/dev/null; then
    echo "bxr_RU.UTF-8 UTF-8" >> /etc/locale.gen
fi

locale-gen
echo "locale bxr_RU.UTF-8 сгенерирован"

echo ""
echo "=== 2. Компиляция .po → .mo ==="
bash "$SCRIPT_DIR/compile.sh"

echo ""
echo "=== 3. Регистрация языка в KDE Frameworks ==="
mkdir -p /usr/share/locale/bxr

# Метаданные языка для KCM Locale (нужны для отображения в Параметрах системы)
if [ -f "$SCRIPT_DIR/locale/kf6_entry.desktop" ]; then
    cp "$SCRIPT_DIR/locale/kf6_entry.desktop" /usr/share/locale/bxr/kf6_entry.desktop
    cp "$SCRIPT_DIR/locale/kf5_entry.desktop" /usr/share/locale/bxr/kf5_entry.desktop 2>/dev/null || true
    echo "  ✓ kf6_entry.desktop"
fi

# Старый формат entry.desktop для обратной совместимости
cat > /usr/share/locale/bxr/entry.desktop <<EOF
[KCM Locale]
Name=Buryat
Name[bxr]=Буряад хэлэн
Name[ru]=Бурятский
Language=bxr
Country=RU
EOF
echo "  ✓ entry.desktop"

echo ""
echo "=== 4. Пересборка кеша KDE (ksycoca) ==="
# Запускаем от имени пользователя, не root
if [ -n "$SUDO_USER" ]; then
    sudo -u "$SUDO_USER" rm -rf "/home/$SUDO_USER/.cache/ksycoca6"* 2>/dev/null || true
    sudo -u "$SUDO_USER" kbuildsycoca6 2>/dev/null || true
    echo "  ✓ ksycoca6 пересобран для $SUDO_USER"
fi

echo ""
echo "=== Готово ==="
echo ""
echo "Активация:"
echo ""
echo "  1. GUI: Параметры системы → Региональные параметры → Язык"
echo "     Кнопка «Добавить языки» → выбрать Buryat"
echo ""
echo "  2. Через файл (рекомендуется): ~/.config/plasma-localerc"
echo "     [Translations]"
echo "     LANGUAGE=bxr:ru:en"
echo ""
echo "  3. Терминал (для теста одного приложения):"
echo "     LANGUAGE=bxr:ru:en dolphin &"
echo ""
echo "После смены — выйти из сессии Plasma и зайти заново."
echo "Покрытие переводов сейчас: ~12% (KDE откатывается на ru для остального)."
