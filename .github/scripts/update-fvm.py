#!/usr/bin/env python3
"""Update the pinned FVM version and release-asset digest together."""

import json
import re
import sys
from pathlib import Path

VERSION_PATTERN = re.compile(r"(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)\.(?:0|[1-9]\d*)")
CHECKSUM_PATTERN = re.compile(r'(?<=echo ")[0-9a-f]{64}(?=  fvm\.tar\.gz")')


def version_tuple(version):
    if not VERSION_PATTERN.fullmatch(version):
        raise ValueError(f"Invalid stable version: {version!r}")
    return tuple(map(int, version.split(".")))


def update(root, release):
    current = (root / "VERSION").read_text().strip()
    version = release["tag_name"]
    if release.get("draft") or release.get("prerelease"):
        raise ValueError("Expected a published stable release")
    if version_tuple(version) <= version_tuple(current):
        return False

    name = f"fvm-{version}-linux-x64.tar.gz"
    assets = [asset for asset in release["assets"] if asset["name"] == name]
    if len(assets) != 1 or not re.fullmatch(r"sha256:[0-9a-f]{64}", assets[0].get("digest") or ""):
        raise ValueError(f"Expected one {name} asset with a SHA-256 digest")
    digest = assets[0]["digest"].removeprefix("sha256:")
    definition = root / "sdkcraft.yaml"
    updated, count = CHECKSUM_PATTERN.subn(digest, definition.read_text())
    if count != 1:
        raise ValueError("Expected exactly one FVM archive checksum in sdkcraft.yaml")
    definition.write_text(updated)
    (root / "VERSION").write_text(version + "\n")
    return True


if __name__ == "__main__":
    try:
        release = json.loads(Path(sys.argv[1]).read_text())
        print("Updated FVM" if update(Path.cwd(), release) else "FVM is up to date")
    except (KeyError, OSError, ValueError, IndexError) as exc:
        sys.exit(f"FVM update failed: {exc}")
