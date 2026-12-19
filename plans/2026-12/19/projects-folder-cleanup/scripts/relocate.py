"""Sort the old C:\\Projects by the table in layout.py. Without an option it only checks.

--move     rename into C:/dev, OneDrive/Projects and C:/Projects/sdk, then copy the owner's edits
--undo     move everything back (works until --delete)
--clean    remove generated folders inside the moved clones
--delete   remove the DELETE rows and empty leftovers
--tidy     finish what an open editor blocked
Run --delete only after compare_zips.py passed. Moves are renames on one disk and never overwrite.
"""
import fnmatch, hashlib, json, os, shutil, stat, subprocess, sys
from layout import *
HERE = os.path.dirname(os.path.abspath(__file__)); X = '\\\\?\\'
ROOT = os.environ.get('CLEANUP_BASE')                       # a mock tree for tests
at = lambda p: X + os.path.abspath(os.path.join(ROOT, p) if ROOT else {'old': 'C:/Projects', 'dev': 'C:/dev', 'projects': os.path.expanduser('~/OneDrive/Projects'), 'copy': os.path.expanduser('~/My Drive/Projects/old-projects')}[p.split('/')[0]] + p[len(p.split('/')[0]):])
JOURNAL = os.path.join(ROOT or os.path.dirname(HERE), 'moves.jsonl')
MOVES = [(f'old/{r[0]}', f"dev/{r[1].split('/')[0]}/{r[4] if len(r) > 4 else r[1].split('/')[1]}") for r in DEV]
MOVES += [(f'old/{o}', f'projects/{n}') for o, n in PROJECTS[:6]] + [(f'old/{r[0]}', f'old/sdk/{r[1]}') for r in SDK if r[0] not in ('Decawave', 'Qorvo')]
MOVES += [(f'old/{o}', f'projects/{n}') for o, n in PROJECTS[6:]]
DEFER = [('old/BME688/bme_ai-studio-v2-0-0-win', 'old/sdk/bosch/bme-ai-studio-2.0.0')]          # VS Code holds its app.asar open. --tidy moves it
MOVES = [m for m in MOVES if m not in DEFER]
LATE = [('old/Decawave', 'old/sdk/decawave'), ('old/Qorvo', 'old/sdk/qorvo')]          # after --delete took their unpacked copies out
sha = lambda f: hashlib.sha256(open(f, 'rb').read()).hexdigest()
HELD = 'zap\\node_modules\\electron\\dist\\resources\\default_app.asar'    # generated, held open by an editor. --tidy removes it
def measure(path):
    if os.path.isfile(path): return [1, os.path.getsize(path)]
    n = b = 0
    for d, _, fs in os.walk(path):
        for f in fs:
            if not (d + '\\' + f).endswith(HELD): n += 1; b += os.lstat(d + '\\' + f).st_size
    return [n, b]
def log(**r):
    with open(JOURNAL, 'a', encoding='utf-8', newline='\n') as f: f.write(json.dumps(r) + '\n')
def has_files(p):
    return os.path.lexists(p) and (not os.path.isdir(p) or any(not (d + '\\' + f).endswith(HELD) for d, _, fs in os.walk(p) for f in fs))
def drop(p):
    """Remove a folder that is empty. A watched one stays until its editor closes, --tidy removes it then."""
    try: os.rmdir(p)
    except OSError:
        if has_files(p): raise
        print('empty, still watched:', p[4:])
def rename(a, b):
    assert not has_files(b), b
    os.makedirs(os.path.dirname(b), exist_ok=True); done = []
    try: step(a, b, done)
    except OSError:
        for op, x, y in reversed(done):                      # put a half-moved folder back
            if op == 'ren': os.rename(y, x)
            elif op == 'mk': drop(y)
            else: os.makedirs(x, exist_ok=True)
        raise
def step(a, b, done):
    """Rename. An editor that watches a folder blocks its rename but not that of its content, so go one level down."""
    try: os.rename(a, b); done.append(('ren', a, b)); return
    except (PermissionError, FileExistsError):
        if not os.path.isdir(a) or os.lstat(a).st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT: raise
        if not has_files(a): return                          # an emptied folder that is still watched
    if not os.path.isdir(b): os.mkdir(b); done.append(('mk', a, b))
    for x in os.listdir(a): step(a + '\\' + x, b + '\\' + x, done)
    shutil.copystat(a, b); drop(a); done.append(('rm', a, b))
def move(rows):
    past = {(r['old'], r['new']) for r in map(json.loads, open(JOURNAL, encoding='utf-8')) if r['op'] == 'move'} if os.path.exists(JOURNAL) else set()
    for old, new in rows:
        if (old, new) in past: continue
        size = measure(at(old)); rename(at(old), at(new)); log(op='move', old=old, new=new, files=size[0], bytes=size[1]); assert measure(at(new)) == size, new
def copies():
    names = [l.split('  ', 1)[1].strip() for l in open(at('copy/SHA256SUMS.txt'), encoding='utf-8')]
    names += ['patches/' + f for f in os.listdir(at('copy/patches'))]
    for f in dict.fromkeys(names):
        for start, new in COPIES:
            if f.startswith(start) and f not in NOT_COPIED: yield 'copy/' + f, f"projects/{new}/{f.removeprefix('patches/')}"
