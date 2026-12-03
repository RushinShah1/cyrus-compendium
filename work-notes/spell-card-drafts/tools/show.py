import sys
sys.path.insert(0, '/home/claude/work/tools')
from common import *
O = order()
a, b = int(sys.argv[1]), int(sys.argv[2])
for i, r in enumerate(O[a:b], a):
    s = pick(r)
    print(f'=== #{i} {r["name"]} | rank {r["rank"]} | old {r["old"]}: {r["why"]}')
    print(f'    [{s["id"]} {s["primary_source"]} {s["rarity"]} {s.get("tradition")}]')
    print(clean_md(s['markdown']))
    print()
