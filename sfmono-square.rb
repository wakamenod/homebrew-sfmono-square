# frozen_string_literal: true

# Formula to install the font: SF Mono Square
class SfmonoSquare < Formula
  desc "Square-sized SF Mono + Japanese fonts + nerd-fonts"
  homepage "https://github.com/delphinus/homebrew-sfmono-square"
  # url "https://github.com/delphinus/homebrew-sfmono-square/archive/v3.2.6.tar.gz"
  url "file:///Users/wakame/Projects/github/homebrew-sfmono-square"
  # sha256 "ebcde3c177b1efefbcc4b5689fe0cc456b7a3272f40cc83d9c95121a85da7a9a"
  version "3.2.6"
  # head "https://github.com/delphinus/homebrew-sfmono-square.git"

  depends_on "fontforge" => :build
  depends_on "fonttools" => :build
  depends_on "python@3.15" => :build
  depends_on "pod2man" => :build

  resource "shippori_mincho_regular" do
    url "https://github.com/google/fonts/raw/main/ofl/shipporimincho/ShipporiMincho-Regular.ttf"
    sha256 "769b5269f0f9bc6534b352c0e6bd856a566e03ff788f107191c2d835863570b2"
  end

  resource "shippori_mincho_bold" do
    url "https://github.com/google/fonts/raw/main/ofl/shipporimincho/ShipporiMincho-Bold.ttf"
    sha256 "63bc4eddc74793f671c3ab827c5175e773ffbe569d0bf50ee65375ea9e3bc286"
  end

  resource "biz_ud_mincho_regular" do
    url "https://github.com/google/fonts/raw/main/ofl/bizudmincho/BIZUDMincho-Regular.ttf"
    sha256 "468ee6d9b149ca144809e03841bf18740ecf014e055a00da6ecaf1aaf4165af2"
  end

  resource "biz_ud_mincho_bold" do
    url "https://github.com/google/fonts/raw/main/ofl/bizudmincho/BIZUDMincho-Bold.ttf"
    sha256 "1f077f8f84c1e09d5c4acdd6828048180c2f733ae5ae13271f48cf01bee4ae83"
  end

  resource "biz_ud_mincho_license" do
    url "https://github.com/google/fonts/raw/main/ofl/bizudmincho/OFL.txt"
    sha256 "ef0ed524b3bd012f37015e986809eed6f67905456ebfc1ebd7fcc2765282ee01"
  end

  resource "biz_ud_gothic_regular" do
    url "https://github.com/google/fonts/raw/main/ofl/bizudgothic/BIZUDGothic-Regular.ttf"
    sha256 "709fcd41e3209fb765da750472f55ccdf925653e9fa7e1eb007cb65c8f749c75"
  end

  resource "biz_ud_gothic_bold" do
    url "https://github.com/google/fonts/raw/main/ofl/bizudgothic/BIZUDGothic-Bold.ttf"
    sha256 "98a528b6b638463041968783cc0f63adaf4cdc26f5398afed68bab712d1113f3"
  end

  resource "biz_ud_gothic_license" do
    url "https://github.com/google/fonts/raw/main/ofl/bizudgothic/OFL.txt"
    sha256 "e753d7155d53c747d037a445e584c8ecfca6dd79846db610417e282a736b28bc"
  end

  # OpenMono, by Anomaly (https://openmono.com).  The zip holds the TTF files
  # and OFL.txt.
  resource "openmono" do
    url "https://github.com/anomalyco/openmono/releases/download/v1.002/OpenMono-1.002.zip"
    sha256 "2b07d38113893d8cac6398ab05d27f360ab505d0a413eb1834df0da3ded1613b"
  end

  resource "go_fonts" do
    url "https://go.googlesource.com/image/+archive/refs/heads/master/font/gofont/ttfs.tar.gz"
    sha256 "a2a69ac17d46b1b4ae8c28b2077e2b626dd02d03f9f6466d38c456f65cf676b7"
  end

  def install
    _stage
    _compile

    (share / "fonts").install Dir["build/*.otf"]
    (share / "fonts/licenses").install "BIZUDMincho-OFL.txt", "BIZUDGothic-OFL.txt", "OpenMono-OFL.txt"
    (share / "fonts/src").install Dir["*.otf"]
    (share / "fonts/src").install Dir["*.ttf"]

    dir = "script/convert_codepoints"
    system "#{Formula['pod2man'].opt_bin}/pod2man", "#{dir}/convert_codepoints", "#{dir}/convert_codepoints.1"
    bin.install "#{dir}/convert_codepoints"
    man1.install "#{dir}/convert_codepoints.1"
  end

  def _stage
    resource("shippori_mincho_regular").stage { buildpath.install Dir["*.ttf"] }
    resource("shippori_mincho_bold").stage { buildpath.install Dir["*.ttf"] }
    resource("biz_ud_mincho_regular").stage { buildpath.install Dir["*.ttf"] }
    resource("biz_ud_mincho_bold").stage { buildpath.install Dir["*.ttf"] }
    resource("biz_ud_mincho_license").stage { buildpath.install "OFL.txt" => "BIZUDMincho-OFL.txt" }
    resource("biz_ud_gothic_regular").stage { buildpath.install Dir["*.ttf"] }
    resource("biz_ud_gothic_bold").stage { buildpath.install Dir["*.ttf"] }
    resource("biz_ud_gothic_license").stage { buildpath.install "OFL.txt" => "BIZUDGothic-OFL.txt" }
    resource("openmono").stage do
      buildpath.install Dir["**/ttf/OpenMono-{Regular,Bold,Italic,BoldItalic}.ttf"]
      buildpath.install Dir["**/OFL.txt"].first => "OpenMono-OFL.txt"
    end

    resource("go_fonts").stage do
      system "tar", "-xvf", "ttfs.tar.gz"
      buildpath.install Dir["*"]
    end
  end

  # Uncomment and change this value to enlarge glyphs from Migu1M.
  def _compile
    # Uncomment and change this value to enlarge glyphs from Migu1M.
    # See https://github.com/delphinus/homebrew-sfmono-square/issues/9
    # ENV["MIGU1M_SCALE"] = "82"

    # Which fonts to build: "shippori" (Go Mono Square, with Shippori Mincho),
    # "ud" (Go Mono Square UD, with BIZ UD Mincho), "openmono" (OpenMono
    # Square, with BIZ UD Gothic) or "all" (all three).
    ENV["GOMONO_SQUARE_VARIANT"] = "all"
    # Uncomment and change this value to resize glyphs from BIZ UD Mincho.
    # ENV["BIZ_UD_SCALE"] = "88"
    # Uncomment and change this value to resize glyphs from BIZ UD Gothic.
    # ENV["BIZ_UD_GOTHIC_SCALE"] = "92"

    python = Formula["python@3.15"].opt_bin / "python3.15"
    fontforge_lib = Dir[Formula["fontforge"].opt_lib / "python3*/site-packages"].first
    fonttools_lib = Dir[Formula["fonttools"].opt_libexec / "lib/python3*/site-packages"].first

    system python, "-c", <<~PYTHON
      import sys
      sys.path.append('#{buildpath / 'src'}')
      sys.path.append('#{fontforge_lib}')
      sys.path.append('#{fonttools_lib}')
      import build
      sys.exit(build.build('#{version}'))
    PYTHON
  end
end
