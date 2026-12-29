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

  # JetBrains Mono, by JetBrains (https://www.jetbrains.com/lp/mono/).
  resource "jetbrains_mono_regular" do
    url "https://raw.githubusercontent.com/JetBrains/JetBrainsMono/v2.304/fonts/ttf/JetBrainsMono-Regular.ttf"
    sha256 "a0bf60ef0f83c5ed4d7a75d45838548b1f6873372dfac88f71804491898d138f"
  end

  resource "jetbrains_mono_extra_bold" do
    url "https://raw.githubusercontent.com/JetBrains/JetBrainsMono/v2.304/fonts/ttf/JetBrainsMono-ExtraBold.ttf"
    sha256 "8e501d3a6a883e83ea4f7852804fb0894cebdd67751bb1006b37a476cef34cd6"
  end

  resource "jetbrains_mono_italic" do
    url "https://raw.githubusercontent.com/JetBrains/JetBrainsMono/v2.304/fonts/ttf/JetBrainsMono-Italic.ttf"
    sha256 "9d0a1f7a708e6af183f1193b7e81d40da294f5c67682c085d8401c60aac8ded4"
  end

  resource "jetbrains_mono_extra_bold_italic" do
    url "https://raw.githubusercontent.com/JetBrains/JetBrainsMono/v2.304/fonts/ttf/JetBrainsMono-ExtraBoldItalic.ttf"
    sha256 "ec3a860fa87d0a3b1451277d1c2f3072f5ba19d2367aec54f7169d5710872610"
  end

  resource "jetbrains_mono_license" do
    url "https://raw.githubusercontent.com/JetBrains/JetBrainsMono/v2.304/OFL.txt"
    sha256 "30f0c136e3c88e422d0791acd97238870f9054a9729bc34cf2ff0d4ed8cac4ad"
  end

  # Commit Mono, by Eigil Nikolajsen (https://commitmono.com).  The zip holds the
  # OTF files and license.txt.
  resource "commit_mono" do
    url "https://github.com/eigilnikolajsen/commit-mono/releases/download/v1.143/CommitMono-1.143.zip"
    sha256 "f7d1f26a7c7554800a996f76f5d706bf0648b936ca2a66b5bc4d46e3a2c49ed0"
  end

  resource "ibm_plex_mono_regular" do
    url "https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/ibmplexmono/IBMPlexMono-Regular.ttf"
    sha256 "6a3412f058c7d8dfd9170c41e85ade48e5156ecb89356110ca57a0a27734af46"
  end

  resource "ibm_plex_mono_bold" do
    url "https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/ibmplexmono/IBMPlexMono-Bold.ttf"
    sha256 "ac27abd6450a64dd94467580a02fe6235156d5b92f2926ebbc8e7489df64e0be"
  end

  resource "ibm_plex_mono_italic" do
    url "https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/ibmplexmono/IBMPlexMono-Italic.ttf"
    sha256 "3362fc791b0652193328b862c1c5f23a789bc7288b1617fa63302f88689a2a34"
  end

  resource "ibm_plex_mono_bold_italic" do
    url "https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/ibmplexmono/IBMPlexMono-BoldItalic.ttf"
    sha256 "af4e05a761e98c1adf064c48a6352c9bec1a6ad70982cd2a544149323391f98e"
  end

  resource "ibm_plex_mono_license" do
    url "https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/ibmplexmono/OFL.txt"
    sha256 "7e6b2818edbd8f6a01ae80641cc8f16a51080d08fb4e532be3a0b6f74adb07da"
  end

  resource "geist_mono_roman" do
    url "https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/geistmono/GeistMono%5Bwght%5D.ttf"
    sha256 "d00e590b8eb3a59acc329b2d044fd143ae935090b7da33199ebee27cc7de8196"
  end

  resource "geist_mono_italic" do
    url "https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/geistmono/GeistMono-Italic%5Bwght%5D.ttf"
    sha256 "70c15be47d55f637197f7e38570dbca16b35777ea647dc3598f61bf3961d2b0d"
  end

  resource "geist_mono_license" do
    url "https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/geistmono/OFL.txt"
    sha256 "1781d2806a07d91c4edf4740b88449fab7d0eadad53f7c351b94cd4d4eb8c00f"
  end

  resource "pt_mono_regular" do
    url "https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/ptmono/PTM55FT.ttf"
    sha256 "cbe732b3b8fd211fd986ebdfc9b870ddeca4faab0bb5425fc509b37f9b4ac804"
  end

  resource "pt_mono_license" do
    url "https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/ptmono/OFL.txt"
    sha256 "511125dc85198375795fdbc109d088654d3b7f9dbd3ccb7bf93d844aef0b153c"
  end

  resource "line_seed_jp_regular" do
    url "https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/lineseedjp/LINESeedJP-Regular.ttf"
    sha256 "5bd423688e032442b377e14687a629e7b2429998c10b9b06936537e7263493a5"
  end

  resource "line_seed_jp_bold" do
    url "https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/lineseedjp/LINESeedJP-Bold.ttf"
    sha256 "53490f437af892d2ae7cf3bdc5ebef9db33ded119d2a53a6d447ac451d61fbd7"
  end

  resource "line_seed_jp_license" do
    url "https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/lineseedjp/OFL.txt"
    sha256 "1cfc3752ddd076bc7d461b6680e42a345f2579f91319fa04192b754b3b993f65"
  end

  resource "ibm_plex_sans_jp_regular" do
    url "https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/ibmplexsansjp/IBMPlexSansJP-Regular.ttf"
    sha256 "372f8bba95f386856ae435dc0e69f08db1cac29bed513d99171a0ae2d307ba2a"
  end

  resource "ibm_plex_sans_jp_bold" do
    url "https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/ibmplexsansjp/IBMPlexSansJP-Bold.ttf"
    sha256 "bd8a98b9b55c9ea3f0fa1ed094c15981788cc9a41b0357f4453014fd1d44da19"
  end

  resource "ibm_plex_sans_jp_license" do
    url "https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/ibmplexsansjp/OFL.txt"
    sha256 "7e6b2818edbd8f6a01ae80641cc8f16a51080d08fb4e532be3a0b6f74adb07da"
  end

  resource "zen_maru_gothic_regular" do
    url "https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/zenmarugothic/ZenMaruGothic-Regular.ttf"
    sha256 "a0c0b53543e0993ae2225e629c833f3d51495ad31720694ff112ce4ce11111ef"
  end

  resource "zen_maru_gothic_bold" do
    url "https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/zenmarugothic/ZenMaruGothic-Bold.ttf"
    sha256 "fe24426b9c8b5523a0146a8235c8674eccf0493af354a53ec895c3596d9eb745"
  end

  resource "zen_maru_gothic_license" do
    url "https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/zenmarugothic/OFL.txt"
    sha256 "2a20cf7ce1909d8ee1e949095d340f7d7656705f7c810a2d6faf56800ad0cb3d"
  end

  resource "klee_one_regular" do
    url "https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/kleeone/KleeOne-Regular.ttf"
    sha256 "bf4063f030cc2ae6adf0a11424a1888e5c0eb4438f1f6d02f52294af868e9b3a"
  end

  resource "klee_one_semi_bold" do
    url "https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/kleeone/KleeOne-SemiBold.ttf"
    sha256 "b031ec426c23ca1143ef1f7d58bee7a79efe119ed654152f121c922202b303fd"
  end

  resource "klee_one_license" do
    url "https://raw.githubusercontent.com/google/fonts/d50d12f162efc7bde4ce60f64b03949c56c9f317/ofl/kleeone/OFL.txt"
    sha256 "e376b0df8e8a2345a9533db6f0a5333a1107975569ad9d1973a7ee557161ca38"
  end

  resource "go_fonts" do
    url "https://go.googlesource.com/image/+archive/refs/heads/master/font/gofont/ttfs.tar.gz"
    sha256 "a2a69ac17d46b1b4ae8c28b2077e2b626dd02d03f9f6466d38c456f65cf676b7"
  end

  def install
    _stage
    _compile

    (share / "fonts").install Dir["build/*.otf"]
    (share / "fonts/licenses").install Dir["*-OFL.txt"]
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
    resource("jetbrains_mono_regular").stage { buildpath.install Dir["*.ttf"] }
    resource("jetbrains_mono_extra_bold").stage { buildpath.install Dir["*.ttf"] }
    resource("jetbrains_mono_italic").stage { buildpath.install Dir["*.ttf"] }
    resource("jetbrains_mono_extra_bold_italic").stage { buildpath.install Dir["*.ttf"] }
    resource("jetbrains_mono_license").stage { buildpath.install "OFL.txt" => "JetBrainsMono-OFL.txt" }
    resource("commit_mono").stage do
      buildpath.install Dir["**/CommitMono-{400,700}-{Regular,Italic}.otf"]
      buildpath.install Dir["**/license.txt"].first => "CommitMono-OFL.txt"
    end
    resource("ibm_plex_mono_regular").stage { buildpath.install Dir["*.ttf"] }
    resource("ibm_plex_mono_bold").stage { buildpath.install Dir["*.ttf"] }
    resource("ibm_plex_mono_italic").stage { buildpath.install Dir["*.ttf"] }
    resource("ibm_plex_mono_bold_italic").stage { buildpath.install Dir["*.ttf"] }
    resource("ibm_plex_mono_license").stage { buildpath.install "OFL.txt" => "IBMPlexMono-OFL.txt" }
    resource("geist_mono_roman").stage { buildpath.install Dir["*.ttf"].first => "GeistMono[wght].ttf" }
    resource("geist_mono_italic").stage { buildpath.install Dir["*.ttf"].first => "GeistMono-Italic[wght].ttf" }
    resource("geist_mono_license").stage { buildpath.install "OFL.txt" => "GeistMono-OFL.txt" }
    resource("pt_mono_regular").stage { buildpath.install Dir["*.ttf"] }
    resource("pt_mono_license").stage { buildpath.install "OFL.txt" => "PTMono-OFL.txt" }
    resource("line_seed_jp_regular").stage { buildpath.install Dir["*.ttf"] }
    resource("line_seed_jp_bold").stage { buildpath.install Dir["*.ttf"] }
    resource("line_seed_jp_license").stage { buildpath.install "OFL.txt" => "LINESeedJP-OFL.txt" }
    resource("ibm_plex_sans_jp_regular").stage { buildpath.install Dir["*.ttf"] }
    resource("ibm_plex_sans_jp_bold").stage { buildpath.install Dir["*.ttf"] }
    resource("ibm_plex_sans_jp_license").stage { buildpath.install "OFL.txt" => "IBMPlexSansJP-OFL.txt" }
    resource("zen_maru_gothic_regular").stage { buildpath.install Dir["*.ttf"] }
    resource("zen_maru_gothic_bold").stage { buildpath.install Dir["*.ttf"] }
    resource("zen_maru_gothic_license").stage { buildpath.install "OFL.txt" => "ZenMaruGothic-OFL.txt" }
    resource("klee_one_regular").stage { buildpath.install Dir["*.ttf"] }
    resource("klee_one_semi_bold").stage { buildpath.install Dir["*.ttf"] }
    resource("klee_one_license").stage { buildpath.install "OFL.txt" => "KleeOne-OFL.txt" }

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
    # Square, with BIZ UD Gothic), "jetbrains", "plex", "commit", "geist",
    # "ptmono" (see FAMILIES in src/build.py) or "all" (all eight).
    ENV["GOMONO_SQUARE_VARIANT"] = "all"
    # Uncomment and change this value to resize glyphs from BIZ UD Mincho.
    # ENV["BIZ_UD_SCALE"] = "88"
    # Uncomment and change this value to resize glyphs from BIZ UD Gothic.
    # ENV["BIZ_UD_GOTHIC_SCALE"] = "92"
    # Likewise for the Japanese fonts of the last five.
    # ENV["LINE_SEED_JP_SCALE"] = "95"
    # ENV["IBM_PLEX_SANS_JP_SCALE"] = "93"
    # ENV["ZEN_MARU_GOTHIC_SCALE"] = "95"
    # ENV["KLEE_ONE_SCALE"] = "100"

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
