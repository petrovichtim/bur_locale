#!/bin/bash
# Установка бурятской локали и переводов в KDE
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
echo "=== 3. Регистрация языка в KDE ==="
mkdir -p /usr/share/locale/bxr
cat > /usr/share/locale/bxr/entry.desktop <<EOF
[KCM Locale]
Name=Buryat
Name[bxr]=Буряад хэлэн
Name[ru]=Бурятский
Language=bxr
Country=RU
EOF

echo ""
echo "=== Готово ==="
echo ""
echo "Для активации:"
echo "  1. Параметры системы → Региональные параметры → Язык"
echo "  2. Или через переменные:"
echo "     export LANG=bxr_RU.UTF-8"
echo "     export LANGUAGE=bxr"
echo ""
echo "Проверка:"
echo "  LANGUAGE=bxr dolphin"
