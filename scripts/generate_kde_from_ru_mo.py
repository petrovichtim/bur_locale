#!/usr/bin/env python3
"""
generate_kde_from_ru_mo.py — генерация .po на основе РЕАЛЬНЫХ строк
из системных русских .mo + словаря + MS-глоссария.

Использует 4-уровневый алгоритм матчинга:
  1. Прямой English → Buryat (из en_bua_dict.json — MS Glossary)
  2. Через русский: ru_msgstr → Buryat (из vocabulary.json)
  3. Пословный перевод английской фразы
  4. Пословный перевод русской фразы

Также:
  - Сохраняет msgctxt (контекст KDE: i18nc)
  - Обрабатывает плюральные формы
  - Капитализирует msgstr по примеру msgid
  - Синхронизирует leading/trailing \\n

Текущее покрытие на стандартной KDE Plasma 6:
  KDE-компоненты:  ~23% (1016 строк)
  GTK (gnome):     ~18% (854 строки)
  Общее улучшение vs v1: x2 (с 12% до 23%)

Требования: pip install polib
Использование: python3 generate_kde_from_ru_mo.py
"""
import json
import re
import subprocess
import os
from pathlib import Path
from datetime import datetime

try:
    import polib
except ImportError:
    print("ОШИБКА: требуется polib. Установите: pip install polib")
    raise

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent
VOCAB_PATH = ROOT / 'data' / 'vocabulary.json'
EN_BUA_PATH = ROOT / 'data' / 'en_bua_dict.json'
RU_MO_DIR = Path('/usr/share/locale/ru/LC_MESSAGES')
NOW = datetime.now().strftime("%Y-%m-%d %H:%M%z")

# Компоненты для каждого DE
DE_COMPONENTS = {
    'kde-bua': ['dolphin', 'ki18n6', 'kxmlgui6', 'kio6', 'kio', 'kwin',
                'plasma_applet_org.kde.plasma.kicker',
                'plasma_shell_org.kde.plasma.desktop', 'systemsettings',
                'konsole', 'kscreenlocker', 'powerdevil', 'kglobalaccel',
                'kioclient'],
    'gnome-bua': ['gnome-shell', 'nautilus', 'gnome-control-center',
                  'gnome-terminal', 'mutter', 'gnome-session', 'gedit',
                  'gtk30', 'gtk40', 'glib20', 'eog', 'evince'],
    'xfce-bua': ['xfce4-panel', 'xfwm4', 'thunar', 'xfce4-settings',
                 'xfce4-terminal', 'xfce4-session', 'mousepad'],
    'cinnamon-bua': ['cinnamon', 'nemo', 'cinnamon-control-center',
                     'cinnamon-session', 'cinnamon-screensaver',
                     'muffin', 'xed'],
    'mate-bua': ['mate-panel', 'marco', 'caja', 'mate-control-center',
                 'mate-terminal', 'mate-session-manager', 'pluma'],
    'lxqt-bua': ['lxqt-panel', 'lxqt-config', 'pcmanfm-qt', 'qterminal',
                 'lxqt-session', 'lxqt-runner'],
    'budgie-bua': ['budgie-desktop', 'budgie-control-center',
                   'gnome-terminal', 'mutter'],
}

