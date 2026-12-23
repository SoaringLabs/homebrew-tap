import hashlib
from io import BytesIO
from pathlib import Path
import runpy
import unittest
from unittest.mock import patch

sync = runpy.run_path(str(Path(__file__).with_name("sync-sniptick.py")))
update = sync["update"]


def release(version):
    tag = "v" + version
    assets = []
    for arch in sync["targets"](version):
        name = f"SnipTick-{tag}-macos-{arch}.dmg"
        assets.append(dict(name=name, state="uploaded",
                           browser_download_url=sync["RELEASE"] + tag + "/" + name,
                           digest="sha256:" + hashlib.sha256(name.encode()).hexdigest()))
    return dict(tag_name=tag, assets=assets, draft=False, prerelease=False)


class SyncTests(unittest.TestCase):
    def setUp(self):
        self.original = 'cask "sniptick" do\n' + sync["stanza"]("0.6.0", {"universal": "a" * 64}) + "\nend\n"
        mock = patch.dict(update.__globals__, {"urlopen": lambda url, timeout: BytesIO(url.split("/")[-1].encode())})
        mock.start()
        self.addCleanup(mock.stop)

    def test_transition_and_future_release(self):
        current = self.original
        for version in ["0.6.1", "0.6.2"]:
            data = release(version)
            current = update(current, data)
            self.assertIn('arch arm: "arm64", intel: "amd64"', current)
            self.assertIn('macos-#{arch}.dmg', current)
            self.assertNotIn("universal", current)
            self.assertEqual(update(current, data), current)
            data["assets"][1]["digest"] = "sha256:" + "a" * 64
            with self.assertRaises(ValueError):
                update(current, data)
        with self.assertRaises(ValueError):
            update(current, release("0.6.1"))

    def test_missing_asset_bad_download_or_wrong_url(self):
        for change in [{"digest": "sha256:" + "b" * 64}, {"browser_download_url": "invalid"}, {"name": "other"}]:
            data = release("0.6.1")
            data["assets"][1].update(change)
            with self.assertRaises(ValueError):
                update(self.original, data)
