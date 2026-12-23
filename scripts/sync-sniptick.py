"""Sync the cask with SnipTick's latest stable macOS DMGs."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.request import urlopen

CASK = Path("Casks/sniptick.rb")
VERSION = r"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}"
RELEASE = "https://github.com/SoaringLabs/SnipTick/releases/download/"


def targets(version):
    return ("arm64", "amd64") if tuple(map(int, version.split("."))) >= (0, 6, 1) else ("universal",)


def stanza(version, checksums):
    arch = "universal"
    lines = []
    if "universal" in checksums:
        hashes = f'"{checksums["universal"]}"'
    else:
        lines.extend(['  arch arm: "arm64", intel: "amd64"', ""])
        arch = "#{arch}"
        hashes = f'arm:   "{checksums["arm64"]}",\n         intel: "{checksums["amd64"]}"'
    template = RELEASE + 'v#{version}/SnipTick-v#{version}-macos-' + arch + '.dmg'
    lines.extend([f'  version "{version}"', f'  sha256 {hashes}', "", f'  url "{template}"'])
    return "\n".join(lines)


def update(text, release):
    tag = release["tag_name"]
    if release["draft"] or release["prerelease"] or not re.fullmatch("v" + VERSION, tag):
        raise ValueError(f"Expected a stable release, got {tag!r}")
    version = tag[1:]
    current, = re.findall(rf'^  version "({VERSION})"$', text, re.M)
    if tuple(map(int, version.split("."))) < tuple(map(int, current.split("."))):
        raise ValueError(f"Refusing downgrade from {current} to {version}")
    hashes = re.findall(r'"([0-9a-f]{64})"', text)
    previous = stanza(current, dict(zip(targets(current), hashes, strict=True)))
    if text.count(previous) != 1:
        raise ValueError("Unexpected cask architecture, checksum or URL template")

    checksums = {}
    for arch in targets(version):
        name = f"SnipTick-{tag}-macos-{arch}.dmg"
        asset, = [a for a in release["assets"] if a["name"] == name]
        url = f"{RELEASE}{tag}/{name}"
        digest = asset["digest"]
        if (asset["state"] != "uploaded" or asset["browser_download_url"] != url
                or not re.fullmatch(r"sha256:[0-9a-f]{64}", digest or "")):
            raise ValueError(f"Missing or invalid metadata for {name}")
        if version != current:
            with urlopen(url, timeout=60) as response:
                actual = hashlib.file_digest(response, "sha256").hexdigest()
            if digest != "sha256:" + actual:
                raise ValueError(f"Downloaded {name} does not match GitHub's SHA-256")
        checksums[arch] = digest.removeprefix("sha256:")
    replacement = stanza(version, checksums)
    if current == version and previous != replacement:
        raise ValueError("DMG digest changed for the same version")
    return text.replace(previous, replacement)


if __name__ == "__main__":
    release = json.loads(subprocess.check_output([
        "gh", "api", "repos/SoaringLabs/SnipTick/releases/latest",
    ]))
    original = CASK.read_text()
    updated = update(original, release)
    if updated != original:
        CASK.write_text(updated)
    print(release["tag_name"])
