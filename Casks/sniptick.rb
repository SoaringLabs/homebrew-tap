cask "sniptick" do
  version "0.4.0"
  sha256 "49cad82ab45a90be7d31be6b8e367efaf7f1cd91dd361f8557391827e3822e6e"

  url "https://github.com/SoaringLabs/SnipTick/releases/download/v#{version}/SnipTick-v#{version}-macos-universal.dmg"
  name "SnipTick"
  desc "Menu bar tool for region and window screenshots"
  homepage "https://sniptick.soaring-labs.com/"

  auto_updates true
  depends_on macos: :sonoma

  app "SnipTick.app"
end
