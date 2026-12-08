cask "sniptick" do
  version "0.3.1"
  sha256 "cd67e7d083ae68369123ee533357598727136f91d7f809cfd479b06b5a6d07f6"

  url "https://github.com/SoaringLabs/SnipTick/releases/download/v#{version}/SnipTick-v#{version}-macos-universal.dmg"
  name "SnipTick"
  desc "Menu bar tool for region and window screenshots"
  homepage "https://sniptick.soaring-labs.com/"

  auto_updates true
  depends_on macos: :sonoma

  app "SnipTick.app"
end
