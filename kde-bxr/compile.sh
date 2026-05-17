#!/bin/bash
# Компиляция .po → .mo
set -e

LOCALE="bxr"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PO_DIR="$SCRIPT_DIR/po"
MO_DIR="/usr/share/locale/$LOCALE/LC_MESSAGES"

if [ "$EUID" -ne 0 ]; then
    echo "Требуются права root. Запустите: sudo $0"
    exit 1
fi

echo "Компилирую .po файлы в $MO_DIR ..."
mkdir -p "$MO_DIR"

for po in "$PO_DIR"/*.po; do
    name=$(basename "$po" .po)
    [ "$name" = "kde-bxr-master" ] && continue
    echo "  -> $name.mo"
    msgfmt "$po" -o "$MO_DIR/$name.mo"
done

# Мастер-файл копируется как kdelibs4-fallback
if [ -f "$PO_DIR/kde-bxr-master.po" ]; then
    echo "  -> kde-bxr-master.mo (мастер-словарь)"
    msgfmt "$PO_DIR/kde-bxr-master.po" -o "$MO_DIR/kde-bxr-master.mo"
fi

echo "Готово."
