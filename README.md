# Go Mono Square - patched font: Go Mono + Japanese Mincho + Nerd Fonts

This is a fork of [delphinus/homebrew-sfmono-square][upstream] (SF Mono Square). It builds two font families:

| Family | Files | ASCII | Japanese |
|---|---|---|---|
| **Go Mono Square** | `GoMonoSquare-{Mono,Bold,Italic,Bold-Italic}.otf` | Go Mono | Shippori Mincho, 82% |
| **Go Mono Square UD** | `GoMonoSquareUD-{Mono,Bold,Italic,Bold-Italic}.otf` | Go Mono | BIZ UD Mincho, 88% |

The two families have different names, so they can be installed side by side.

In both families, half-width glyphs (ASCII) are 1024 units wide and full-width glyphs (Japanese) 2048, so one Japanese character takes exactly two cells. Glyphs for [Nerd Fonts][] are patched in.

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

### Font sources and licenses

* Go Mono: [Go fonts](https://go.dev/blog/go-fonts), by Bigelow & Holmes. BSD-style license, the same as Go.
* Shippori Mincho: [google/fonts](https://github.com/google/fonts/tree/main/ofl/shipporimincho). SIL Open Font License 1.1.
* BIZ UD Mincho: [google/fonts](https://github.com/google/fonts/tree/main/ofl/bizudmincho), from [googlefonts/morisawa-biz-ud-mincho](https://github.com/googlefonts/morisawa-biz-ud-mincho), by Type Bank Co. and Morisawa Inc. SIL Open Font License 1.1, with no Reserved Font Name. Go Mono Square UD is a modified version of it, so it is under the same license. The formula installs the license as `share/fonts/licenses/BIZUDMincho-OFL.txt`.
* Nerd Fonts: [ryanoasis/nerd-fonts](https://github.com/ryanoasis/nerd-fonts). The glyph files are in `src/glyphs`, with their licenses.

And, idea and some code is from [プログラミング用フォント Ricty](http://www.rs.tus.ac.jp/yyusa/ricty.html).

## How to build

### With Homebrew

The formula `sfmono-square.rb` builds both families. It needs `fontforge`, `fonttools` and `python@3.15`, and downloads Go Mono, Shippori Mincho and BIZ UD Mincho itself.

Its `url` points at a local checkout of this repository. Set it to your checkout (`file:///path/to/homebrew-sfmono-square`), then run:

```sh
brew install --formula ./sfmono-square.rb

open "$(brew --prefix sfmono-square)/share/fonts"
# open fonts with Finder
```

To build only one family, change `ENV["GOMONO_SQUARE_VARIANT"]` in the formula's `_compile` from `"all"` to `"shippori"` or `"ud"`.

### By hand

Put the source fonts (`Go-Mono*.ttf`, `ShipporiMincho-{Regular,Bold}.ttf` and/or `BIZUDMincho-{Regular,Bold}.ttf`) and a copy or link of `src` in one directory, and run this in that directory:

```sh
/path/to/homebrew-sfmono-square/bin/sfmono-square VERSION [shippori|ud|all]
```

The fonts are written to `build/`. Without the second argument, the variant comes from the environment variable `GOMONO_SQUARE_VARIANT`, and then defaults to `shippori`.

## Customize

### Change the size of the Japanese glyphs

Japanese glyphs are reduced to match Go Mono:

* Go Mono Square: **82%**, set by the environment variable `MIGU1M_SCALE`.
* Go Mono Square UD: **88%**, set by the environment variable `BIZ_UD_SCALE`.

The formula has commented-out lines for both in `_compile`; uncomment and change them with `brew edit`. For example, `BIZ_UD_SCALE=92` makes the BIZ UD Mincho glyphs 92% of their size.

See screenshots of the upstream font for examples [here][].

[here]: https://github.com/delphinus/homebrew-sfmono-square/issues/9#issuecomment-515827269

## Screen Shots (upstream SF Mono Square)

<img width="746" alt="スクリーンショット 0003-04-21 9 20 16" src="https://user-images.githubusercontent.com/1239245/115479188-d8b32780-a282-11eb-9571-4fdc811ddd7c.png">

<img width="746" alt="スクリーンショット 0003-04-21 9 50 04" src="https://user-images.githubusercontent.com/1239245/115481194-0601d480-a287-11eb-8b03-c45f76d2371a.png">

<img width="746" alt="スクリーンショット 0001-05-23 21 47 37" src="https://user-images.githubusercontent.com/1239245/58253927-8e7a5080-7da4-11e9-9d6b-0520cea1438c.png">

<img width="746" alt="スクリーンショット 0001-05-23 21 42 22" src="https://user-images.githubusercontent.com/1239245/58253934-92a66e00-7da4-11e9-983d-1f90f9d8a846.png">

<img width="746" alt="スクリーンショット 0001-05-23 21 43 33" src="https://user-images.githubusercontent.com/1239245/58253939-95a15e80-7da4-11e9-92d9-5e9693cfbccb.png">
