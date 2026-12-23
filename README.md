# Soaring Labs Homebrew Tap

## Install SnipTick

```sh
brew install --cask soaringlabs/tap/sniptick
```

SnipTick runs on Apple silicon and Intel Macs. The cask requires macOS Sonoma or newer. Open SnipTick from Applications and grant Screen Recording access when prompted.

SnipTick can install updates from within the app. To update it through Homebrew, run:

```sh
brew update
brew upgrade --cask --greedy-auto-updates soaringlabs/tap/sniptick
```

To remove only SnipTick, quit the app and run:

```sh
HOMEBREW_NO_AUTOREMOVE=1 brew uninstall --cask soaringlabs/tap/sniptick
```

## Update the cask after a release

[Sync SnipTick cask](https://github.com/SoaringLabs/homebrew-tap/actions/workflows/sync-sniptick.yml) checks the latest stable release hourly. To sync immediately after publication, run:

```sh
gh workflow run sync-sniptick.yml --repo SoaringLabs/homebrew-tap
```

The workflow checks both arm64 and amd64 DMGs against their GitHub SHA-256 values starting with v0.6.1 (Universal through v0.6.0) before committing the version and checksum. A downgrade or a changed checksum for the same version requires manual review. Review macOS requirements separately when support changes.