def remove(path):
    def fix(fn, p, e):
        try: os.chmod(p, stat.S_IWRITE); fn(p)
        except OSError:
            if has_files(p): raise
    if os.path.isdir(path):
        for x in os.scandir(path):
            if x.is_dir(follow_symlinks=False): shutil.rmtree(x.path, onexc=fix)
            else:
                if not x.is_symlink(): os.chmod(x.path, stat.S_IWRITE)
                os.remove(x.path)
        drop(path)
    elif os.path.exists(path): os.chmod(path, stat.S_IWRITE); os.remove(path)
GEN = ['.pio', 'node_modules', '.quasar', 'spa', '_site', 'build', 'dist', '__pycache__', '*.egg-info', 'Obj', '.venv', 'venv']
def generated():
    """Folders in GEN that Git neither tracks nor lists as the owner's work."""
    for r in DEV:
        base = at(f"dev/{r[1].split('/')[0]}/{r[4] if len(r) > 4 else r[1].split('/')[1]}")
        tracked = {l.replace('/', '\\') for l in subprocess.run(['git', '-c', 'safe.directory=*', '-c', 'core.quotepath=false', '-C', base[4:], 'ls-files', '--recurse-submodules'], capture_output=True, text=True, encoding='utf-8', check=True).stdout.splitlines()}
        dirs = set()
        for t in tracked:
            while '\\' in t and (t := t.rsplit('\\', 1)[0]) not in dirs: dirs.add(t)
        for d, ds, _ in os.walk(base):
            if '.git' in ds: ds.remove('.git')
            for x in list(ds):
                rel = os.path.relpath(d + '\\' + x, base)
                if any(fnmatch.fnmatchcase(x, g) for g in GEN) and rel not in dirs: ds.remove(x); yield d + '\\' + x
opt = sys.argv[1] if len(sys.argv) > 1 else ''
if opt in ('', '--move'):
    past = {r['new'] for r in map(json.loads, open(JOURNAL, encoding='utf-8')) if r['op'] == 'move'} if os.path.exists(JOURNAL) else set()
    todo = [m for m in MOVES + LATE if m[1] not in past]
    bad = [f'missing {o}' for o, _ in todo if not os.path.exists(at(o))] + [f'exists {n}' for _, n in todo if has_files(at(n))]
    bad += [f'twice {n}' for n in {n.lower() for _, n in MOVES} if sum(m[1].lower() == n for m in MOVES) > 1] + [f'missing {d}' for d, _ in DELETE if not os.path.exists(at('old/' + d)) and d != 'ESP32/chip/build']
    c = list(copies()); print('\n'.join(bad) or f'check passed: {len(todo)} moves, {len(c)} copies, {len(DELETE)} removals')
    if bad: sys.exit(1)
    if opt:
        rm = at('old/ESP32/chip/build')
        if os.path.exists(rm): log(op='delete', path='old/ESP32/chip/build', files=measure(rm)[0], bytes=measure(rm)[1]); remove(rm)
        move(MOVES)
        for a, b in c:
            assert not os.path.lexists(at(b)), b
            os.makedirs(os.path.dirname(at(b)), exist_ok=True); shutil.copy2(at(a), at(b)); assert sha(at(a)) == sha(at(b)); log(op='copy', new=b, sha=sha(at(b)))
        print('moved')
elif opt == '--undo':
    rows = [json.loads(l) for l in open(JOURNAL, encoding='utf-8')]
    for r in reversed(rows):
        if r['op'] == 'copy' and os.path.isfile(at(r['new'])) and sha(at(r['new'])) == r['sha']: os.remove(at(r['new']))
        if r['op'] == 'move': rename(at(r['new']), at(r['old']))
    os.replace(JOURNAL, JOURNAL + '.undone'); print('moved back')
elif opt == '--clean':
    for g in list(generated()):
        s = measure(g); log(op='clean', path=g[4:], files=s[0], bytes=s[1]); remove(g); print(g[4:], s)
elif opt == '--delete':
    for d, why in DELETE:
        if not has_files(at('old/' + d)): continue
        s = measure(at('old/' + d)); log(op='delete', path='old/' + d, files=s[0], bytes=s[1], again=why); remove(at('old/' + d)); print('removed', d, s)
    for e in [r[0] for r in DEV if '/' not in r[0] and r[0] != 'zap'] + EMPTY:
        p = at('old/' + e)
        if os.path.isdir(p):
            left = [d + '\\' + f for d, _, fs in os.walk(p) for f in fs]
            if [x for x in left if not x.lower().endswith('desktop.ini')]: print('not empty, kept:', e, left); continue
            [remove(p + '\\' + x) for x in os.listdir(p)]; drop(p); log(op='rmdir', path='old/' + e)
    move([m for m in LATE if os.path.exists(at(m[0]))]); print('done')
elif opt == '--tidy':
    held = []
    try: move([m for m in DEFER if os.path.exists(at(m[0]))])
    except PermissionError as e: held.append(e.filename[4:])
    try: os.path.exists(at('old/' + HELD)) and os.remove(at('old/' + HELD))
    except PermissionError as e: held.append(e.filename[4:])
    for d, _, _ in os.walk(at('old/.'), topdown=False):
        if os.path.relpath(d, at('old/.')).split('\\')[0] not in ('.', 'room_view_bot', 'sdk') and not os.listdir(d): drop(d)
    print('\n'.join(['Still open in another program. Close it and run --tidy again:', *held]) if held else 'tidy')
