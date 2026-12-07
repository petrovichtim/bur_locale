#!/bin/bash
# Установка бурятской локали и переводов в Cinnamon (Linux Mint)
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
echo "  Способ 1 (через GUI):"
echo "    Меню → Параметры → Параметры языка"
echo "    или: cinnamon-settings region"
echo "    Затем кнопка «Добавить язык» → выбрать Buryat → переместить в начало списка."
echo ""
echo "  Способ 2 (системно):"
echo "    sudo localectl set-locale LANG=bua_RU.UTF-8"
echo ""
echo "  Способ 3 (для пользователя, ~/.profile):"
echo "    echo 'export LANG=bua_RU.UTF-8' >> ~/.profile"
echo "    echo 'export LANGUAGE=bua:ru:en' >> ~/.profile"
echo ""
echo "После — выйти и зайти заново в Cinnamon."
echo "Для быстрой проверки одной программы:"
echo "  LANGUAGE=bua:ru:en nemo"
