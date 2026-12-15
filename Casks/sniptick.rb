cask "sniptick" do
  version "0.5.2"
  sha256 "9160842b24b1e2c6b950542b5af0ce8bcf43bb4f41f39502f2a1f3d16069075f"

  url "https://github.com/SoaringLabs/SnipTick/releases/download/v#{version}/SnipTick-v#{version}-macos-universal.dmg"
  name "SnipTick"
  desc "Menu bar tool for region and window screenshots"
  homepage "https://sniptick.soaring-labs.com/"

  auto_updates true
  depends_on macos: :sonoma

  app "SnipTick.app"
end
