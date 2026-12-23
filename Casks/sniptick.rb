cask "sniptick" do
  arch arm: "arm64", intel: "amd64"

  version "0.6.1"
  sha256 arm:   "cbebdc009f7df86a866850d2d5e2c11205bdc22a159abaea23dc515973000c00",
         intel: "e343bbede0a39d20ac5d3ef7d0fa4973cd22f51c3e6321aefaca3abaaad9810a"

  url "https://github.com/SoaringLabs/SnipTick/releases/download/v#{version}/SnipTick-v#{version}-macos-#{arch}.dmg"
  name "SnipTick"
  desc "Menu bar tool for region and window screenshots"
  homepage "https://sniptick.soaring-labs.com/"

  auto_updates true
  depends_on macos: :sonoma

  app "SnipTick.app"
end
