#!/usr/bin/env python3
"""
merge_results.py — собирает заполненные переводчиками xlsx обратно в MASTER.

Использование:
    1. Положите присланные файлы переводчиков в translators/входящие/
       (имена могут быть любыми, главное чтобы это были xlsx с колонкой ID)
    2. Запустите: python3 merge_results.py
    3. Скрипт обновит MASTER.xlsx и сгенерирует:
       - translators/output/MASTER_обновлён.xlsx
       - translators/output/новые_переводы.json (для vocabulary.json)
       - translators/output/проверены.tsv (статусы из «Проверить переводы»)

Требует: pip install openpyxl
"""
import json
import re
from pathlib import Path
from collections import defaultdict
import openpyxl

SCRIPT_DIR = Path(__file__).resolve().parent
INCOMING = SCRIPT_DIR / 'входящие'
OUTPUT = SCRIPT_DIR / 'output'
MASTER_PATH = SCRIPT_DIR / 'MASTER.xlsx'


def parse_translator_file(path):
    """Парсит файл переводчика, возвращает {id: dict с заполненными данными}."""
    wb = openpyxl.load_workbook(path, data_only=True)
    result = {}

    for sheet_name in wb.sheetnames:
        if sheet_name == 'Инструкции':
            continue
        ws = wb[sheet_name]
        headers = [c.value for c in ws[1]]
        if not headers or 'ID' not in headers:
            continue

        col_id = headers.index('ID')
        col_ru = headers.index('Русский') if 'Русский' in headers else None

        # Какой режим — «Требуют перевода» или «Проверить»
        is_check = 'Статус' in headers
        if is_check:
            col_bxr = headers.index('Текущий бурятский')
            col_status = headers.index('Статус')
            col_fix = headers.index('Исправленный перевод')
            col_comment = headers.index('Комментарий') if 'Комментарий' in headers else None
        else:
            col_bxr = headers.index('Бурятский (заполнить)')
            col_comment = headers.index('Комментарий') if 'Комментарий' in headers else None

        for row in ws.iter_rows(min_row=2, values_only=True):
            if not row or not row[col_id]:
                continue
            row_id = str(row[col_id]).strip()
            ru = row[col_ru] if col_ru is not None else ''

            if is_check:
                status = (row[col_status] or '').strip() if row[col_status] else ''
                fix = (row[col_fix] or '').strip() if row[col_fix] else ''
                comment = (row[col_comment] or '').strip() if col_comment is not None and row[col_comment] else ''
                if status or fix:
                    result[row_id] = {
                        'mode': 'check', 'ru': ru,
                        'status': status, 'fix': fix,
                        'comment': comment, 'source': path.name,
                    }
            else:
                bxr = (row[col_bxr] or '').strip() if row[col_bxr] else ''
                comment = (row[col_comment] or '').strip() if col_comment is not None and row[col_comment] else ''
                if bxr and bxr != '?':
                    result[row_id] = {
                        'mode': 'new', 'ru': ru,
                        'bxr': bxr, 'comment': comment, 'source': path.name,
                    }
    return result


def main():
    OUTPUT.mkdir(exist_ok=True)
    INCOMING.mkdir(exist_ok=True)

    if not MASTER_PATH.exists():
        print(f"ОШИБКА: не найден {MASTER_PATH}")
        return

    incoming_files = list(INCOMING.glob('*.xlsx'))
    if not incoming_files:
        print(f"Нет файлов в {INCOMING}.")
        print("Положите туда заполненные xlsx и перезапустите.")
        return

    # Парсим всё что прислали
    all_results = {}
    conflicts = []
    for f in incoming_files:
        print(f"  Читаю: {f.name}")
        try:
            r = parse_translator_file(f)
            for rid, data in r.items():
                if rid in all_results:
                    conflicts.append((rid, all_results[rid], data))
                all_results[rid] = data
        except Exception as e:
            print(f"    Ошибка: {e}")

    print(f"\nВсего заполнено: {len(all_results)}")
    if conflicts:
        print(f"⚠ Конфликтов (одна строка в разных файлах): {len(conflicts)}")
        for rid, a, b in conflicts[:5]:
            print(f"  {rid}: «{a['source']}» vs «{b['source']}»")

    # Обновляем MASTER
    wb = openpyxl.load_workbook(MASTER_PATH)
    ws = wb.active
    headers = [c.value for c in ws[1]]
    col_id = headers.index('ID')
    col_bxr = headers.index('Текущий бурятский')
    col_status = headers.index('Статус')
    col_fix = headers.index('Исправленный')
    col_comment = headers.index('Комментарий')

    updated = 0
    new_translations = []
    statuses = []

    for row_idx in range(2, ws.max_row + 1):
        rid = ws.cell(row_idx, col_id + 1).value
        if not rid: continue
        rid = str(rid).strip()
        if rid not in all_results: continue

        data = all_results[rid]
        ru = ws.cell(row_idx, headers.index('Русский') + 1).value
        en = ws.cell(row_idx, headers.index('English') + 1).value

        if data['mode'] == 'new':
            ws.cell(row_idx, col_bxr + 1, data['bxr'])
            ws.cell(row_idx, col_status + 1, 'Готово')
            if data.get('comment'):
                ws.cell(row_idx, col_comment + 1, data['comment'])
            new_translations.append({
                'id': rid, 'en': en, 'ru': ru, 'bxr': data['bxr'],
                'comment': data.get('comment', ''),
            })
        else:
            ws.cell(row_idx, col_status + 1, data['status'])
            if data.get('fix'):
                ws.cell(row_idx, col_fix + 1, data['fix'])
            if data.get('comment'):
                ws.cell(row_idx, col_comment + 1, data['comment'])
            statuses.append({
                'id': rid, 'ru': ru, 'status': data['status'],
                'fix': data.get('fix', ''), 'comment': data.get('comment', ''),
            })
        updated += 1

    print(f"\nОбновлено строк в MASTER: {updated}")
    print(f"  Новых переводов: {len(new_translations)}")
    print(f"  Проверок (со статусом): {len(statuses)}")

    # Сохранение
    out_master = OUTPUT / 'MASTER_обновлён.xlsx'
    wb.save(out_master)
    print(f"\n✓ {out_master}")

    if new_translations:
        out_new = OUTPUT / 'новые_переводы.json'
        with open(out_new, 'w', encoding='utf-8') as f:
            json.dump(new_translations, f, ensure_ascii=False, indent=2)
        print(f"✓ {out_new}")

    if statuses:
        out_stat = OUTPUT / 'проверены.tsv'
        with open(out_stat, 'w', encoding='utf-8') as f:
            f.write('id\tru\tstatus\tfix\tcomment\n')
            for s in statuses:
                f.write(f"{s['id']}\t{s['ru']}\t{s['status']}\t{s['fix']}\t{s['comment']}\n")
        print(f"✓ {out_stat}")

    print("\nГотово. Следующий шаг:")
    print("  1. Проверьте output/новые_переводы.json")
    print("  2. Импортируйте их в data/vocabulary.json")
    print("  3. Запустите scripts/generate_kde_from_ru_mo.py для перегенерации .po")


if __name__ == '__main__':
    main()
