"""Write the guide of C:\\Projects: README.md and _guide/. Run again after a move, the links follow the folders."""
import json, os, re, sys, time
from collections import defaultdict
from layout import MOVES, STAY
ROOT = sys.argv[1] if len(sys.argv) > 1 else 'C:/Projects'
INV = json.load(open(sys.argv[2], encoding='utf-8'))            # inventory.json of scan_projects.py, taken before the move
AGG = INV['agg']; REPO = {r['path'][12:].replace('\\', '/'): r for r in INV['repos']}
moved = os.path.exists(f'{ROOT}/work'); G = f'{ROOT}/_guide'; os.makedirs(G, exist_ok=True)
olds = [m[1] for m in MOVES]

def raw(old):
    k = old.replace('/', '\\')
    if k in AGG: return AGG[k][1], AGG[k][2]
    for q in (f'{ROOT}/{old}', f"{ROOT}/{dict((m[1], m[0]) for m in MOVES).get(old, '')}"):
        if os.path.isfile(q): return os.path.getsize(q), os.path.getmtime(q)
    raise SystemExit(f'no size: {old}')

rows = []
for new, old, topics, what in [*MOVES, *((o, o, t, w) for o, t, w in STAY)]:
    size, last = raw(old)
    size -= sum(raw(o)[0] for o in olds if o.startswith(old + '/'))    # parts with a row of their own
    kind = new.split('/')[0] if '/' in new else 'stays'
    path = new if moved else old
    rows.append(dict(new=new, old=old, path=path, kind=kind, topics=topics.split(', '), what=what, size=size,
                     last=time.strftime('%Y-%m', time.gmtime(last)), repo=REPO.get(old)))
assert abs(sum(r['size'] for r in rows) - sum(v[1] for k, v in AGG.items() if '\\' not in k)) < 5e6
human = lambda b: f'{b/1e9:.1f} GB' if b >= 1e9 else f'{b/1e6:.0f} MB' if b >= 1e6 else f'{max(b/1e3,1):.0f} KB'
link = lambda p, up='../': f"[`{p}`]({up}{p.replace(' ', '%20')})"
kinds = {'work': 'Made by you', 'stays': 'Rovi, left in place', 'vendor': 'Downloads from companies', 'clones': 'Public Git repositories'}
sums = {k: sum(r['size'] for r in rows if r['kind'] == k) for k in kinds}

def source(r):
    g = r['repo']
    if not g: return ''
    return re.sub(r'^(https://|git@)github\.com[/:]|\.git$', '', g['origin']) + ' at `' + g['head'][:9] + '`'

# ---- folders.md
t = ['# What is in each folder', '', 'Sizes and dates are from the scan of 19 December 2026. ' + ('"Before" is the place before the move.' if moved else '"Planned place" is where [the proposed layout](layout.md) puts it. Nothing has moved yet.'), '']
for k in kinds:
    t += [f'## {kinds[k]}', '', f"| Folder | {'Before' if moved else 'Planned place'} | Size | Last change | What it is |{' Source |' if k == 'clones' else ''}", '| --- | --- | ---: | --- | --- |' + (' --- |' if k == 'clones' else '')]
    for r in sorted((r for r in rows if r['kind'] == k), key=lambda r: r['path'].lower()):
        other = r['old'] if moved else r['new']
        t.append(f"| {link(r['path'])} | `{other}` | {human(r['size'])} | {r['last']} | {r['what']} |" + (f' {source(r)} |' if k == 'clones' else ''))
    t.append('')
