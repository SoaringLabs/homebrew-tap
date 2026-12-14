cask "sniptick" do
  version "0.5.1"
  sha256 "3bcaf42554111eb63120d6b813c3b6f88d3229c0fb4d84c03166eb8537ed0710"

  url "https://github.com/SoaringLabs/SnipTick/releases/download/v#{version}/SnipTick-v#{version}-macos-universal.dmg"
  name "SnipTick"
  desc "Menu bar tool for region and window screenshots"
  homepage "https://sniptick.soaring-labs.com/"

  auto_updates true
  depends_on macos: :sonoma

  app "SnipTick.app"
end
