cask "sniptick" do
  version "0.6.0"
  sha256 "db3c693bc43a0234345889e315368bf0f0c76e7dd80ce8ebab919114b3a47ceb"

  url "https://github.com/SoaringLabs/SnipTick/releases/download/v#{version}/SnipTick-v#{version}-macos-universal.dmg"
  name "SnipTick"
  desc "Menu bar tool for region and window screenshots"
  homepage "https://sniptick.soaring-labs.com/"

  auto_updates true
  depends_on macos: :sonoma

  app "SnipTick.app"
end
