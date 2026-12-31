cask "sniptick" do
  arch arm: "arm64", intel: "amd64"

  version "0.8.0"
  sha256 arm:   "8737c65a392e41cd78f07353f6119092e8978371a640d3e4ea618bdd7c4292ab",
         intel: "9771321b3e9466fca6e324dd064e7e78803715e06c4c10db5167d6fe70162eaa"

  url "https://github.com/SoaringLabs/SnipTick/releases/download/v#{version}/SnipTick-v#{version}-macos-#{arch}.dmg"
  name "SnipTick"
  desc "Menu bar tool for region and window screenshots"
  homepage "https://sniptick.soaring-labs.com/"

  auto_updates true
  depends_on macos: :sonoma

  app "SnipTick.app"
end
