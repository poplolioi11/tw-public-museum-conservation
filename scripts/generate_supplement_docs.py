#!/usr/bin/env python3
"""Generate public scope/type documentation from five public supplement JSON files.

Only the five named inputs are read. No source originals or private review files
are consulted. Classification maps are explicit; unknown values stay unclassified.
"""
from __future__ import annotations
import argparse
import collections
import hashlib
import json
from pathlib import Path

LAYERS = {
    'public_followup': '公立館及相關典藏補查',
    'private_artist_museums': '私立藝術／典藏館',
    'private_university_museums': '私立大學館／典藏中心',
    'private_university_other_museums': '私立大學其他博物館',
    'art_center_scope_candidates': '名稱與範圍候選',
}
RECORD_FLAGS = ('default_aggregation_allowed', 'cross_museum_comparable',
                'annual_year_quantity_eligible', 'human_verified')
OUTPUT_NAMES = ('EXPANSION_V023.md', 'SUPPLEMENT_ACTION_CLASSES.md',
                'supplement-doc-stats.json')

def canonical_hash(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                          separators=(',', ':')).encode()).hexdigest()

def escape(value):
    return str(value).replace('|', '\\|').replace('\r', ' ').replace('\n', ' ')

def table(headers, rows):
    return '\n'.join(['|' + '|'.join(headers) + '|',
                     '|' + '|'.join('---' for _ in headers) + '|'] +
                    ['|' + '|'.join(escape(v) for v in row) + '|' for row in rows])

def load_inputs(input_dir, config_dir):
    baseline = json.loads((config_dir / 'baseline_v022.json').read_text(encoding='utf-8'))
    display = json.loads((config_dir / 'action_class_display_map.json').read_text(encoding='utf-8'))
    profiles = json.loads((config_dir / 'institution_display_notes.json').read_text(encoding='utf-8'))
    data, snapshots, seen = {}, {}, set()
    for layer in LAYERS:
        path = input_dir / (layer + '.json')
        raw = path.read_bytes()
        snapshots[path.name] = hashlib.sha256(raw).hexdigest()
        item = json.loads(raw)
        if item['layer'] != layer or item['public_baseline_eligible'] is not False:
            raise ValueError('Layer or baseline eligibility mismatch: ' + layer)
        institutions = {i['organization_id']: i for i in item['institutions']}
        if len(institutions) != len(item['institutions']):
            raise ValueError('Duplicate institution work rows: ' + layer)
        records = {r['record_id']: r for r in item['records']}
        if len(records) != len(item['records']) or seen.intersection(records):
            raise ValueError('Duplicate record IDs: ' + layer)
        seen.update(records)
        for r in records.values():
            if r['organization_id'] not in institutions:
                raise ValueError('Unresolved institution: ' + r['record_id'])
            if r['record_kind'] not in ('quantity_record', 'text_record'):
                raise ValueError('Unknown record kind: ' + r['record_id'])
            if not all(r[k] is False for k in RECORD_FLAGS):
                raise ValueError('Documentation eligibility assumptions changed: ' + r['record_id'])
            if not isinstance(r['action_class_normalized'], str):
                raise ValueError('Action class must retain a string: ' + r['record_id'])
        old = baseline['layers'][layer]
        if not set(old['institution_ids']).issubset(institutions):
            raise ValueError('A baseline institution work row is missing: ' + layer)
        for record_id, digest in old['record_sha256'].items():
            if record_id not in records or canonical_hash(records[record_id]) != digest:
                raise ValueError('A preserved baseline record changed: ' + record_id)
        item['_new_records'] = [r for r in item['records'] if r['record_id'] not in old['record_sha256']]
        item['_new_institution_ids'] = set(institutions) - set(old['institution_ids'])
        data[layer] = item
    return data, baseline, display, profiles, snapshots

def category(record, display):
    raw = record['action_class_normalized']
    known = display['classes'].get(raw)
    if known is None:
        return 'unclassified'
    if record['period_kind'] == 'announced_plan':
        return 'plan'
    return known

