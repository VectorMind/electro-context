"""Reorganise C:\\Projects in place by the table in layout.py. Without --apply it only checks and prints.

python relocate.py             check
python relocate.py --apply     move, then compare file count and bytes of every item
python relocate.py --undo      move everything back
Moves are renames on one disk. Every step is written to _guide/moves.jsonl first. Nothing is overwritten or deleted.
"""
import argparse, hashlib, json, os, shutil, sys
from layout import COPIES, EMPTY, MOVES, NOT_COPIED, PATCHES
ap = argparse.ArgumentParser(); ap.add_argument('--root', default='C:/Projects'); ap.add_argument('--copy', default='~/My Drive/Projects/old-projects')
ap.add_argument('--apply', action='store_true'); ap.add_argument('--undo', action='store_true'); A = ap.parse_args()
ROOT = '\\\\?\\' + os.path.abspath(A.root); COPY = '\\\\?\\' + os.path.abspath(os.path.expanduser(A.copy))
JOURNAL = ROOT + '\\_guide\\moves.jsonl'
p = lambda rel, base=ROOT: base + '\\' + rel.replace('/', '\\')
sha = lambda f: hashlib.sha256(open(f, 'rb').read()).hexdigest()

def measure(path):
    if os.path.isfile(path): return [1, os.path.getsize(path)]
    n = b = 0
    for d, _, fs in os.walk(path):
        for f in fs:
            n += 1; b += os.lstat(d + '\\' + f).st_size
    return [n, b]

def journal(**row):
    with open(JOURNAL, 'a', encoding='utf-8') as f: f.write(json.dumps(row) + '\n')

def copies():
    files = [l.split('  ', 1)[1].strip() for l in open(p('SHA256SUMS.txt', COPY), encoding='utf-8')]
    for target, starts in COPIES:
        for f in files:
            if f not in NOT_COPIED and any(f.startswith(s) for s in starts): yield f, f'{target}/{f}'
    for target, names in PATCHES.items():
        for n in names: yield f'patches/{n}.patch', f'{target}/{n}.patch'

def check():
    bad = []; seen = set()
    for new, old, *_ in MOVES:
        if not os.path.exists(p(old)): bad.append(f'missing: {old}')
        if os.path.lexists(p(new)): bad.append(f'already there: {new}')
        if new.lower() in seen: bad.append(f'twice: {new}')
        seen.add(new.lower())
    for src, new in copies():
        if not os.path.isfile(p(src, COPY)): bad.append(f'missing copy: {src}')
    return bad

def rename(a, b):
    os.makedirs(os.path.dirname(b), exist_ok=True); os.rename(a, b)

def apply():
    before = measure(ROOT)
    for new, old, *_ in MOVES:
        size = measure(p(old)); journal(op='move', old=old, new=new, size=size)
        try: rename(p(old), p(new))
        except OSError as e: sys.exit(f'STOPPED at {old}: {e}\nClose the program that uses it, then run --undo, or ask for help.')
        assert measure(p(new)) == size, new
    for e in EMPTY:                                   # only if empty, apart from the Explorer settings file
        path = next((q for q in (p(e), p(e.replace('ESP32/', 'vendor/display-boards/'))) if os.path.isdir(q)), None)
        if path and not os.listdir(path): journal(op='rmdir', path=path[len(ROOT) + 1:]); os.rmdir(path)
    assert measure(ROOT)[0] == before[0], (before, measure(ROOT))
    n = 0
    for src, new in copies():
        journal(op='copy', new=new, sha=sha(p(src, COPY))); os.makedirs(os.path.dirname(p(new)), exist_ok=True)
        shutil.copy2(p(src, COPY), p(new)); assert sha(p(new)) == sha(p(src, COPY)); n += 1
    print(f'{len(MOVES)} moves, {n} copies of your edits, all {before[0]} files still there')

def undo():
    rows = [json.loads(l) for l in open(JOURNAL, encoding='utf-8')]
    for r in reversed(rows):
        if r['op'] == 'copy' and os.path.isfile(p(r['new'])):
            if sha(p(r['new'])) == r['sha']:
                os.remove(p(r['new'])); d = os.path.dirname(p(r['new']))
                while not os.listdir(d): os.rmdir(d); d = os.path.dirname(d)      # folders made for the copies
            else: print('kept, edited since:', r['new'])
        elif r['op'] == 'rmdir': os.makedirs(p(r['path']), exist_ok=True)
        elif r['op'] == 'move' and os.path.lexists(p(r['new'])):
            if os.path.lexists(p(r['old'])): sys.exit(f"STOPPED: {r['old']} exists again")
            rename(p(r['new']), p(r['old']))
    for top in ('work', 'vendor', 'clones'):
        for d, _, _ in os.walk(p(top), topdown=False):
            if not os.listdir(d): os.rmdir(d)
    os.replace(JOURNAL, JOURNAL + '.undone'); print('moved back')

if A.undo: undo()
else:
    bad = check(); print('\n'.join(bad) or f'check passed: {len(MOVES)} moves, {len(list(copies()))} copies')
    if bad: sys.exit(1)
    if A.apply:
        if os.path.exists(JOURNAL): sys.exit('moves.jsonl exists: the move already ran')
        os.makedirs(os.path.dirname(JOURNAL), exist_ok=True); open(JOURNAL, 'a').close(); apply()
