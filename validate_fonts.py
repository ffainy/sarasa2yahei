#!/usr/bin/env python3
"""Validate the generated replacement fonts before they are published."""

import sys
from pathlib import Path

from fontTools.ttLib import TTCollection, TTFont

EXPECTED = {
    "msyh.ttc": (("Microsoft YaHei", "Microsoft YaHei UI"), 2),
    "msyhbd.ttc": (("Microsoft YaHei", "Microsoft YaHei UI"), 2),
    "msyhl.ttc": (("Microsoft YaHei", "Microsoft YaHei UI"), 2),
    "simsun.ttc": (("SimSun", "NSimSun"), 2),
    "simsunb.ttf": (("SimSun-ExtB",), 1),
}

MIN_BYTES = 1_000_000
MIN_GLYPHS = 40_000


def load_faces(path):
    if path.suffix.lower() == ".ttc":
        return list(TTCollection(str(path)).fonts)
    return [TTFont(str(path))]


def face_family(font):
    return (font["name"].getDebugName(1) or "").strip()


def face_version(font):
    return (font["name"].getDebugName(5) or "").strip()


def validate_file(path, tag):
    errors = []
    if not path.is_file():
        return [f"{path}: missing"]
    size = path.stat().st_size
    if size < MIN_BYTES:
        errors.append(f"{path}: only {size} bytes")
    try:
        faces = load_faces(path)
    except Exception as exc:
        return [f"{path}: cannot open ({exc})"]

    families, face_count = EXPECTED[path.name]
    if len(faces) != face_count:
        errors.append(f"{path}: expected {face_count} faces, found {len(faces)}")
    found_families = {face_family(face) for face in faces}
    if found_families != set(families):
        errors.append(f"{path}: families {sorted(found_families)} != {sorted(families)}")
    for face in faces:
        family = face_family(face)
        version = face_version(face)
        glyphs = len(face.getGlyphOrder())
        if version not in (tag, f"Version {tag}"):
            errors.append(f"{path}: face {family!r} version {version!r} != {tag!r}")
        if glyphs < MIN_GLYPHS:
            errors.append(f"{path}: face {family!r} only {glyphs} glyphs")
    return errors


def main():
    if len(sys.argv) < 3:
        print("usage: validate_fonts.py <tag> <output-dir> [<output-dir> ...]")
        return 2

    tag = sys.argv[1].removeprefix("v")
    directories = [Path(arg) for arg in sys.argv[2:]]
    errors = []

    for directory in directories:
        if not directory.is_dir():
            errors.append(f"missing output directory: {directory}")
            continue
        for name in EXPECTED:
            path = directory / name
            file_errors = validate_file(path, tag)
            errors.extend(file_errors)
            if not file_errors:
                print(f"OK {path}: version {tag}")

    if errors:
        print("\nValidation failed:", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1

    print(f"All {len(directories)} output directories are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
