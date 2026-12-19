"""Find files that exist nowhere else. Use it before you delete a folder that looks redundant.

    from electro_context import file_copies
    only_here = file_copies.only_in("C:/Projects/old", ["C:/OneDrive/Projects", "D:/kit.zip"])

Content decides, not the name or the path. Nothing is changed.
"""
import os
import shutil
import tempfile
import zipfile
import zlib
from pathlib import Path

IGNORED = {"desktop.ini", "thumbs.db"}


def _files(folder):
    def fail(error):
        raise error  # an unreadable folder must not look like an empty one

    for d, _, names in os.walk(folder, onerror=fail):
        for name in names:
            if name.lower() not in IGNORED:
                yield Path(d, name)


def _crc(path):
    value = 0
    with open(path, "rb") as f:
        while block := f.read(1 << 20):
            value = zlib.crc32(block, value)
    return value


def _zip_keys(archive):
    for info in archive.infolist():
        if info.is_dir():
            continue
        yield info.file_size, info.CRC
        if info.filename.lower().endswith(".zip"):
            with tempfile.TemporaryFile() as inner:
                shutil.copyfileobj(archive.open(info), inner)
                if zipfile.is_zipfile(inner):
                    with zipfile.ZipFile(inner) as z:
                        yield from _zip_keys(z)


def only_in(folder, places):
    """Return the files of folder whose content is in none of places. A place is a folder or a zip."""
    folder = Path(folder).resolve(strict=True)
    mine = [(p, p.stat().st_size) for p in _files(folder)]
    sizes = {size for _, size in mine}
    known = set()
    for place in places:
        place = Path(place).resolve(strict=True)
        if place.is_dir():
            if place.is_relative_to(folder) or folder.is_relative_to(place):
                raise ValueError(f"{place} and {folder} overlap")
            known |= {(p.stat().st_size, _crc(p)) for p in _files(place) if p.stat().st_size in sizes}
        else:
            with zipfile.ZipFile(place) as z:
                known |= set(_zip_keys(z))
    return [p for p, size in mine if (size, _crc(p)) not in known]
