#!/bin/bash
# Установка бурятской локали и переводов в XFCE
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
echo "=== 3. Регистрация языка ==="
mkdir -p /usr/share/locale/bua
cat > /usr/share/locale/bua/entry.desktop <<EOF
[Locale]
Name=Buryat
Name[bua]=Буряад хэлэн
Name[ru]=Бурятский
Language=bua
Country=RU
EOF

echo ""
echo "=== Готово ==="
echo ""
echo "Для активации:"
echo ""
echo "  Способ 1 (для текущего пользователя):"
echo "    Добавить в ~/.xprofile (или ~/.profile):"
echo "      export LANG=bua_RU.UTF-8"
echo "      export LANGUAGE=bua:ru:en"
echo "    Затем выйти из XFCE и зайти снова."
echo ""
echo "  Способ 2 (быстрый тест):"
echo "    LANGUAGE=bua:ru:en thunar"
echo "    LANGUAGE=bua:ru:en xfce4-panel -r"
echo ""
echo "  Способ 3 (системно):"
echo "    sudo localectl set-locale LANG=bua_RU.UTF-8"
echo ""
echo "Примечание: XFCE подхватывает язык из системного locale при запуске сессии."
echo "После смены языка панель xfce4-panel надо перезапустить:"
echo "    xfce4-panel -r"