# Ручные UI-термины (приоритет над автоматическими)
MANUAL_EN = {
    'save': 'Хадагалха', 'save as': 'Гэжэ хадагалха',
    'open': 'Нээхэ', 'close': 'Хааха', 'cut': 'Хайшалха',
    'copy': 'Хуулаха', 'paste': 'Оруулха', 'delete': 'Усадхаха',
    'remove': 'Арилгаха', 'cancel': 'Болилго', 'ok': 'ОК',
    'yes': 'Тиимэ', 'no': 'Үгы', 'apply': 'Хэрэглэхэ',
    'help': 'Туһаламжа', 'new': 'Шэнэ', 'edit': 'Заһабари',
    'view': 'Үзүүлгэ', 'file': 'Файл', 'folder': 'Хабтаһан',
    'go': 'Шэглэн ошолго', 'tools': 'Зэбсэгүүд',
    'settings': 'Тааралдуулга', 'preferences': 'Тааралдуулганууд',
    'properties': 'Шанарнууд', 'about': 'Тухай', 'exit': 'Гараха',
    'quit': 'Гараха', 'back': 'Урдандаа', 'forward': 'Урагшаа',
    'next': 'Саашань', 'previous': 'Урдахи', 'refresh': 'Шэнэлхэ',
    'search': 'Бэдэрэлгэ', 'find': 'Бэдэрхэ', 'replace': 'Һэлгэхэ',
    'print': 'Хэблэхэ', 'undo': 'Болюулха', 'redo': 'Дахин хэхэ',
    'window': 'Сонхо', 'menu': 'Меню', 'error': 'Алдуу',
    'warning': 'Анхааралга', 'information': 'Мэдээсэл',
    'name': 'Нэрэ', 'type': 'Янза', 'size': 'Хэмжээ',
    'date': 'Үдэр', 'time': 'Саг', 'home': 'Гэр',
    'desktop': 'Ажалай шэрээ', 'trash': 'Хогой саба',
    'bookmarks': 'Тэмдэгнүүд', 'add': 'Нэмэхэ',
    'rename': 'Нэрэ һэлгэхэ', 'create': 'Бүтээхэ',
    'move': 'Шэлжүүлхэ', 'browse': 'Үзэхэ', 'select': 'Шэлэхэ',
    'show': 'Харуулха', 'hide': 'Нюуха', 'connect': 'Холбохо',
    "don't remind me again": 'Дахин бү һануулагты',
}


def is_clean(bua):
    """Отсеивает «мусорные» переводы со множественными вариантами."""
    if not bua:
        return False
    if bua.count(',') >= 2:
        return False
    if re.search(r',\s*\w+,\s*\w+', bua):
        return False
    if ' - ' in bua:
        return False
    return True


def load_dictionaries():
    with open(VOCAB_PATH, 'r', encoding='utf-8') as f:
        vocab = json.load(f)
    with open(EN_BUA_PATH, 'r', encoding='utf-8') as f:
        en_list = json.load(f)

    ru_to_bua = {}
    for w in vocab['words']:
        k = w['r'].strip().lower()
        if k and is_clean(w['b']):
            ru_to_bua.setdefault(k, w['b'].strip())
    for p in vocab['phrases']:
        k = p['r'].strip().lower()
        if k and is_clean(p['b']):
            ru_to_bua.setdefault(k, p['b'].strip())

    en_to_bua = {}
    for item in en_list:
        en = item['en'].strip().lower()
        if en and is_clean(item['bua']):
            en_to_bua.setdefault(en, item['bua'].strip())
    for k, v in MANUAL_EN.items():
        en_to_bua[k.lower()] = v

    return ru_to_bua, en_to_bua


def clean(s):
    if not s:
        return ''
    s = s.replace('&', '').replace('…', '').replace('...', '')
    s = re.sub(r'%\d+|%[a-z]', '', s)
    return re.sub(r'\s+', ' ', s).strip().rstrip('.,;:!?').strip()


def cap_first(s):
    return s[0].upper() + s[1:] if s else s


def find_direct(en, en_to_bua):
    if not en:
        return None
    c = clean(en).lower()
    if not c:
        return None
    return en_to_bua.get(c) or en_to_bua.get(re.sub(r'[^\w\s]', '', c).strip())


def find_via_ru(ru, ru_to_bua):
    if not ru:
        return None
    c = clean(ru).lower()
    if not c:
        return None
    return ru_to_bua.get(c) or ru_to_bua.get(re.sub(r'[^\w\s]', '', c).strip())


def translate_words(text, lookup):
    if not text:
        return None
    c = clean(text)
    if not c:
        return None
    words = c.split()
    if not (2 <= len(words) <= 5):
        return None
    out = []
    for w in words:
        wc = w.lower().strip('.,;:!?()[]"\'')
        tr = lookup.get(wc)
        if not tr:
            return None
        out.append(tr)
    return ' '.join(out)


def find_translation(en, ru, en_to_bua, ru_to_bua):
    return (find_direct(en, en_to_bua) or
            find_via_ru(ru, ru_to_bua) or
            translate_words(en, en_to_bua) or
            translate_words(ru, ru_to_bua))


