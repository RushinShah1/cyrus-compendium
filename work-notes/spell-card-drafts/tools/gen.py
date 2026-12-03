"""Builds the draft card module, the review batches and the progress file from the authored batch files."""
import sys, glob, re, importlib.util, os
sys.path.insert(0, '/home/claude/work/tools')
from common import *

OUT = '/home/claude/build/drafts/'
CATS = ['Damage', 'Control', 'Debuff', 'Buff/Heal', 'Positioning', 'Utility']
O = order()
NB = (len(O) + 9) // 10


def load(path):
    spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.CARDS


def check(card, row):
    name, r, g = card['name'], card['r'], card['g']
    assert name == row['name'], (name, row['name'])
    assert re.fullmatch(r'[0-6]{6}', r), (name, r)
    if row['rank'] == 0:
        assert re.fullmatch(r'[SABCDF]--', g), (name, g)
    else:
        assert re.fullmatch(r'[SABCDF]{3}', g), (name, g)
    if g[0] != row['old']:
        assert card.get('change'), f'{name}: grade changed {row["old"]}->{g[0]} without a reason'
    t = card['text']
    for bad in ['Mira', 'Cassius', 'Yara', 'Theldren', 'Adrian']:
        assert not re.search(r'\b' + bad + r'\b', t), (name, bad)
    for bad in ['—', ' -- ']:
        assert bad not in t, (name, bad)
    assert card['summary'].strip(), name


def para(t):
    return '\n\n'.join(' '.join(p.split()) for p in t.strip().split('\n\n'))


def main():
    files = sorted(glob.glob('/home/claude/work/authored/b[0-9][0-9].py'))
    done = []
    py = ['"""Draft cards for the arcane spells listed under "Other arcane spells at this rank".',
          '',
          'Drafted 3 December 2026 for review with Rushin; not yet wired into the build. Adventure-path entries come first,',
          'then the remaining entries by rank. Each call matches spell_evals10.py, so the module can be imported after it.',
          '"""',
          'from spell_evals_base import E',
          '',
          '',
          'def n(name, ratings, grades, text):',
          "    E[name] = (ratings, grades, '\\n\\n'.join(' '.join(p.split()) for p in text.strip().split('\\n\\n')))",
          '']
    for f in files:
        b = int(os.path.basename(f)[1:3])
        cards = load(f)
        rows = O[(b - 1) * 10: b * 10]
        assert len(cards) == len(rows), (f, len(cards), len(rows))
        md = [f'# Batch {b:02d}', '']
        first, last = rows[0], rows[-1]
        label = 'Adventure-path entries' if is_ap(first) else f'Remaining entries, rank {first["rank"]}' + (f' to {last["rank"]}' if last['rank'] != first['rank'] else '')
        md += [f'{label}. Entries {(b-1)*10+1} to {(b-1)*10+len(rows)} of {len(O)}.', '']
        py += ['', f'# ───────────────────────── batch {b:02d}: {label.lower()} ─────────────────────────']
        for card, row in zip(cards, rows):
            check(card, row)
            s = pick(row)
            sid = s['id'].split('-')[1]
            assert re.fullmatch(r'/\w*Spells\.aspx\?ID=' + sid, s['url']), (s['url'], s['id'])
            assert s['name'].replace('’', "'").lower() == row['name'].replace('’', "'").lower()
            url = 'https://2e.aonprd.com' + s['url']
            text = para(card['text'])
            if card.get('drop'):
                md += [f'## {row["name"]}', '', f'**Dropped:** {card["drop"]}', '']
                done.append((b, row, card))
                continue
            py.append(f"n({row['name']!r}, '{card['r']}', '{card['g']}', \"\"\"{text}\"\"\")")
            py.append('')
            rk = 'Cantrip' if row['rank'] == 0 else f'Rank {row["rank"]}'
            trad = ', '.join(s.get('tradition') or []) or 'none listed'
            md.append(f'## [{row["name"]}]({url})')
            md.append('')
            md.append(f'**{rk}** · **Source:** {s["primary_source"]} · **Rarity:** {s["rarity"].capitalize()} · **Traditions:** {trad}')
            md.append('')
            md.append(f'**What it does:** {" ".join(card["summary"].split())}')
            md.append('')
            md.append('**Ratings:** ' + ', '.join(f'{c} {v}' for c, v in zip(CATS, card['r'])))
            md.append('')
            g = card['g']
            md.append(f'**Grades:** Spellbook {g[0]}, Scroll {g[1]}, Wand {g[2]}')
            md.append('')
            md.append('**Evaluation:**')
            md.append('')
            md.append(text)
            md.append('')
            md.append(f'**Old list grade:** {row["old"]}. {row["why"]}')
            md.append('')
            flags = []
            if g[0] != row['old']:
                flags.append(f'Grade changed from {row["old"]} to {g[0]}: {card["change"]}')
            if card.get('flag'):
                flags.append(card['flag'])
            if flags:
                md.append('**Flag:** ' + ' '.join(flags))
                md.append('')
            done.append((b, row, card))
        open(f'{OUT}review/batch_{b:02d}.md', 'w').write('\n'.join(md).rstrip() + '\n')
    open(OUT + 'spell_cards_draft.py', 'w').write('\n'.join(py).rstrip() + '\n')
    nb = len(files)
    pr = ['# Progress: draft cards for "Other arcane spells at this rank"', '',
          f'- Entries: {len(O)} ({sum(is_ap(r) for r in O)} adventure-path entries first, then the rest by rank)',
          f'- Batches of 10: {NB}',
          f'- Batches done: {nb} ({", ".join(f"{int(os.path.basename(f)[1:3]):02d}" for f in files)})',
          f'- Cards drafted: {len(done)}',
          f'- Remaining: {len(O) - len(done)}', '',
          '## Batches', '']
    for b in range(1, NB + 1):
        rows = O[(b - 1) * 10: b * 10]
        st = 'done' if b <= nb else 'to do'
        pr.append(f'- batch_{b:02d}: {rows[0]["name"]} to {rows[-1]["name"]} ({st})')
    ch = [(row, card) for b, row, card in done if card['g'][0] != row['old']]
    pr += ['', f'## Spellbook grade changes from the old list: {len(ch)}', '', '| Spell | Rank | Old | New | Reason |', '|---|---|---|---|---|']
    pr += [f'| {row["name"]} | {row["rank"]} | {row["old"]} | {card["g"][0]} | {card["change"]} |' for row, card in ch]
    rl = [(row, card) for b, row, card in done if card.get('ruling')]
    pr += ['', f'## Needing a ruling: {len(rl)}', '']
    pr += [f'- {row["name"]} (rank {row["rank"]}): {card["ruling"]}' for row, card in rl]
    open(OUT + 'progress.md', 'w').write('\n'.join(pr) + '\n')
    print(f'{len(done)} cards, {nb} batches written')


main()
