#!/usr/bin/env bash
# Переключает язык интерфейса Noctalia: bua | ru | en | auto (по локали).
# Меняет только ключ [shell] lang в ~/.config/noctalia/config.toml (с резервной копией).
# Noctalia перечитывает config.toml на лету; если язык не сменился — перезапустите noctalia.
set -eo pipefail
L="$1"
case "$L" in bua|ru|en|auto) ;; *) echo "Использование: $0 bua|ru|en|auto"; exit 1;; esac
[ "$L" = auto ] && L=""
CFGDIR="$XDG_CONFIG_HOME"; [ -z "$CFGDIR" ] && CFGDIR="$HOME/.config"
CFG="$CFGDIR/noctalia/config.toml"
mkdir -p "$(dirname "$CFG")"; touch "$CFG"
cp -a "$CFG" "$CFG.bak-$(date +%Y%m%d-%H%M%S)"
python3 - "$CFG" "$L" <<'PY'
import re, sys
path, lang = sys.argv[1], sys.argv[2]
lines = open(path, encoding='utf-8').read().splitlines()
out, in_shell, done = [], False, False
for ln in lines:
    m = re.match(r'\s*\[([^\]]+)\]\s*$', ln)
    if m:
        if in_shell and not done:
            out.append('lang = "%s"' % lang); done = True
        in_shell = m.group(1).strip() == 'shell'
    elif in_shell and re.match(r'\s*lang\s*=', ln):
        if not done:
            out.append('lang = "%s"' % lang); done = True
        continue
    out.append(ln)
if in_shell and not done:
    out.append('lang = "%s"' % lang); done = True
if not done:
    out += ['', '[shell]', 'lang = "%s"' % lang]
open(path, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
PY
echo "Noctalia: lang = \"$L\" записано в $CFG"
