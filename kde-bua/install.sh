#!/bin/bash
# Установка бурятской локали и переводов в KDE Plasma
set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

if [ "$EUID" -ne 0 ]; then
    echo "Требуются права root. Запустите: sudo $0"
    exit 1
fi

# Миграция: до декабря 2026 проект ставился под кодом bxr. Upstream (CLDR,
# glibc) использует код макроязыка bua, поэтому старую установку убираем.
rm -rf /usr/share/locale/bxr
rm -f /usr/share/i18n/locales/bxr_RU
sed -i '/^bxr_RU/d' /etc/locale.gen 2>/dev/null || true

echo "=== 1. Установка locale bua_RU ==="
cp "$SCRIPT_DIR/locale/bua_RU" /usr/share/i18n/locales/bua_RU

if ! grep -q "^bua_RU.UTF-8" /etc/locale.gen 2>/dev/null; then
    echo "bua_RU.UTF-8 UTF-8" >> /etc/locale.gen
fi

locale-gen
echo "locale bua_RU.UTF-8 сгенерирован"

echo ""
echo "=== 2. Компиляция .po → .mo ==="
bash "$SCRIPT_DIR/compile.sh"

echo ""
echo "=== 3. Регистрация языка в /usr/share/locale/bua/ ==="
mkdir -p /usr/share/locale/bua

# ВАЖНО: НЕ ставим kf6_entry.desktop!
# Plasma 6 KCM Region&Language использует QLocale из Qt для определения имени
# языка. Qt 6 НЕ знает код 'bua' (отсутствует в QLocale::Language enum), и
# возвращает C/POSIX → в списке появляется фантомный пункт «C».
# Поэтому файл с метаданными не помогает, а вредит.

# Удаляем если был от предыдущей установки
rm -f /usr/share/locale/bua/kf6_entry.desktop
rm -f /usr/share/locale/bua/kf5_entry.desktop
rm -f /usr/share/locale/bua/entry.desktop

echo ""
echo "=== 4. Настройка plasma-localerc пользователя ==="
if [ -n "$SUDO_USER" ]; then
    USER_HOME=$(eval echo ~"$SUDO_USER")
    LOCALE_RC="$USER_HOME/.config/plasma-localerc"

    # Не перезаписываем существующий файл — добавляем только Translations
    if [ -f "$LOCALE_RC" ]; then
        if grep -q "^\[Translations\]" "$LOCALE_RC"; then
            echo "  В $LOCALE_RC уже есть [Translations]. Проверьте вручную:"
            grep -A1 "^\[Translations\]" "$LOCALE_RC"
        else
            sudo -u "$SUDO_USER" tee -a "$LOCALE_RC" > /dev/null <<EOF

[Translations]
LANGUAGE=bua:ru:en
EOF
            echo "  ✓ В $LOCALE_RC добавлено [Translations] LANGUAGE=bua:ru:en"
        fi
    else
        sudo -u "$SUDO_USER" mkdir -p "$USER_HOME/.config"
        sudo -u "$SUDO_USER" tee "$LOCALE_RC" > /dev/null <<EOF
[Formats]
LANG=ru_RU.UTF-8

[Translations]
LANGUAGE=bua:ru:en
EOF
        echo "  ✓ Создан $LOCALE_RC с LANGUAGE=bua:ru:en"
    fi
fi

echo ""
echo "=== 5. Пересборка кеша KDE (ksycoca6) ==="
if [ -n "$SUDO_USER" ]; then
    sudo -u "$SUDO_USER" rm -rf "/home/$SUDO_USER/.cache/ksycoca6"* 2>/dev/null || true
    sudo -u "$SUDO_USER" kbuildsycoca6 2>/dev/null || true
    echo "  ✓ ksycoca6 пересобран для $SUDO_USER"
fi

echo ""
echo "=== Готово ==="
echo ""
echo "⚠ Важно: Qt 6 не знает кода 'bua', поэтому в Параметрах системы"
echo "   → Регион и язык → Язык бурятский НЕ появится в списке."
echo "   Это ограничение Qt — мы обходим его через plasma-localerc."
echo ""
echo "Для активации:"
echo "  1. Выйдите из сессии Plasma (Выход → Завершить сеанс)"
echo "  2. Войдите заново"
echo "  3. Переводы должны примениться автоматически"
echo ""
echo "Для быстрого теста БЕЗ перелогина:"
echo "  pkill dolphin; sleep 1; LANGUAGE=bua:ru:en dolphin &"
echo ""
echo "Покрытие переводов сейчас: ~12% (gettext откатывается на ru для остального)."
