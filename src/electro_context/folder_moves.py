"""Move files and folders by a table, with a journal that can undo everything.

    from electro_context import folder_moves
    moves = [("D:/old/a", "D:/new/a")]
    problems = folder_moves.check(moves)
    folder_moves.move(moves, "moves.jsonl")
    folder_moves.undo("moves.jsonl")

Moves are renames on one disk. Nothing is ever overwritten.
"""
import json
import os
from pathlib import Path


def _rows(journal):
    journal = Path(journal)
    if not journal.exists():
        return []
    return [json.loads(line) for line in journal.read_text(encoding="utf-8").splitlines()]


def _rename(old, new):
    """Rename. An open editor can block a folder but not its content, so then go one level down."""
    done, made = [], []

    def step(a, b):
        try:
            a.rename(b)
            done.append((a, b))
            return
        except PermissionError:
            if not a.is_dir() or a.is_symlink() or a.is_junction():
                raise
        b.mkdir()
        made.append(b)
        for child in list(a.iterdir()):
            step(child, b / child.name)
        try:
            a.rmdir()
        except PermissionError:
            print("Empty, but still open in another program:", a)

    try:
        step(old, new)
    except OSError:
        for a, b in reversed(done):
            a.parent.mkdir(parents=True, exist_ok=True)
            b.rename(a)
        for b in reversed(made):
            b.rmdir()
        raise


def check(moves):
    """Return the problems that would stop move(). An empty list means it can run."""
    problems, targets = [], set()
    for old, new in moves:
        key = os.path.normcase(os.path.abspath(new))
        if not os.path.lexists(old):
            problems.append(f"missing: {old}")
        if os.path.lexists(new):
            problems.append(f"exists: {new}")
        if key in targets:
            problems.append(f"used twice: {new}")
        targets.add(key)
    return problems


def move(moves, journal):
    """Move every pair and write it to the journal. Run it again to continue after a stop."""
    past = {(r["old"], r["new"]) for r in _rows(journal)}
    moves = [(str(Path(a).absolute()), str(Path(b).absolute())) for a, b in moves]
    todo = [m for m in moves if m not in past]
    if problems := check(todo):
        raise ValueError("\n".join(problems))
    for old, new in todo:
        Path(new).parent.mkdir(parents=True, exist_ok=True)
        _rename(Path(old), Path(new))
        with open(journal, "a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps({"old": old, "new": new}) + "\n")
    return len(todo)


def undo(journal):
    """Move everything back, newest first. The journal shrinks with each step."""
    rows = _rows(journal)
    count = len(rows)
    while rows:
        old, new = Path(rows[-1]["old"]), Path(rows[-1]["new"])
        if problems := check([(new, old)]):
            raise ValueError("\n".join(problems))
        old.parent.mkdir(parents=True, exist_ok=True)
        _rename(new, old)
        rows.pop()
        Path(journal).write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8", newline="\n")
    return count
