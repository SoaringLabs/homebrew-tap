# Soaring Labs Homebrew Tap

## Install SnipTick

```sh
brew install --cask soaringlabs/tap/sniptick
```

SnipTick runs on Apple silicon and Intel Macs. Version 0.3.1 requires macOS 14.2 or newer. Open SnipTick from Applications and grant Screen Recording access when prompted.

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

1. Publish the signed, notarized Universal DMG to [SnipTick Releases](https://github.com/SoaringLabs/SnipTick/releases). Keep the filename in the form `SnipTick-v<version>-macos-universal.dmg`.
2. From the tap checkout, run the following command with the new release tag. It prints the published digest for the matching DMG.

   ```sh
   tag=v0.3.1
   gh release view "$tag" --repo SoaringLabs/SnipTick --json assets \
     --jq ".assets[] | select(.name == \"SnipTick-${tag}-macos-universal.dmg\") | .digest"
   ```

3. Update the `version` (without the leading `v`) and `sha256` (without the leading `sha256:`) in [Casks/sniptick.rb](Casks/sniptick.rb). Check the release's supported macOS versions and update the cask requirement and install instructions if they change.
4. Run `brew fetch --cask --force soaringlabs/tap/sniptick` with the tap checkout at the updated commit to verify that Homebrew can download and checksum the DMG, then publish the cask update.
