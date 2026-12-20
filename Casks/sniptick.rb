cask "sniptick" do
  version "0.5.3"
  sha256 "c9cbac677318ddcf61230ce9fb1354d129c8251d26eb143b98a8fd964d5a7cca"

  url "https://github.com/SoaringLabs/SnipTick/releases/download/v#{version}/SnipTick-v#{version}-macos-universal.dmg"
  name "SnipTick"
  desc "Menu bar tool for region and window screenshots"
  homepage "https://sniptick.soaring-labs.com/"

  auto_updates true
  depends_on macos: :sonoma

  app "SnipTick.app"
end
