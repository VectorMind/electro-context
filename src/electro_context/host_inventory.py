"""Write a rough picture of this computer to Google Drive, so that people and agents on other hosts can see it.

uv run python -m electro_context.host_inventory            use what Git already knows
uv run python -m electro_context.host_inventory --fetch    ask the remotes of the own repositories first

Writes hosts/<name>.md, hosts/<name>.json, PROJECT-MAP.md and SDKS.md below the root drive_projects.
SDKS.md shows version and disk space of the vendor SDKs of all computers, see sdks.py.
Only reads repositories, apart from the fetch. Paths come from the roots in config/README.md.
"""
import argparse
import json
import os
import re
import socket
import subprocess
import tomllib
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

from electro_context import sdks
from electro_context.sdks import disk_size

HERE = Path(__file__).resolve().parents[2]
ENV = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "GIT_SSH_COMMAND": "ssh -o BatchMode=yes -o ConnectTimeout=10"}
ENTRY = re.compile(r"""^(\w+):\s*\{root:\s*(\w+),\s*path:\s*["']?([^"',}]+)["']?""")
ROOT_NAMES = {"dev": "dev", "drive_projects": "Google Drive Projects", "onedrive": "OneDrive", "old_projects": "local Projects"}


def load_roots():
    with open(HERE / "config/host.example.toml", "rb") as f:
        roots = tomllib.load(f)["roots"]
    chosen = os.environ.get("ELECTRO_HOST_CONFIG")
    local = Path(chosen) if chosen else Path.home() / ".config/electro-context/host.toml"
    if chosen or local.exists():
        with open(local, "rb") as f:
            roots |= tomllib.load(f).get("roots", {})
    return {k: Path(v).expanduser() for k, v in roots.items()}


def git(repo, *args, timeout=60):
    try:
        r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, encoding="utf-8",
                           errors="replace", env=ENV, timeout=timeout)
    except subprocess.TimeoutExpired:
        return None
    return r.stdout.strip() if r.returncode == 0 else None


def find_repos(dev):
    """<organization>/<repository>, and public/<owner>/<repository>. Returns repositories and other folders."""
    repos, other = [], []
    folders = lambda p: sorted((c for c in p.iterdir() if c.is_dir() and not c.name.startswith(".")), key=lambda c: c.name.lower())
    owners = [o for o in folders(dev) if o.name != "public"] + (folders(dev / "public") if (dev / "public").is_dir() else [])
    for owner in owners:
        for child in folders(owner):
            (repos if (child / ".git").exists() else other).append(child.relative_to(dev).as_posix())
    return repos, other


def describe(dev, name, fetch):
    p = dev / name
    own = not name.startswith("public/")
    fetched = git(p, "fetch", "--quiet", timeout=90) is not None if fetch and own else None
    commit = (git(p, "log", "-1", "--format=%h|%cs") or "|").split("|")
    counts = (git(p, "rev-list", "--left-right", "--count", "HEAD...@{upstream}") or "").split()
    status = git(p, "status", "--porcelain")
    remote = git(p, "remote", "get-url", "origin") or ""
    row = {"path": name, "own": own, "remote": re.sub(r"//[^/@]+@", "//", remote), "branch": git(p, "branch", "--show-current") or "detached",
           "commit": commit[0], "date": commit[1], "changed_files": None if status is None else len(status.splitlines()),
           "ahead": int(counts[0]) if counts else None, "behind": int(counts[1]) if counts else None}
    if fetched is False:
        row["fetch_failed"] = True
    return row


def state(r):
    s = []
    if r["changed_files"] is None:
        s.append("not readable")
    elif r["changed_files"]:
        s.append(f"{r['changed_files']} changed file{'s' * (r['changed_files'] > 1)}")
    if r["ahead"]:
        s.append(f"{r['ahead']} not pushed")
    if r["behind"] and r["own"]:
        s.append(f"{r['behind']} behind")
    if r["own"] and r["ahead"] is None:
        s.append("no upstream branch")
    if r.get("fetch_failed"):
        s.append("remote not reached")
    return ", ".join(s) or "clean"


def local_projects(root):
    if not root.is_dir():
        return []
    rows = []
    for a in sorted(c for c in root.iterdir() if c.is_dir()):
        children = sorted(c.name for c in a.iterdir() if c.is_dir())
        rows.append({"path": a.name, "gb": round(disk_size(a) / 1e9, 1), "folders": children})
    return rows


def entries(text):
    """(key, root, path) of each manifest entry, in the one-line and in the indented form."""
    key, block = None, {}
    for line in [*text.splitlines(), "end:"]:
        if m := re.match(r"\s+(root|path):\s*[\"']?([^\"'#]+)", line):
            block.setdefault(m[1], m[2].strip())  # a nested block comes later and must not win
            continue
        if line[:1].isspace():
            continue
        if {"root", "path"} <= block.keys():
            yield key, block["root"], block["path"]
        key, block = line.split(":", 1)[0], {}
        if m := ENTRY.match(line):
            yield m[1], m[2], m[3].strip()


