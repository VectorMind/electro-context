"""Vendor SDKs of one computer, with version and disk space. Standard library only.

host_inventory uses it for the computer it runs on, and on Windows also sends this file into each WSL distribution:
    wsl -d Ubuntu -- python3 - ~/sdk < sdks.py

Each vendor folder may hold an sdk.json with the versions, such as {"ESP-IDF": "v5.5.7"}. The install scripts write it.
"""
import json
import os
import subprocess
import sys
from pathlib import Path


def disk_size(path):
    """Bytes used on disk. Does not follow links, and counts a file with several names once."""
    total, seen = 0, set()
    prefix = "\\\\?\\" if os.name == "nt" else ""
    for d, folders, files in os.walk(prefix + str(Path(path).resolve())):
        if os.name == "nt":  # a junction is not a link for Python, and one can point to its own parent
            folders[:] = [f for f in folders if not os.path.isjunction(os.path.join(d, f))]
        for f in files:
            try:
                st = os.lstat(os.path.join(d, f))
            except OSError:
                continue
            if st.st_nlink > 1:
                if (st.st_dev, st.st_ino) in seen:
                    continue
                seen.add((st.st_dev, st.st_ino))
            total += st.st_blocks * 512 if hasattr(st, "st_blocks") else st.st_size
    return total


def scan(root):
    """One row for each vendor folder below root."""
    root = Path(root).expanduser()
    rows = []
    for vendor in sorted(c for c in root.iterdir() if c.is_dir()) if root.is_dir() else []:
        try:
            versions = json.loads((vendor / "sdk.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            versions = {}
        parts = sorted(((c.name, disk_size(c)) for c in vendor.iterdir() if c.is_dir()), key=lambda p: -p[1])
        loose = sum(f.lstat().st_size for f in vendor.iterdir() if f.is_file())
        rows.append({"vendor": vendor.name, "versions": versions, "gb": round((sum(s for _, s in parts) + loose) / 1e9, 2),
                     "parts": [{"name": n, "gb": round(s / 1e9, 2)} for n, s in parts]})
    return rows


def wsl_distributions():
    """Name and size of the disk file of each WSL distribution, without Docker's own."""
    import winreg
    out = []
    try:
        base = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Lxss")
    except OSError:
        return out
    for i in range(winreg.QueryInfoKey(base)[0]):
        with winreg.OpenKey(base, winreg.EnumKey(base, i)) as key:
            try:
                name, folder = (winreg.QueryValueEx(key, v)[0] for v in ("DistributionName", "BasePath"))
            except OSError:
                continue
        disk = Path(folder.removeprefix("\\\\?\\")) / "ext4.vhdx"
        if not name.startswith("docker-desktop"):
            out.append((name, round(disk.stat().st_size / 1e9, 1) if disk.exists() else None))
    return out


def scan_wsl(name, root="~/sdk"):
    """The same scan inside a WSL distribution. None if it did not work."""
    try:
        r = subprocess.run(["wsl.exe", "-d", name, "--", "python3", "-", root], input=Path(__file__).read_bytes(), capture_output=True, timeout=300)
        return json.loads(r.stdout) if r.returncode == 0 else None
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return None


def places(windows_root, linux_root="~/sdk"):
    """Every place with SDKs on this computer: where, folder, vendors, and for WSL the size of its disk file."""
    if os.name != "nt":
        return [{"where": "Linux", "folder": linux_root, "vendors": scan(linux_root)}]
    out = [{"where": "Windows", "folder": str(windows_root), "vendors": scan(windows_root)}]
    for name, gb in wsl_distributions():
        out.append({"where": f"WSL {name}", "folder": linux_root, "vendors": scan_wsl(name, linux_root), "disk_file_gb": gb})
    return out


def versions_text(row):
    return ", ".join(f"{k} {v}" for k, v in row["versions"].items()) or "not recorded"


def index(hosts):
    """Markdown lines with the SDKs of all computers, from their inventory files."""
    t = ["| Computer | Place | Vendor | Versions | Size |", "| --- | --- | --- | --- | ---: |"]
    notes = []
    for h in hosts:
        date = h["written"][:10]
        if "sdks" not in h:
            notes.append(f"- **{h['host']}**: written on {date}, before SDKs were measured. Run the inventory there again.")
            continue
        for p in h["sdks"]:
            if p["vendors"] is None:
                notes.append(f"- **{h['host']}**, {p['where']}: could not be read on {date}.")
                continue
            for r in p["vendors"]:
                t.append(f"| {h['host']} | {p['where']}, `{p['folder']}` | {r['vendor']} | {versions_text(r)} | {r['gb']:.2f} GB |")
            if p["vendors"]:
                t.append(f"| {h['host']} | {p['where']} | **All** | | **{sum(r['gb'] for r in p['vendors']):.2f} GB** |")
            if p.get("disk_file_gb"):
                notes.append(f"- **{h['host']}**, {p['where']}: its disk file takes {p['disk_file_gb']} GB on Windows, for everything in it. It does not shrink by itself after a deletion.")
        notes.append(f"- **{h['host']}** was measured on {date}.")
    return [*t, "", *notes]


if __name__ == "__main__":
    print(json.dumps(scan(sys.argv[1] if len(sys.argv) > 1 else "~/sdk")))
