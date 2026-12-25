cask "sniptick" do
  arch arm: "arm64", intel: "amd64"

  version "0.6.2"
  sha256 arm:   "277a4d9c3ca7a5b472294ac4de6ee7403385269f39ceee6825147f6f02379f17",
         intel: "9a4a382e6dd301d5fd12e21a3c644525edef6071db1928c9e21b0774b40ac834"

  url "https://github.com/SoaringLabs/SnipTick/releases/download/v#{version}/SnipTick-v#{version}-macos-#{arch}.dmg"
  name "SnipTick"
  desc "Menu bar tool for region and window screenshots"
  homepage "https://sniptick.soaring-labs.com/"

  auto_updates true
  depends_on macos: :sonoma

  app "SnipTick.app"
end