def project_map(roots):
    """Every project that has a manifest, with all its places."""
    out = {}
    homes = [("electro-context", HERE / "projects", "dev", "VectorMind/electro-context/projects"), ("OneDrive/Projects", roots["onedrive"] / "Projects", "onedrive", "Projects")]
    for lead, folder, root, rel in homes:
        for f in sorted(folder.glob("*/project.yaml")) if folder.is_dir() else []:
            places = {k: [] for k in ROOT_NAMES}
            places[root].append(f"{rel}/{f.parent.name}")
            st = "active" if lead == "electro-context" else "stored"
            text = f.read_text(encoding="utf-8")
            if m := re.search(r"^state:\s*(\w+)", text, re.M):
                st = m[1]
            for key, where, path in entries(text):
                tool_or_article = key == "cad_workflow" or ".github.io" in path
                if where in places and not tool_or_article and path not in places[where]:
                    places[where].append(path)
            out[f.parent.name] = {"led_from": lead, "state": st, "places": places}
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--fetch", action="store_true")
    fetch = ap.parse_args().fetch
    roots = load_roots()
    drive, dev = roots["drive_projects"], roots["dev"]
    if not drive.is_dir():
        raise SystemExit(f"Google Drive folder not found: {drive}. Set drive_projects, see config/README.md")
    host = socket.gethostname().split(".")[0].lower()
    when = datetime.now().astimezone()
    names, other = find_repos(dev) if dev.is_dir() else ([], [])
    with ThreadPoolExecutor(6) as ex:
        repos = list(ex.map(lambda n: describe(dev, n, fetch), names))
    local = local_projects(roots["old_projects"])
    places = sdks.places(roots["old_projects"] / "sdk", str(roots.get("sdk", "~/sdk")))
    out = drive / "hosts"
    out.mkdir(exist_ok=True)
    data = {"host": host, "written": when.isoformat(timespec="minutes"), "remotes_checked": fetch, "roots": {k: str(v) for k, v in roots.items()},
            "repositories": repos, "not_repositories": other, "local_projects": local, "sdks": places}
    (out / f"{host}.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

    own, public = [r for r in repos if r["own"]], [r for r in repos if not r["own"]]
    attention = [r for r in own if state(r) != "clean"]
    t = [f"# {host}", "", f"Written by a script on {when:%Y-%m-%d at %H:%M}. " + ("Remotes of the own repositories were checked." if fetch else "Remotes were not checked, so \"behind\" may be out of date.") + " Do not edit.", "",
         f"{len(own)} own repositories, {len(public)} of others" + (f". {len(attention)} of the own ones need attention." if attention else ". All own ones are clean."), "",
         f"## Own repositories in `{dev}`", "", "| Repository | Branch | Commit | Date | State |", "| --- | --- | --- | --- | --- |"]
    t += [f"| `{r['path']}` | {r['branch']} | `{r['commit']}` | {r['date']} | {state(r)} |" for r in own]
    t += ["", f"## Repositories of others in `{dev / 'public'}`", "", "| Repository | Commit | Date | State |", "| --- | --- | --- | --- |"]
    t += [f"| `{r['path'].removeprefix('public/')}` | `{r['commit']}` | {r['date']} | {state(r)} |" for r in public]
    if other:
        t += ["", "## Folders in dev that are not repositories", ""] + [f"- `{o}`" for o in other]
    t += ["", f"## Local downloads in `{roots['old_projects']}`", ""]
    t += ["| Folder | Size | Contains |", "| --- | ---: | --- |"] + [f"| `{r['path']}` | {r['gb']} GB | {', '.join(r['folders'])} |" for r in local] if local else ["None."]
    t += ["", "## Vendor SDKs", "", *sdks.index([data]), "", "All computers together are in [SDKS.md](../SDKS.md)."]
    (out / f"{host}.md").write_text("\n".join(t) + "\n", encoding="utf-8", newline="\n")

    cell = lambda v: "<br>".join(f"`{x}`" for x in v) or "–"
    m = ["# Project map", "", f"One row per project that has a manifest, with all its places. Written by a script on {when:%Y-%m-%d} from the `project.yaml` files in electro-context and OneDrive. Change the manifest, not this file.", "",
         "| Project | State | Led from | " + " | ".join(ROOT_NAMES.values()) + " |", "| --- " * (3 + len(ROOT_NAMES)) + "|"]
    for name, p in sorted(project_map(roots).items(), key=lambda kv: (kv[1]["state"] != "active", kv[0])):
        m.append(f"| **{name}** | {p['state']} | {p['led_from']} | " + " | ".join(cell(p["places"][k]) for k in ROOT_NAMES) + " |")
    (drive / "PROJECT-MAP.md").write_text("\n".join(m) + "\n", encoding="utf-8", newline="\n")
    everyone = [json.loads(f.read_text(encoding="utf-8")) for f in sorted(out.glob("*.json"))]
    k = ["# Installed SDKs", "", "Version and disk space of the vendor SDKs on each computer. Written by a script on " + f"{when:%Y-%m-%d at %H:%M}. Do not edit. The rules are in `config/sdks.md` of electro-context.", "", *sdks.index(everyone)]
    (drive / "SDKS.md").write_text("\n".join(k) + "\n", encoding="utf-8", newline="\n")
    print(f"{host}: {len(own)} own, {len(public)} public, {len(attention)} need attention -> {out}")


if __name__ == "__main__":
    main()
