#!/bin/bash
# Установка бурятской локали и переводов в Budgie (Solus / Ubuntu Budgie)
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
echo "=== 3. Регистрация языка ==="
mkdir -p /usr/share/locale/bxr
cat > /usr/share/locale/bxr/entry.desktop <<EOF
[Locale]
Name=Buryat
Name[bxr]=Буряад хэлэн
Name[ru]=Бурятский
Language=bxr
Country=RU
EOF

echo ""
echo "=== Готово ==="
echo ""
echo "Budgie использует GNOME-инфраструктуру для языка. Способы активации:"
echo ""
echo "  Способ 1 (через GUI):"
echo "    Budgie Settings → Language and Region"
echo "    или: budgie-control-center region"
echo ""
echo "  Способ 2 (системно):"
echo "    sudo localectl set-locale LANG=bxr_RU.UTF-8"
echo ""
echo "  Способ 3 (для пользователя, ~/.profile):"
echo "    echo 'export LANG=bxr_RU.UTF-8' >> ~/.profile"
echo "    echo 'export LANGUAGE=bxr:ru:en' >> ~/.profile"
echo ""
echo "После — выйти и зайти заново в Budgie."
echo "Для быстрой проверки одной программы:"
echo "  LANGUAGE=bxr:ru:en nautilus"
