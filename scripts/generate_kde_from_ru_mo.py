#!/usr/bin/env python3
"""
generate_kde_from_ru_mo.py — генерация KDE .po на основе РЕАЛЬНЫХ строк
из системных русских .mo + словаря data/vocabulary.json.

Зачем:
- Файлы, сгенерированные generate_po.py из ручного списка ключей
  (Save, Open, etc.) не подцепляются KDE, потому что реальные msgid
  содержат '&' (горячие клавиши) и msgctxt (контекст).
- Этот скрипт берёт русский .mo (например /usr/share/locale/ru/LC_MESSAGES/dolphin.mo),
  извлекает все msgid + ru_msgstr + msgctxt, и пытается заменить
  ru_msgstr на bxr из vocabulary.json по точному/нормализованному совпадению.

Требования:
    pip install polib

Использование:
    python3 generate_kde_from_ru_mo.py

Результат: kde-bxr/po/*.po (старые перезаписываются, кроме *-master.po).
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
OUT_DIR = ROOT / 'kde-bxr' / 'po'

RU_MO_DIR = Path('/usr/share/locale/ru/LC_MESSAGES')

NOW = datetime.now().strftime("%Y-%m-%d %H:%M%z")

# KDE-компоненты, которые мы хотим перевести
KDE_CANDIDATES = [
    'dolphin', 'ki18n6', 'kxmlgui6', 'kio6', 'kio',
    'kwin', 'kwin_clients', 'kwin_effects',
    'plasma_applet_org.kde.plasma.kicker',
    'plasma_shell_org.kde.plasma.desktop',
    'plasmashell',
    'systemsettings', 'konsole', 'kscreenlocker',
    'powerdevil', 'kglobalaccel', 'kglobalaccel5',
    'kioclient', 'kio_file', 'baloo_file', 'dolphinpart',
    'kdelibs4',
]


def load_dictionary():
    with open(VOCAB_PATH, 'r', encoding='utf-8') as f:
        vocab = json.load(f)
    ru_to_bxr = {}
    for w in vocab['words']:
        k = w['r'].strip().lower()
        if k and w['b'].strip():
            ru_to_bxr.setdefault(k, w['b'].strip())
    for p in vocab['phrases']:
        k = p['r'].strip().lower()
        if k and p['b'].strip():
            ru_to_bxr.setdefault(k, p['b'].strip())
    return ru_to_bxr


def clean_ui(s):
    s = s.replace('&', '').replace('…', '').replace('...', '')
    s = re.sub(r'%\d+|%[a-z]', '', s)
    return re.sub(r'\s+', ' ', s).strip().rstrip(':').rstrip('.')


def capitalize_bxr(s):
    return s[0].upper() + s[1:] if s else s


def find_translation(ru_msgstr, ru_to_bxr):
    if not ru_msgstr:
        return None
    cleaned = clean_ui(ru_msgstr)
    if not cleaned:
        return None
    bxr = ru_to_bxr.get(cleaned.lower())
    if bxr:
        return bxr
    simple = re.sub(r'[^\w\s]', '', cleaned).strip()
    return ru_to_bxr.get(simple.lower())


def match_newlines(msgid, msgstr):
    """Синхронизирует leading и trailing \\n у msgid и msgstr."""
    if msgid.startswith('\n') and not msgstr.startswith('\n'):
        msgstr = '\n' + msgstr
    elif not msgid.startswith('\n') and msgstr.startswith('\n'):
        msgstr = msgstr.lstrip('\n')
    if msgid.endswith('\n') and not msgstr.endswith('\n'):
        msgstr = msgstr + '\n'
    elif not msgid.endswith('\n') and msgstr.endswith('\n'):
        msgstr = msgstr.rstrip('\n')
    return msgstr


def make_metadata(component):
    return {
        'Project-Id-Version': component,
        'POT-Creation-Date': NOW,
        'PO-Revision-Date': NOW,
        'Last-Translator': 'Buryat Translation Team',
        'Language-Team': 'Buryat',
        'Language': 'bxr',
        'MIME-Version': '1.0',
        'Content-Type': 'text/plain; charset=UTF-8',
        'Content-Transfer-Encoding': '8bit',
        'Plural-Forms': 'nplurals=2; plural=(n != 1);',
    }


def main():
    if not RU_MO_DIR.exists():
        print(f"ОШИБКА: не найден {RU_MO_DIR}")
        print("Нужны установленные русские переводы KDE.")
        return

    ru_to_bxr = load_dictionary()
    print(f'Словарь ru→bxr: {len(ru_to_bxr)} записей')

    existing = [c for c in KDE_CANDIDATES if (RU_MO_DIR / f'{c}.mo').exists()]
    print(f'Найдено .mo: {len(existing)}')

    # Очистим старые .po (кроме мастера)
    for old in OUT_DIR.glob('*.po'):
        if 'master' not in old.stem:
            old.unlink()

    total = 0
    for comp in existing:
        mo_path = RU_MO_DIR / f'{comp}.mo'
        try:
            entries = list(polib.mofile(mo_path))
        except Exception as e:
            print(f'  ✗ {comp}: {e}')
            continue

        new_po = polib.POFile()
        new_po.metadata = make_metadata(comp)

        matched = 0
        for entry in entries:
            if not entry.msgid or not entry.msgstr:
                continue
            if entry.msgid_plural:
                continue  # плюральные формы пока пропускаем
            bxr = find_translation(entry.msgstr, ru_to_bxr)
            if not bxr:
                continue
            # Капитализация по примеру msgid
            first = entry.msgid.lstrip('&\n ').lstrip()
            if first and first[0].isupper():
                bxr = capitalize_bxr(bxr)
            # Синхронизация \n
            bxr = match_newlines(entry.msgid, bxr)
            new_po.append(polib.POEntry(
                msgid=entry.msgid,
                msgstr=bxr,
                msgctxt=entry.msgctxt,
            ))
            matched += 1

        if matched > 0:
            out = OUT_DIR / f'{comp}.po'
            new_po.save(str(out))
            # Валидация
            r = subprocess.run(['msgfmt', '--check', str(out), '-o', '/tmp/t.mo'],
                             capture_output=True, text=True)
            status = '✓' if r.returncode == 0 else '✗'
            print(f'  {status} {comp}.po — {matched} строк')
            if r.returncode != 0:
                print(f'    {r.stderr.strip()[:200]}')
            total += matched

    if Path('/tmp/t.mo').exists():
        os.unlink('/tmp/t.mo')
    print(f'\nИтого: {total} строк переведено')
    print('\nПрименение:')
    print('  sudo ./kde-bxr/compile.sh')
    print('  pkill -f dolphin; sleep 1; LANGUAGE=bxr:ru:en dolphin &')


if __name__ == '__main__':
    main()