open(f'{G}/folders.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(t))
# ---- topics.md
by = defaultdict(list)
for r in rows:
    for x in r['topics']: by[x].append(r)
groups = [('Radio and protocols', ['Thread', 'Zigbee', 'Matter', 'UWB', 'sniffer', 'WebRTC']), ('Chips', ['ESP32', 'nRF52', 'nRF53', 'STM32']),
          ('Software and tools', ['Zephyr', 'Arduino', 'PlatformIO', 'MicroPython', 'J-Link', 'ROS', 'computer vision']),
          ('Things', ['robot', 'gas sensing', 'sensors', 'power', 'displays', 'audio', 'PCB', 'unsorted'])]
assert {x for _, g in groups for x in g} == set(by), set(by) ^ {x for _, g in groups for x in g}
t = ['# Find by topic', '', 'A folder has one place on disk but can appear under several topics here. Your own work comes first in each row.', '']
for title, g in groups:
    t += [f'## {title}', '', '| Topic | Yours | Downloads | Clones |', '| --- | --- | --- | --- |']
    for x in g:
        cell = lambda *ks: '<br>'.join(link(r['path']) for r in by[x] if r['kind'] in ks) or '–'
        t.append(f"| {x if x.startswith('nRF') else x[0].upper() + x[1:]} | {cell('work', 'stays')} | {cell('vendor')} | {cell('clones')} |")
    t.append('')
open(f'{G}/topics.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(t))
# ---- sizes.svg: ten largest, coloured by kind
COL = {'work': '#1baf7a', 'stays': '#1baf7a', 'vendor': '#eb6834', 'clones': '#2a78d6'}
group = defaultdict(int)
for r in rows:
    name = r['path'] if r['kind'] in ('clones', 'stays') else '/'.join(r['path'].split('/')[:2]) if moved else r['path']
    group[(name, r['kind'])] += r['size']
top = sorted(group.items(), key=lambda kv: -kv[1]); big, rest = top[:12], top[12:]
H = 112 + 30 * (len(big) + 1) + 34; X0, W = 330, 520; mx = big[0][1]
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{H}" viewBox="0 0 960 {H}" role="img" aria-labelledby="t d">', '<title id="t">Largest folders in C:\\Projects</title>',
     f'<desc id="d">{big[0][0][0]} holds {big[0][1]/1e9:.1f} of 82 GB. Work made by the owner is {sums["work"]/1e9:.1f} GB.</desc>',
     f'<rect x="1" y="1" width="958" height="{H-2}" rx="18" fill="#f3f5ef" stroke="#d7dfd7"/>', '<g font-family="system-ui, \'Segoe UI\', sans-serif" fill="#182c23">',
     '<text x="24" y="36" font-size="17" font-weight="650">Largest folders, GB</text>']
for i, (k, n) in enumerate((('work', 'Yours and Rovi'), ('vendor', 'Downloads'), ('clones', 'Public clones'))):
    s.append(f'<rect x="{24+i*150}" y="54" width="12" height="12" rx="3" fill="{COL[k]}"/><text x="{42+i*150}" y="65" font-size="13">{n}</text>')
def bar(y, name, size, c):
    w = max(size / mx * W, 5)
    s.append(f'<text x="{X0-10}" y="{y+14}" font-size="13" text-anchor="end">{name}</text><path d="M{X0} {y}H{X0+w-4:.1f}q4 0 4 4V{y+16}q0 4 -4 4H{X0}Z" fill="{c}"/><text x="{X0+w+8:.1f}" y="{y+14}" font-size="13" fill="#405b4c">{size/1e9:.1f}</text>')
for i, ((name, k), size) in enumerate(big): bar(88 + 30 * i, name, size, COL[k])
bar(88 + 30 * len(big), f'{len(rest)} smaller folders', sum(v for _, v in rest), '#8a968f')
s += ['</g>', '</svg>']; open(f'{G}/sizes.svg', 'w', encoding='utf-8', newline='\n').write('\n'.join(s))
# ---- README.md
own = [r for r in rows if r['kind'] == 'work' and not r['new'].endswith(('.txt', '.log'))]
t = f'''# Projects archive

Old electronics projects from about 2015 to 2025, with the downloads and public code they used. This folder came from drive `D:` of the previous computer in December 2025. Active work lives in `C:\\dev` and is indexed in `C:\\dev\\VectorMind\\electro-context`.

''' + ('''The folder is sorted by one question: **who made it?**

| Folder | Content | Size |
| --- | --- | ---: |
''' + ''.join(f"| [`{k}`]({k}) | {kinds[k]} | {human(sums[k])} |\n" for k in ('work', 'vendor', 'clones')) + f"| [`room_view_bot`](room_view_bot) | {kinds['stays']} | {human(sums['stays'])} |\n" if moved else f'''**Nothing has been moved yet.** The folders below still mix your work with downloads. [The proposed layout](_guide/layout.md) separates them.

| Content | Size |
| --- | ---: |
''' + ''.join(f'| {kinds[k]} | {human(sums[k])} |\n' for k in kinds)) + f'''
| To find | Open |
| --- | --- |
| Something by protocol, chip or subject | [Find by topic](_guide/topics.md) |
| What a folder is, its source and version | [What is in each folder](_guide/folders.md) |
| Where new things go, and why | [Layout](_guide/layout.md) |
| What to watch when a folder moves | [Moving folders](_guide/moving.md) |

## Your own work

| Folder | What it is | Size |
| --- | --- | ---: |
''' + ''.join(f"| {link(r['path'], '')} | {r['what']} | {human(r['size'])} |\n" for r in own) + ('\nIn the folders that are still mixed, the size counts only your part.\n' if not moved else '') + '''
![Bar chart of the largest folders](_guide/sizes.svg)
'''
open(f'{ROOT}/README.md', 'w', encoding='utf-8', newline='\n').write(t)
print({k: human(v) for k, v in sums.items()}, 'moved' if moved else 'not moved')