def label(group, display):
    return display['unknown_label'] if group == 'unclassified' else display['groups'][group]['label']

def stats_for(data, baseline, display, profiles, snapshots):
    all_records = [r for item in data.values() for r in item['records']]
    new_records = [r for item in data.values() for r in item['_new_records']]
    by_layer = {}
    for layer, item in data.items():
        new = item['_new_records']
        by_layer[layer] = {
            'institution_work_rows': len(item['institutions']),
            'new_institution_work_rows': len(item['_new_institution_ids']),
            'records': len(item['records']), 'new_records': len(new),
            'new_quantity_records': sum(r['record_kind'] == 'quantity_record' for r in new),
            'new_text_records': sum(r['record_kind'] == 'text_record' for r in new),
            'new_announced_plan_records': sum(r['period_kind'] == 'announced_plan' for r in new),
        }
    raw_counts = collections.Counter(r['action_class_normalized'] for r in all_records)
    new_raw = collections.Counter(r['action_class_normalized'] for r in new_records)
    return {
        'input_versions': sorted({item['dataset_version'] for item in data.values()}),
        'input_sha256_by_filename': snapshots,
        'preserved_baseline_version': baseline['version'],
        'preserved_baseline_record_count': sum(len(x['record_sha256']) for x in baseline['layers'].values()),
        'preserved_baseline_records_unchanged': True,
        'institution_work_rows': sum(len(item['institutions']) for item in data.values()),
        'new_institution_work_rows': sum(len(item['_new_institution_ids']) for item in data.values()),
        'institution_work_rows_with_new_records': len({r['organization_id'] for r in new_records}),
        'records': len(all_records), 'new_records': len(new_records),
        'quantity_records': sum(r['record_kind'] == 'quantity_record' for r in all_records),
        'text_records': sum(r['record_kind'] == 'text_record' for r in all_records),
        'new_quantity_records': sum(r['record_kind'] == 'quantity_record' for r in new_records),
        'new_text_records': sum(r['record_kind'] == 'text_record' for r in new_records),
        'new_quantity_records_without_data_year': sum(r['record_kind'] == 'quantity_record' and r['data_year'] is None for r in new_records),
        'new_announced_plan_records': sum(r['period_kind'] == 'announced_plan' for r in new_records),
        'action_class_distinct_count': len(raw_counts),
        'raw_class_record_counts': dict(sorted(raw_counts.items())),
        'new_raw_class_record_counts': dict(sorted(new_raw.items())),
        'display_category_record_counts': dict(collections.Counter(category(r, display) for r in all_records)),
        'new_display_category_record_counts': dict(collections.Counter(category(r, display) for r in new_records)),
        'unclassified_action_strings': sorted(set(raw_counts) - set(display['classes'])),
        'unprofiled_institution_ids': sorted({i['organization_id'] for item in data.values() for i in item['institutions']} - set(profiles)),
        'layers': by_layer,
    }

