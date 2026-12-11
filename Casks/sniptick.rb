cask "sniptick" do
  version "0.5.0"
  sha256 "3d307a22c005f4714b8b53b02294cad16d3f971a6a44ed6975755b1f7a40e149"

  url "https://github.com/SoaringLabs/SnipTick/releases/download/v#{version}/SnipTick-v#{version}-macos-universal.dmg"
  name "SnipTick"
  desc "Menu bar tool for region and window screenshots"
  homepage "https://sniptick.soaring-labs.com/"

  auto_updates true
  depends_on macos: :sonoma

  app "SnipTick.app"
end
