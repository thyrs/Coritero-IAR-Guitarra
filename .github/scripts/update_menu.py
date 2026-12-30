"""Rebuild 000_menu.md from the songs in files_coritos/. Needs only Python 3."""

import re
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[2]
SONGS = ROOT / "files_coritos"
MENU = ROOT / "000_menu.md"

# "HAJ 11", "HAJ#146", "NHA #428" or "#203 Nuevo Himnario Adventista"
HYMNAL = re.compile(
    r"\(?\s*(?:(HAJ|NHA)\s*#?\s*(\d+)|#\s*(\d+)\s+Nuevo Himnario Adventista)\s*\)?",
    re.IGNORECASE,
)


def hymnal(text):
    match = HYMNAL.search(text)
    if not match:
        return ""
    book = (match[1] or "NHA").upper()
    return f"{book} {int(match[2] or match[3])}"


def sort_key(text):
    """Ignore accents, case and punctuation."""
    plain = unicodedata.normalize("NFKD", text.casefold())
    return "".join(c for c in plain if c.isalnum() or c == " ")


def read_song(path):
    stem = path.stem if path.suffix.lower() == ".xml" else path.name
    title = key = ""
    try:
        root = ET.parse(path).getroot()
        title = root.findtext("title") or ""
        key = (root.findtext("key") or "").strip()
    except ET.ParseError:
        print(f"Warning: not a valid OpenSong XML file: {path.name}")
    # The file name is unique, the title inside the file is not always.
    name = " ".join(HYMNAL.sub(" ", stem).split()).strip(" -,.") or stem
    return name, hymnal(stem) or hymnal(title), key, path.name


def cell(text):
    return re.sub(r"([\\|\[\]*_<>`])", r"\\\1", text)


def main():
    songs = [
        read_song(path)
        for path in SONGS.iterdir()
        if path.is_file()
        and not path.name.startswith(".")
        and path.name.lower() != "desktop.ini"
    ]
    songs.sort(key=lambda song: (sort_key(song[0]), song[3]))

    lines = [
        "# Menú de coritos",
        "",
        "<!-- Generado por .github/scripts/update_menu.py. No editar a mano. -->",
        "",
        f"Total: {len(songs)}. HAJ y NHA (Nuevo Himnario Adventista) indican el himnario y el número.",
        "",
        "| Corito | Himnario | Tono |",
        "| ------ | -------- | ---- |",
    ]
    for name, book, key, filename in songs:
        link = f"{SONGS.name}/{quote(filename)}"
        lines.append(f"| [{cell(name)}]({link}) | {book} | {cell(key)} |")

    MENU.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"{MENU.name}: {len(songs)} songs")


if __name__ == "__main__":
    main()
