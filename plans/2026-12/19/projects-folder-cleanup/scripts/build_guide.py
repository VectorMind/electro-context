"""Write the topic index in OneDrive/Projects and the README of C:/Projects from layout.py. Run again after a change of the table."""
import json, os
from collections import defaultdict
import layout as L
P = os.path.expanduser('~/OneDrive/Projects'); C = 'C:/Projects'
own = {}
for d in sorted(os.listdir(P)):
    y = f'{P}/{d}/project.yaml'
    if os.path.isfile(y):
        own[d] = next(l for l in open(y, encoding='utf-8') if l.startswith('topics:')).split('[')[1].split(']')[0].split(', ')
dev = [(f"{'' if r[1].split('/')[0] in ('ESP32Home', 'wassfila') else 'public/'}{r[1].split('/')[0]}/{r[4] if len(r) > 4 else r[1].split('/')[1]}", r[2].split(', '), r[3]) for r in L.DEV]
sdk = [(r[1], r[2].split(', '), r[3]) for r in L.SDK]
missing = [p for p in [f'C:/dev/{d[0]}' for d in dev] + [f'{C}/sdk/{s[0]}' for s in sdk] if not os.path.exists(p)]; print('missing:', missing)
topics = defaultdict(lambda: ([], [], []))
for d, ts in own.items():
    for t in ts: topics[t][0].append(f'[{d}]({d}/README.md)')
for n, ts, _ in dev:
    for t in ts: topics[t][1].append(f'`{n}`')
for n, ts, _ in sdk:
    if n.endswith('.zip') and any(m[0] == n[:-4] for m in sdk): continue
    for t in ts: topics[t][2].append(f'`{n}`')
for s, ts, _ in L.STAY:
    for t in ts.split(', '): topics[t][2].append(f'`{s}`')
groups = [('Radio and protocols', ['Thread', 'Zigbee', 'Matter', 'UWB', 'sniffer', 'WebRTC']), ('Chips', ['ESP32', 'nRF52', 'nRF53', 'STM32']),
          ('Software and tools', ['Zephyr', 'Arduino', 'PlatformIO', 'MicroPython', 'J-Link', 'ROS']), ('Things', ['robot', 'gas sensing', 'sensors', 'power', 'displays', 'audio', 'PCB'])]
assert {x for _, g in groups for x in g} == set(topics), set(topics) ^ {x for _, g in groups for x in g}
t = ['# Find by topic', '', 'A folder has one place on disk but can appear under several topics. Repositories are in `C:\\dev`, those of others under `public`. Kits are in `C:\\Projects\\sdk`. `room_view_bot` is directly in `C:\\Projects`.', '']
for title, g in groups:
    t += [f'## {title}', '', '| Topic | Projects | Repositories | Kits |', '| --- | --- | --- | --- |']
    t += [f"| {x if x.startswith('nRF') else x[0].upper() + x[1:]} | " + ' | '.join('<br>'.join(c) or '–' for c in topics[x]) + ' |' for x in g] + ['']
t += ['## The repositories', '', 'These came from the old `C:\\Projects` in December 2026.', '', '| Repository | What it is |', '| --- | --- |'] + [f'| `{n}` | {w} |' for n, _, w in sorted(dev, key=lambda d: d[0].lower())]
open(f'{P}/topics.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(t) + '\n')
t = ['# Projects on this disk', '', 'Only downloads are here. Own projects are in `OneDrive\\Projects`, Git repositories in `C:\\dev`.', '', '| Folder | Content |', '| --- | --- |',
     '| [`room_view_bot`](room_view_bot) | Yahboom robot material and ROS workspaces for Rovi |', '| [`sdk`](sdk) | Vendor kits, one folder per company |', '',
     'To find a kit by protocol or chip, open `OneDrive\\Projects\\topics.md`.', '', '## Vendor kits', '', '| Kit | What it is |', '| --- | --- |']
t += [f"| `sdk/{n}` | {w} |" for n, _, w in sdk]
t += ['', '## Removed in December 2026', '', 'These old versions held none of your work, or your changes were saved first. Download a current version when you need one.', '', '| Folder | Where to get the same content |', '| --- | --- |']
t += [f'| `{o}` | {w} |' for o, w in L.DELETE if not o.endswith('/build')]
t += ['', '## Rules', '', '- A new download goes to `sdk\\<company>`. Keep the zip or the unpacked copy, not both.', '- Keep paths short. A Zephyr workspace goes to a short folder such as `C:\\zp`, because Windows tools fail on paths over 260 characters.',
      '- Do not let an installed program depend on this folder. Nothing did in December 2026.', '']
open(f'{C}/README.md', 'w', encoding='utf-8', newline='\n').write('\n'.join(t))
