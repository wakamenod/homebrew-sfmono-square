# Go Mono Square - patched font: Go Mono and other code fonts + Japanese + Nerd Fonts

This is a fork of [delphinus/homebrew-sfmono-square][upstream] (SF Mono Square). It builds eight font families:

| Family | Files | ASCII | Japanese |
|---|---|---|---|
| **Go Mono Square** | `GoMonoSquare-{Mono,Bold,Italic,Bold-Italic}.otf` | Go Mono | Shippori Mincho, 82% |
| **Go Mono Square UD** | `GoMonoSquareUD-{Mono,Bold,Italic,Bold-Italic}.otf` | Go Mono | BIZ UD Mincho, 88% |
| **OpenMono Square** | `OpenMonoSquare-{Mono,Bold,Italic,Bold-Italic}.otf` | OpenMono | BIZ UD Gothic, 92% |
| **JB Mono Square** | `JBMonoSquare-{Regular,Bold,Italic,BoldItalic}.otf` | JetBrains Mono | LINE Seed JP, 95% |
| **Oxo Mono Square** | `OxoMonoSquare-{Regular,Bold,Italic,BoldItalic}.otf` | IBM Plex Mono | IBM Plex Sans JP, 93% |
| **Commit Mono Square** | `CommitMonoSquare-{Regular,Bold,Italic,BoldItalic}.otf` | Commit Mono | Zen Maru Gothic, 95% |
| **Geist Mono Square** | `GeistMonoSquare-{Regular,Bold,Italic,BoldItalic}.otf` | Geist Mono | LINE Seed JP, 95% |
| **Pencil Mono Square** | `PencilMonoSquare-{Regular,Bold,Italic,BoldItalic}.otf` | PT Mono | Klee One, 100% |

The families have different names, so they can be installed side by side.

In all families, half-width glyphs (ASCII) are 1024 units wide and full-width glyphs (Japanese) 2048, so one Japanese character takes exactly two cells. Glyphs for [Nerd Fonts][] are patched in.

[upstream]: https://github.com/delphinus/homebrew-sfmono-square
[Nerd Fonts]: https://github.com/ryanoasis/nerd-fonts

<img width="598" alt="SF Mono Square (upstream)" src="https://user-images.githubusercontent.com/1239245/58253912-802c3480-7da4-11e9-9936-1f68326b9c38.png">

Thoughts and detail description of the original SF Mono Square:

* [SF Mono を使って最高のプログラミング用フォントを作った話 - Qiita][qiita] (in Japanese)

[qiita]: https://qiita.com/delphinus/items/f472eb04ff91daf44274

### Go Mono Square UD

Go Mono Square UD takes its Japanese glyphs from BIZ UD Mincho, which has larger kana than Shippori Mincho, and adds the following:

* Half-width kana (U+FF61–FF9F) take one cell.
* The Japanese glyphs are centred vertically on the line.
* Each glyph taken from BIZ UD Mincho takes one cell if it is half-width in BIZ UD Mincho and two cells if it is full-width.
* Arrows, math symbols, technical symbols, box drawing and block elements (U+2190–23FF, U+2500–259F, U+27C0–27FF, U+2900–2BFF) are not taken from BIZ UD Mincho, which draws most of them full-width. They come from Go Mono or from the fallback font.
* The same goes for 18 symbols that BIZ UD Mincho draws full-width but terminals give one cell (East Asian Width "Neutral"), such as ✓ ➡ ☀ ␣ ⓪. They are listed in `src/biz_ud_mincho.py`.

BIZ UD Mincho has fewer kanji than Shippori Mincho; rare kanji come from the fallback font.

### OpenMono Square

OpenMono Square takes its ASCII glyphs from [OpenMono][], a build of Iosevka, and its Japanese glyphs from BIZ UD Gothic. The Japanese glyphs are made in the same way as in Go Mono Square UD, and the same glyphs are left out. In addition:

