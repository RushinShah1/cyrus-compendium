import json, re
DATA = '/home/claude/ext/aon/2e/data/'
SP = json.load(open(DATA + 'spells.json'))
BY = {}
for s in SP:
    BY.setdefault(s['name'].lower().replace('’', "'"), []).append(s)
ROWS = json.load(open('/home/claude/work/entries.json'))
AP = re.compile(r'^(#|Pathfinder #|Season of Ghosts|Kingmaker|Wake the Dead|Malevolence|Lost Omens Rival A|Rival Academies|Adventure|Abomination|Gatewalkers)')


def pick(row):
    c = BY.get(row['name'].lower().replace('’', "'"), [])
    if len(c) == 1:
        return c[0]
    rem = [s for s in c if s.get('legacy_id')]
    if len(rem) == 1:
        return rem[0]
    src = (row.get('src') or '')[:12]
    m = [s for s in c if src and (s['primary_source'].startswith(src) or s['primary_source'].replace('Pathfinder ', '').startswith(src))]
    if m:
        return m[0]
    arc = [s for s in c if 'Arcane' in (s.get('tradition') or [])]
    return (arc or c)[0]


def is_ap(row):
    s = row.get('src')
    if not s:
        s = pick(row)['primary_source']
    return bool(AP.match(s))


def order():
    ap = [r for r in ROWS if is_ap(r)]
    rest = [r for r in ROWS if not is_ap(r)]
    key = lambda r: (r['rank'], r['name'].lower())
    ap.sort(key=key)
    ap.sort(key=lambda r: r['name'] != "Prophet's Luck")
    rest.sort(key=key)
    return ap + rest


def clean_md(md):
    body = md
    body = re.sub(r'<title[^>]*>(.*?)</title>', r'\1', body, flags=re.S)
    body = re.sub(r'<trait label="([^"]+)"[^>]*/>', r'[\1]', body)
    body = re.sub(r'<actions string="([^"]+)" />', r'(\1)', body)
    body = re.sub(r'<[^>]+>', '', body)
    body = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', body)
    body = re.sub(r'\{\{\w+ \d+ "([^"]+)"\}\}', r'\1', body)
    body = re.sub(r'\n\s*\n+', '\n', body)
    return body.strip()
