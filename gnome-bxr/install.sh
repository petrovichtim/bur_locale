#!/bin/bash
# Установка бурятской локали и переводов в GNOME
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
echo "=== 3. Регистрация языка для iso-codes ==="
# GNOME использует iso-codes для отображения списка языков.
# Добавим запись о bxr в кеш — некоторые версии GNOME подхватывают.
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
echo "Для активации:"
echo ""
echo "  Способ 1 (GUI): Настройки → Регион и язык → Язык"
echo "    (если bxr не в списке — используйте способ 2)"
echo ""
echo "  Способ 2 (терминал, для теста):"
echo "    LANGUAGE=bxr:ru:en nautilus"
echo ""
echo "  Способ 3 (постоянно, для пользователя):"
echo "    Добавить в ~/.profile:"
echo "      export LANG=bxr_RU.UTF-8"
echo "      export LANGUAGE=bxr:ru:en"
echo "    Затем выйти и зайти снова."
echo ""
echo "  Способ 4 (системно через AccountsService):"
echo "    sudo localectl set-locale LANG=bxr_RU.UTF-8"
