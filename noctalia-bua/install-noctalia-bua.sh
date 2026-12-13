#!/usr/bin/env bash
# Устанавливает бурятский перевод Noctalia (bua.json) в системный каталог переводов.
# Noctalia 5.x ищет каталоги по пути <datadir>/noctalia/assets/translations/<lang>.json;
# язык "bua" выбирается через [shell] lang = "bua" или из локали bua_RU.UTF-8 (LC_ALL/LC_MESSAGES/LANG).
# Запуск: bash install-noctalia-bua.sh [путь/к/bua.json]   (sudo запросится сам)
set -eo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)/bua.json"
if [ $# -ge 1 ]; then SRC="$1"; fi
DST_DIR=/usr/share/noctalia/assets/translations
if [ "$(id -u)" -ne 0 ]; then exec sudo bash "$0" "$@"; fi
[ -f "$SRC" ] || { echo "Нет файла $SRC"; exit 1; }
[ -f "$DST_DIR/en.json" ] || { echo "Не найден $DST_DIR/en.json — Noctalia 5.x не установлена?"; exit 1; }
python3 -c "import json,sys; json.load(open(sys.argv[1], encoding='utf-8'))" "$SRC" || { echo "bua.json — невалидный JSON"; exit 1; }
if [ -f "$DST_DIR/bua.json" ]; then cp -a "$DST_DIR/bua.json" "$DST_DIR/bua.json.bak-$(date +%Y%m%d-%H%M%S)"; fi
install -m 0644 -o root -g root "$SRC" "$DST_DIR/bua.json"
echo "Установлено: $DST_DIR/bua.json"
echo "Файл не принадлежит пакету noctalia, поэтому обновления пакета его не удалят."
echo "Включить бурятский интерфейс: noctalia-lang.sh bua   (или локаль bua_RU.UTF-8)"