def expansion_doc(data, display, profiles, stats):
    total = stats
    lines = [
        '# v0.23 分層擴充：工作範圍與作業類型', '',
        f'本輪新增{total["new_records"]}則指定來源紀錄，包含{total["new_quantity_records"]}則帶量值紀錄與{total["new_text_records"]}則文字紀錄。五層合計{total["records"]}則，原有{total["preserved_baseline_record_count"]}則紀錄維持原內容。', '',
        f'五層現有{total["institution_work_rows"]}個機構工作列，其中{total["new_institution_work_rows"]}列為本輪增列。工作列可代表館所、管理機關、分館、典藏中心、藝術中心或籌備階段業務；它們不是新增實體館數，也不納入原公立統計分母。', '',
        '以下數字只計紀錄列，不加總處理量。件、張、次、批、雙量詞及資料筆數不能混加；同一批物件也可能出現在多種程序或不同快照中。', '',
        '## 分層新增範圍', '',
    ]
    rows = []
    for layer, title in LAYERS.items():
        s = total['layers'][layer]
        rows.append([f'[{title}](../data/conservation_supplement/{layer}.json)',
                     s['institution_work_rows'], s['new_institution_work_rows'],
                     s['new_quantity_records'], s['new_text_records'], s['records']])
    lines += [table(['分層', '全部機構工作列', '本輪增列工作列', '新增量值紀錄', '新增文字紀錄', '本層全部紀錄'], rows), '',
              f'新增帶量值紀錄中，{total["new_quantity_records_without_data_year"]}則的作業年保持未知。新增紀錄內含{total["new_announced_plan_records"]}則明示計畫或處理決定；這些已包含於上述量值／文字紀錄數，不能再加一次。即使列有作業年，也不表示涵蓋全館全年。', '',
              '## 各機構工作範圍', '',
              '「本補充層增列」表示新增這一層的機構工作列，部分機構原已列於公立盤點；其餘為既有工作列的新增紀錄或既有脈絡保留。零筆新增只表示本輪沒有新增適用紀錄，不能解讀為零修護、未執行或未公開。', '']
    for layer, title in LAYERS.items():
        item = data[layer]
        lines += ['### ' + title, '']
        rows = []
        for institution in item['institutions']:
            oid = institution['organization_id']
            records = [r for r in item['_new_records'] if r['organization_id'] == oid]
            profile = profiles.get(oid, {'role':'角色待確認', 'scope':'工作範圍待補充分類；不由機構名稱推定館舍或法律地位。'})
            cats = {category(r, display) for r in records}
            ordered = [g for g in list(display['groups']) + ['unclassified'] if g in cats]
            types = '、'.join(label(g, display) for g in ordered) if ordered else ''
            added = '（本補充層增列）' if oid in item['_new_institution_ids'] else ''
            rows.append([institution['organization_name'] + added + '<br>' + profile['role'],
                         sum(r['record_kind'] == 'quantity_record' for r in records),
                         sum(r['record_kind'] == 'text_record' for r in records),
                         (types + '。' if types else '') + profile['scope']])
        lines += [table(['機構與角色', '新增量值紀錄', '新增文字紀錄', '新增類型與工作範圍'], rows), '']
    lines += ['## 期間、角色與使用界線', '',
              '- 發表日、會議日、學年、展覽年、創作年與實際作業年分開；跨年、累計與起訖不明者保留原期間。',
              '- 委託、送裱、規劃與決定不等於完成；完成狀態以個別紀錄原文為準。',
              '- 收藏館、委託方、執行單位、贊助或協辦機構各有不同角色；保管與展示也不自動證明法律所有權。',
              '- 歷史個案不填進2020–2025的年度量；籌備階段業務不移作開館後年度績效。', '',
              '作業類型的展示分類見[類型對照](SUPPLEMENT_ACTION_CLASSES.md)。每筆原值、量詞、期間、完成詞、來源及PDF／印刷頁定位保留在各層JSON；展示分類不改寫原欄位，也不取代來源。', '',
              '這份資料反映指定來源與案例，不能用來比較公私立揭露率、全國處理總量或館際績效。資料列與程式檢查不代表人類雙校、專家或機構認證。', '']
    return '\n'.join(lines)