def match_newlines(a, b):
    if a.startswith('\n') and not b.startswith('\n'):
        b = '\n' + b
    elif not a.startswith('\n') and b.startswith('\n'):
        b = b.lstrip('\n')
    if a.endswith('\n') and not b.endswith('\n'):
        b = b + '\n'
    elif not a.endswith('\n') and b.endswith('\n'):
        b = b.rstrip('\n')
    return b


def make_metadata(component):
    return {
        'Project-Id-Version': component,
        'POT-Creation-Date': NOW,
        'PO-Revision-Date': NOW,
        'Last-Translator': 'Buryat Translation Team',
        'Language-Team': 'Buryat',
        'Language': 'bua',
        'MIME-Version': '1.0',
        'Content-Type': 'text/plain; charset=UTF-8',
        'Content-Transfer-Encoding': '8bit',
        'Plural-Forms': 'nplurals=2; plural=(n != 1);',
    }


def process_de(de_name, components, ru_to_bua, en_to_bua, all_ru):
    de_path = ROOT / de_name / 'po'
    de_path.mkdir(parents=True, exist_ok=True)
    for old in de_path.glob('*.po'):
        if 'master' not in old.stem:
            old.unlink()

    total = seen = 0
    files = 0
    for comp in components:
        if comp not in all_ru:
            continue
        try:
            entries = list(polib.mofile(RU_MO_DIR / f'{comp}.mo'))
        except Exception:
            continue

        po = polib.POFile()
        po.metadata = make_metadata(comp)
        matched = local_seen = 0

        for e in entries:
            if not e.msgid or not e.msgstr:
                continue
            if e.msgid_plural:
                local_seen += 1
                ps = e.msgstr_plural.get(0, '') if e.msgstr_plural else ''
                bua = find_translation(e.msgid, ps, en_to_bua, ru_to_bua)
                if bua:
                    first = e.msgid.lstrip('&\n ').lstrip()
                    if first and first[0].isupper():
                        bua = cap_first(bua)
                    po.append(polib.POEntry(
                        msgid=e.msgid, msgid_plural=e.msgid_plural,
                        msgstr_plural={0: bua, 1: bua},
                        msgctxt=e.msgctxt,
                    ))
                    matched += 1
                continue
            local_seen += 1
            bua = find_translation(e.msgid, e.msgstr, en_to_bua, ru_to_bua)
            if not bua:
                continue
            first = e.msgid.lstrip('&\n ').lstrip()
            if first and first[0].isupper():
                bua = cap_first(bua)
            bua = match_newlines(e.msgid, bua)
            po.append(polib.POEntry(
                msgid=e.msgid, msgstr=bua, msgctxt=e.msgctxt,
            ))
            matched += 1

        if matched > 0:
            out = de_path / f'{comp}.po'
            po.save(str(out))
            r = subprocess.run(
                ['msgfmt', '--check', str(out), '-o', '/tmp/t.mo'],
                capture_output=True, text=True,
            )
            if r.returncode == 0:
                pct = matched * 100 // local_seen if local_seen else 0
                print(f'  ✓ {comp}.po — {matched}/{local_seen} ({pct}%)')
                total += matched
                seen += local_seen
                files += 1

    if seen > 0:
        pct = total * 100 // seen
        print(f'  ИТОГО {de_name}: {total}/{seen} ({pct}%) — {files} файлов')
    return total, seen


def main():
    if not RU_MO_DIR.exists():
        print(f"ОШИБКА: не найден {RU_MO_DIR}")
        return

    ru_to_bua, en_to_bua = load_dictionaries()
    print(f'Словари: ru_to_bua={len(ru_to_bua)}, en_to_bua={len(en_to_bua)}')

    all_ru = {f.stem for f in RU_MO_DIR.glob('*.mo')}
    print(f'Доступно русских .mo: {len(all_ru)}\n')

    grand_total = grand_seen = 0
    for de, comps in DE_COMPONENTS.items():
        if not (ROOT / de).exists():
            continue
        print(f'=== {de} ===')
        t, s = process_de(de, comps, ru_to_bua, en_to_bua, all_ru)
        grand_total += t
        grand_seen += s
        print()

    if Path('/tmp/t.mo').exists():
        os.unlink('/tmp/t.mo')

    if grand_seen > 0:
        pct = grand_total * 100 // grand_seen
        print(f'=== ОБЩИЙ ИТОГ: {grand_total}/{grand_seen} ({pct}%) ===')


if __name__ == '__main__':
    main()