* OpenMono's Normal width is scaled by 1024/600, so that its 600-unit cell becomes 1024 units in the 2048 em. Its italics are OpenMono's own; the Japanese glyphs in the italic styles are slanted, as in the other families.
* OpenMono draws some symbols in two cells, such as arrows, ■ and …. Terminals give most of them one cell, so they take OpenMono's one-cell forms (its `NWID` feature). Five long arrows have no one-cell form and stay two cells: ⟵ ⟶ ⟷ ⥈ ⬰. Characters with East Asian Width "Wide" take two cells.
* Ambiguous-width characters that Go Mono Square UD gives two cells take BIZ UD Gothic's glyphs, also in two cells: ‐ ‖ ‥ ※ ℃ ℡ Å Ⅰ–Ⅻ ⅰ–ⅹ ◆ ◇ ♭ ♯. They are listed in `src/openmono.py`.
* OpenMono's ligatures are removed: `calt`, `dlig` and Iosevka's ligation sets.

[OpenMono]: https://openmono.com

### JB Mono Square, Oxo Mono Square, Commit Mono Square, Geist Mono Square and Pencil Mono Square

These five are made in the same way as OpenMono Square: the 600-unit cell of the ASCII font becomes 1024 units in the 2048 em. In addition:

* The Japanese fonts have Latin, Greek and Cyrillic glyphs of many widths. Only glyphs that belong in one or two cells are taken: wide characters, half-width kana, the ambiguous-width characters that the other families give two cells, and some symbols that terminals give one cell, such as ♀ and ♪, narrowed to one. The lists are in `src/zenkaku_fonts.py`.
* Triangles, other geometric shapes and braille that the ASCII font lacks are drawn by `src/latin_mono.py`.
* Box drawing and block elements that are shorter than the line are stretched to fill it, so that table lines have no gaps.
* Ligatures and contextual alternates are removed. Features that replace one glyph with another, such as the stylistic sets, stay.
* The styles are named Regular, Bold, Italic and Bold Italic.
* JB Mono Square: Bold is JetBrains Mono ExtraBold, because the strokes of LINE Seed JP Bold are thicker than those of JetBrains Mono Bold.
* Geist Mono Square: Geist Mono is a variable font. Its weights 440 and 780 are used, which come closest to the strokes of LINE Seed JP.
* Pencil Mono Square: PT Mono has only one style. Its italic is slanted, and its bold is made by thickening the strokes. The bold of Klee One is its SemiBold, the heaviest there is.

The family names are in one place, `FAMILIES` in `src/build.py`. "Plex" and "PT Mono" are Reserved Font Names, so no family may use them.

### Font sources and licenses

