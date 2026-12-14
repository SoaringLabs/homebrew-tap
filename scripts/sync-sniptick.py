"""Sync the cask with SnipTick's latest stable Universal DMG."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.request import urlopen

CASK = Path("Casks/sniptick.rb")
VERSION = r"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}"
RELEASE = "https://github.com/SoaringLabs/SnipTick/releases/download/"


def update(text, release):
    tag = release["tag_name"]
    if release["draft"] or release["prerelease"] or not re.fullmatch("v" + VERSION, tag):
        raise ValueError(f"Expected a stable release, got {tag!r}")
    version = tag[1:]
    name = f"SnipTick-{tag}-macos-universal.dmg"
    asset, = [a for a in release["assets"] if a["name"] == name]
    url = f"{RELEASE}{tag}/{name}"
    digest = asset["digest"]
    if (asset["state"] != "uploaded" or asset["browser_download_url"] != url
            or not re.fullmatch(r"sha256:[0-9a-f]{64}", digest or "")):
        raise ValueError("Missing or invalid public Universal DMG metadata")
    current, = re.findall(rf'^  version "({VERSION})"$', text, re.M)
    checksum, = re.findall(r'^  sha256 "([0-9a-f]{64})"$', text, re.M)
    if f'  url "{url.replace(version, "#{version}")}"' not in text.splitlines():
        raise ValueError("Unexpected cask URL template")
    if tuple(map(int, version.split("."))) < tuple(map(int, current.split("."))):
        raise ValueError(f"Refusing downgrade from {current} to {version}")
    if current == version:
        if digest != "sha256:" + checksum:
            raise ValueError("DMG digest changed for the same version")
        return text

    with urlopen(url, timeout=60) as response:
        actual = hashlib.file_digest(response, "sha256").hexdigest()
    if digest != "sha256:" + actual:
        raise ValueError("Downloaded DMG does not match GitHub's SHA-256")
    return (text.replace(f'  version "{current}"', f'  version "{version}"', 1)
            .replace(f'  sha256 "{checksum}"', f'  sha256 "{actual}"', 1))


if __name__ == "__main__":
    release = json.loads(subprocess.check_output([
        "gh", "api", "repos/SoaringLabs/SnipTick/releases/latest",
    ]))
    original = CASK.read_text()
    updated = update(original, release)
    if updated != original:
        CASK.write_text(updated)
    print(release["tag_name"])