def classes_doc(display, stats):
    lines = ['# 保存修護補充資料：作業類型展示對照', '',
             f'目前五層的{stats["records"]}則紀錄實際使用{stats["action_class_distinct_count"]}種`action_class_normalized`字串。下列分類只供閱讀與篩選，原字串完整保留；分類不表示物件已修復、來源具有全年全量，或作業可以相加比較。', '',
             '## 展示分類', '']
    rows = []
    for group, info in display['groups'].items():
        rows.append([info['label'], stats['display_category_record_counts'].get(group, 0),
                     stats['new_display_category_record_counts'].get(group, 0), info['description']])
    if stats['unclassified_action_strings']:
        rows.append([display['unknown_label'], stats['display_category_record_counts'].get('unclassified', 0),
                     stats['new_display_category_record_counts'].get('unclassified', 0), '對照表沒有的新字串，保留原值等待分類，不依名稱或前綴猜測。'])
    lines += [table(['展示分類', '全部紀錄', '本輪新增紀錄', '說明'], rows), '',
              '若紀錄明列`period_kind=announced_plan`，展示時優先歸入「計畫」，原作業字串仍保留。未知新字串一律先標「待分類」，即使同時標有計畫期間，也不猜測它的作業類型。', '',
              '「一般程序與工作範圍」包括已收錄的一般保存或政策文字，不因此新增一項已執行的館藏處理事件。混合類型也不拆分為多筆修護量。', '',
              '## 實際字串逐項對照', '',
              '本表的「預設展示分類」只對應作業字串；實際展示仍適用上述明示計畫規則。紀錄數是該字串的資料列數。', '']
    rows = []
    for raw, count in stats['raw_class_record_counts'].items():
        group = display['classes'].get(raw, 'unclassified')
        rows.append(['`' + raw + '`', label(group, display), count,
                     stats['new_raw_class_record_counts'].get(raw, 0)])
    lines += [table(['原始作業字串', '預設展示分類', '全部紀錄', '本輪新增紀錄'], rows), '',
              '## 與其他欄位一起使用', '',
              '`record_kind`區分帶量值與文字；`quantity_raw`及`unit_as_reported`保留原值與量詞，雙量詞另保留元件。`period_kind`、`period_label`與`period_basis`說明期間界線；`completion_status`保留完成詞。需同時閱讀這些欄位，不能由作業字串單獨判定年份、完工、物件數或權屬。', '',
              '科學檢測的物件數與資料筆數不同；盤點、整飭、入藏、數位化及初製標本也不是同一種處理量。保存環境或一般程序文字若沒有物件量，保持文字，不補零或推算數量。', '',
              '完整資料見[分層資料說明](CONSERVATION_SUPPLEMENT.md)與[本輪擴充範圍](EXPANSION_V023.md)。新增字串需先補明確對照；本產生器對未列字串保留「待分類」，不修改資料本體。', '']
    return '\n'.join(lines)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input-dir', type=Path, default=Path(__file__).resolve().parents[1] / 'data/conservation_supplement')
    parser.add_argument('--output-dir', type=Path, default=Path(__file__).resolve().parents[1] / 'docs')
    parser.add_argument('--config-dir', type=Path, default=Path(__file__).resolve().parents[1] / 'metadata/supplement_docs')
    parser.add_argument('--check', action='store_true', help='Compare generated files without writing.')
    args = parser.parse_args()
    data, baseline, display, profiles, snapshots = load_inputs(args.input_dir, args.config_dir)
    stats = stats_for(data, baseline, display, profiles, snapshots)
    outputs = {
        'EXPANSION_V023.md': expansion_doc(data, display, profiles, stats),
        'SUPPLEMENT_ACTION_CLASSES.md': classes_doc(display, stats),
        'supplement-doc-stats.json': json.dumps(stats, ensure_ascii=False, indent=2) + '\n',
    }
    # Refuse a partial concurrent snapshot before replacing any generated output.
    for filename, digest in snapshots.items():
        if hashlib.sha256((args.input_dir / filename).read_bytes()).hexdigest() != digest:
            raise RuntimeError('An input changed during generation: ' + filename)
    if args.check:
        different = [name for name, text in outputs.items()
                     if not (args.output_dir / name).is_file()
                     or (args.output_dir / name).read_text(encoding='utf-8') != text]
        if different:
            raise SystemExit('Generated documentation differs: ' + ', '.join(different))
    else:
        args.output_dir.mkdir(parents=True, exist_ok=True)
        for name, text in outputs.items():
            target = args.output_dir / name
            temporary = target.with_suffix(target.suffix + '.tmp')
            temporary.write_text(text, encoding='utf-8')
            temporary.replace(target)
    print(json.dumps({k:stats[k] for k in (
        'records', 'new_records', 'new_quantity_records', 'new_text_records',
        'institution_work_rows', 'new_institution_work_rows',
        'action_class_distinct_count', 'unclassified_action_strings',
        'unprofiled_institution_ids', 'preserved_baseline_records_unchanged')}, ensure_ascii=False))

if __name__ == '__main__':
    main()