* Go Mono: [Go fonts](https://go.dev/blog/go-fonts), by Bigelow & Holmes. BSD-style license, the same as Go.
* Shippori Mincho: [google/fonts](https://github.com/google/fonts/tree/main/ofl/shipporimincho). SIL Open Font License 1.1.
* BIZ UD Mincho: [google/fonts](https://github.com/google/fonts/tree/main/ofl/bizudmincho), from [googlefonts/morisawa-biz-ud-mincho](https://github.com/googlefonts/morisawa-biz-ud-mincho), by Type Bank Co. and Morisawa Inc. SIL Open Font License 1.1, with no Reserved Font Name. Go Mono Square UD is a modified version of it, so it is under the same license. The formula installs the license as `share/fonts/licenses/BIZUDMincho-OFL.txt`.
* OpenMono: [anomalyco/openmono](https://github.com/anomalyco/openmono), release 1.002, by Anomaly, based on [Iosevka](https://github.com/be5invis/Iosevka) by Renzhi Li. SIL Open Font License 1.1, with no Reserved Font Name.
* BIZ UD Gothic: [google/fonts](https://github.com/google/fonts/tree/main/ofl/bizudgothic), by Type Bank Co. and Morisawa Inc. SIL Open Font License 1.1, with no Reserved Font Name.

OpenMono Square is a modified version of OpenMono and of BIZ UD Gothic, so it is under the SIL Open Font License 1.1 too; its name table says so. The formula installs both licenses as `share/fonts/licenses/OpenMono-OFL.txt` and `share/fonts/licenses/BIZUDGothic-OFL.txt`.

* JetBrains Mono: [JetBrains/JetBrainsMono](https://github.com/JetBrains/JetBrainsMono), release 2.304. SIL Open Font License 1.1, with no Reserved Font Name.
* IBM Plex Mono and IBM Plex Sans JP: [google/fonts](https://github.com/google/fonts/tree/main/ofl/ibmplexmono), by IBM Corp. SIL Open Font License 1.1, with Reserved Font Name "Plex".
* Commit Mono: [eigilnikolajsen/commit-mono](https://github.com/eigilnikolajsen/commit-mono), release 1.143. SIL Open Font License 1.1, with no Reserved Font Name.
* Geist Mono: [google/fonts](https://github.com/google/fonts/tree/main/ofl/geistmono), by Vercel. SIL Open Font License 1.1, with no Reserved Font Name.
* PT Mono: [google/fonts](https://github.com/google/fonts/tree/main/ofl/ptmono), by ParaType. SIL Open Font License 1.1, with Reserved Font Names "PT Sans", "PT Serif", "PT Mono" and "ParaType". The PT Mono that comes with macOS has another license and must not be used.
* LINE Seed JP: [google/fonts](https://github.com/google/fonts/tree/main/ofl/lineseedjp), by LY Corporation. SIL Open Font License 1.1, with no Reserved Font Name.
* Zen Maru Gothic: [google/fonts](https://github.com/google/fonts/tree/main/ofl/zenmarugothic). SIL Open Font License 1.1, with no Reserved Font Name.
* Klee One: [google/fonts](https://github.com/google/fonts/tree/main/ofl/kleeone), by Fontworks. SIL Open Font License 1.1, with no Reserved Font Name.

The five families made from these fonts are modified versions of them, so they are under the SIL Open Font License 1.1 too; their name tables say so. The formula installs the license of each font in `share/fonts/licenses`.

* Nerd Fonts: [ryanoasis/nerd-fonts](https://github.com/ryanoasis/nerd-fonts). The glyph files are in `src/glyphs`, with their licenses; those of the sets that are a single file are in `src/glyphs/licenses`, with a table of all sets.

And, idea and some code is from [プログラミング用フォント Ricty](http://www.rs.tus.ac.jp/yyusa/ricty.html).

## How to build

### With Homebrew

The formula `sfmono-square.rb` builds all eight families. It needs `fontforge`, `fonttools` and `python@3.15`, and downloads the source fonts itself.

Its `url` points at a local checkout of this repository. Set it to your checkout (`file:///path/to/homebrew-sfmono-square`), then run:

```sh
brew install --formula ./sfmono-square.rb

open "$(brew --prefix sfmono-square)/share/fonts"
# open fonts with Finder
```

To build only one family, change `ENV["GOMONO_SQUARE_VARIANT"]` in the formula's `_compile` from `"all"` to `"shippori"`, `"ud"`, `"openmono"`, `"jetbrains"`, `"plex"`, `"commit"`, `"geist"` or `"ptmono"`.

### By hand

Put the source fonts and a copy or link of `src` in one directory, and run this in that directory:

```sh
/path/to/homebrew-sfmono-square/bin/sfmono-square VERSION [shippori|ud|openmono|jetbrains|plex|commit|geist|ptmono|all]
```

The source fonts are `Go-Mono*.ttf` with `ShipporiMincho-{Regular,Bold}.ttf` (shippori) or `BIZUDMincho-{Regular,Bold}.ttf` (ud), and `OpenMono-{Regular,Bold,Italic,BoldItalic}.ttf` with `BIZUDGothic-{Regular,Bold}.ttf` (openmono). For the other five they are:

| Variant | ASCII | Japanese |
|---|---|---|
| jetbrains | `JetBrainsMono-{Regular,ExtraBold,Italic,ExtraBoldItalic}.ttf` | `LINESeedJP-{Regular,Bold}.ttf` |
| plex | `IBMPlexMono-{Regular,Bold,Italic,BoldItalic}.ttf` | `IBMPlexSansJP-{Regular,Bold}.ttf` |
| commit | `CommitMono-{400,700}-{Regular,Italic}.otf` | `ZenMaruGothic-{Regular,Bold}.ttf` |
| geist | `GeistMono[wght].ttf`, `GeistMono-Italic[wght].ttf` | `LINESeedJP-{Regular,Bold}.ttf` |
| ptmono | `PTM55FT.ttf` | `KleeOne-{Regular,SemiBold}.ttf` |

The fonts are written to `build/`. Without the second argument, the variant comes from the environment variable `GOMONO_SQUARE_VARIANT`, and then defaults to `shippori`.

### Pack the fonts

`script/package.py` packs the built fonts into one `.tar.xz` for each family, with a README and the licenses of all parts, and prints the sizes and SHA-256 sums:

```sh
script/package.py VERSION build LICENSES_DIR OUT_DIR [ud|openmono|jetbrains|plex|commit|geist|ptmono ...]
```

`LICENSES_DIR` holds the licenses of the source fonts, named as in the formula (`BIZUDMincho-OFL.txt`), and the Go fonts' `README` as `Go-LICENSE.txt`. The same input gives the same archives. Go Mono Square is not packed.

## Customize

### Change the size of the Japanese glyphs

Japanese glyphs are reduced to match the ASCII glyphs:

* Go Mono Square: **82%**, set by the environment variable `MIGU1M_SCALE`.
* Go Mono Square UD: **88%**, set by the environment variable `BIZ_UD_SCALE`.
* OpenMono Square: **92%**, set by the environment variable `BIZ_UD_GOTHIC_SCALE`.
* LINE Seed JP: **95%**, `LINE_SEED_JP_SCALE`.
* IBM Plex Sans JP: **93%**, `IBM_PLEX_SANS_JP_SCALE`.
* Zen Maru Gothic: **95%**, `ZEN_MARU_GOTHIC_SCALE`.
* Klee One: **100%**, `KLEE_ONE_SCALE`.

The formula has commented-out lines for most of these in `_compile`; uncomment and change them with `brew edit`. For example, `BIZ_UD_SCALE=92` makes the BIZ UD Mincho glyphs 92% of their size.

See screenshots of the upstream font for examples [here][].

[here]: https://github.com/delphinus/homebrew-sfmono-square/issues/9#issuecomment-515827269

## Screen Shots (upstream SF Mono Square)

<img width="746" alt="スクリーンショット 0003-04-21 9 20 16" src="https://user-images.githubusercontent.com/1239245/115479188-d8b32780-a282-11eb-9571-4fdc811ddd7c.png">

<img width="746" alt="スクリーンショット 0003-04-21 9 50 04" src="https://user-images.githubusercontent.com/1239245/115481194-0601d480-a287-11eb-8b03-c45f76d2371a.png">

<img width="746" alt="スクリーンショット 0001-05-23 21 47 37" src="https://user-images.githubusercontent.com/1239245/58253927-8e7a5080-7da4-11e9-9d6b-0520cea1438c.png">

<img width="746" alt="スクリーンショット 0001-05-23 21 42 22" src="https://user-images.githubusercontent.com/1239245/58253934-92a66e00-7da4-11e9-983d-1f90f9d8a846.png">

<img width="746" alt="スクリーンショット 0001-05-23 21 43 33" src="https://user-images.githubusercontent.com/1239245/58253939-95a15e80-7da4-11e9-92d9-5e9693cfbccb.png">
