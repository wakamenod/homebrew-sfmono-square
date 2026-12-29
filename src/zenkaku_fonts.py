# -*- coding:utf-8 -*-
# Makes zenkaku glyphs from Japanese fonts with proportional Latin glyphs:
# LINE Seed JP, IBM Plex Sans JP, Zen Maru Gothic and Klee One.  Only the
# glyphs that belong in 1 or 2 cells are taken; the rest is done as in
# biz_ud_mincho.py.
from os import getenv
from os.path import splitext
import unicodedata

import fontforge
import psMat

import biz_ud_mincho
from biz_ud_mincho import ASCENT, DESCENT, EM, HANKAKU


# The size of the glyphs, in percent, chosen so that the kanji of each font look
# as large as those of BIZ UD Gothic at 92%.  The environment variable named
# here changes it.
SCALES = {
    "LINESeedJP": ("LINE_SEED_JP_SCALE", 95),
    "IBMPlexSansJP": ("IBM_PLEX_SANS_JP_SCALE", 93),
    "ZenMaruGothic": ("ZEN_MARU_GOTHIC_SCALE", 95),
    "KleeOne": ("KLEE_ONE_SCALE", 100),
}
# The centre of the kanji above the baseline, in ems.  It is not read from the
# font: fontforge takes 0.3 for LINE Seed JP, whose line is taller than its em.
EM_CENTER = 0.38
# Ambiguous-width characters (East Asian Width "A") that take 2 cells: the same
# ones as in Go Mono Square UD and OpenMono Square.
TWO_CELLS = {
    0x2010,  # ‐
    0x2016,  # ‖
    0x2025,  # ‥
    0x203B,  # ※
    0x2103,  # ℃
    0x2121,  # ℡
    0x212B,  # Å
    *range(0x2160, 0x216C),  # Ⅰ-Ⅻ
    *range(0x2170, 0x217A),  # ⅰ-ⅹ
    *range(0x2460, 0x24EA),  # ①-ⓩ
    *range(0x24EB, 0x24FF),  # ⓫-⓾
    0x25C6,  # ◆
    0x25C7,  # ◇
    0x2605,  # ★
    0x2606,  # ☆
    0x260E,  # ☎
    0x260F,  # ☏
    0x261C,  # ☜
    0x261E,  # ☞
    0x2668,  # ♨
    0x266D,  # ♭
    0x266F,  # ♯
    *range(0x2776, 0x2780),  # ❶-❿
}
# Symbols that terminals give 1 cell.  They are narrowed to 1 cell, and used
# only if the hankaku font lacks them.
ONE_CELL = {
    0x2015,  # ―
    0x2032,  # ′
    0x2033,  # ″
    0x203C,  # ‼
    0x203E,  # ‾
    0x2049,  # ⁉
    *range(0x2070, 0x208F),  # superscripts and subscripts
    0x2105,  # ℅
    0x210F,  # ℏ
    0x2113,  # ℓ
    0x2135,  # ℵ
    *range(0x2153, 0x215F),  # ⅓-⅞
    *(set(range(0x25A0, 0x2600)) - {0x25C6, 0x25C7}),  # geometric shapes
    0x2640,  # ♀
    0x2642,  # ♂
    *range(0x2660, 0x2668),  # ♠-♧
    0x2669,  # ♩
    0x266A,  # ♪
    0x266B,  # ♫
    0x266C,  # ♬
    0x266E,  # ♮
}
# The widest a narrowed glyph gets, as a part of its cells.
ONE_CELL_INK = 0.88
OBLIQUE_STYLE = {**biz_ud_mincho.OBLIQUE_STYLE, "SemiBold": "SemiBoldOblique"}


def codepoints(in_file):
    """The codepoints that modify() takes from in_file."""
    from fontTools.ttLib import TTFont

    with TTFont(in_file) as font:
        return {code for code in font.getBestCmap() if _cells(code)}


def glyph_codepoints(glyph):
    codes = [glyph.unicode] if glyph.unicode >= 0 else []
    return codes + [code for code, selector, _ in glyph.altuni or () if selector == -1]


def set_codepoints(font, glyph, codes):
    """
    Leaves glyph with codes only, or removes it if there are none.  Each code
    gets a glyph of its own, because fontforge drops the others when it merges
    fonts: many fonts draw U+2F00 (a radical) and U+4E00 with one glyph.
    """
    if not codes:
        font.removeGlyph(glyph)
        return
    if codes == glyph_codepoints(glyph) and len(codes) == 1:
        return
    glyph.altuni = None
    glyph.unicode = codes[0]
    for code in codes[1:]:
        # A name of its own: createChar(code) may find the glyph again by name.
        copy = font.createChar(-1, f"{glyph.glyphname}.u{code:04X}")
        copy.unicode = code
        copy.foreground = glyph.foreground
        copy.width = glyph.width


def modify(in_file):
    """in_file: {name in SCALES}-{Regular,Bold,SemiBold}.ttf"""
    font = fontforge.open(in_file)
    font.selection.all()
    font.unlinkReferences()
    for lookup in font.gsub_lookups + font.gpos_lookups:
        font.removeLookup(lookup)
    _keep_cells(font)
    biz_ud_mincho._set_new_em(font)
    biz_ud_mincho._set_proportion(font, EM_CENTER * EM, _scale(in_file))
    _set_cells(font)
    out_file = f"modified-{in_file}"
    print(f"Generate {out_file}")
    font.generate(out_file, flags=("opentype",))
    # An open font is given out again, with its changes, to the next open().
    font.close()
    return 0


def oblique(in_file):
    """in_file: a file made by modify()"""
    font = fontforge.open(in_file)
    biz_ud_mincho._make_oblique(font)
    _center_slant(font)
    name, ext = splitext(in_file)
    base, style = name.rsplit("-", 1)
    out_file = f"{base}-{OBLIQUE_STYLE[style]}{ext}"
    print(f"Generate {out_file}")
    font.generate(out_file, flags=("opentype",))
    # An open font is given out again, with its changes, to the next open().
    font.close()
    return 0


def _center_slant(font):
    """
    Moves glyphs slanted around the baseline as if they were slanted around the
    centre of the line, so that they stay in their cells.
    """
    move = psMat.translate(-biz_ud_mincho.OBLIQUE_SKEW * (ASCENT - DESCENT) / 2, 0)
    for glyph in font.glyphs():
        width = glyph.width
        glyph.transform(move)
        glyph.width = width


def _scale(in_file):
    env, default = SCALES[in_file.split("-")[0]]
    try:
        return float(getenv(env, default)) / 100
    except ValueError:
        return default / 100


def _cells(code):
    """The cells that code takes, or 0 if its glyph is not taken."""
    if code in TWO_CELLS:
        return 2
    if code in ONE_CELL or 0xFF61 <= code <= 0xFF9F:
        return 1
    if any(start <= code <= end for start, end in biz_ud_mincho.EXCLUDED_RANGES):
        return 0
    if code in biz_ud_mincho.EXCLUDED_CODEPOINTS:
        return 0
    return 2 if unicodedata.east_asian_width(chr(code)) in "WF" else 0


def _keep_cells(font):
    # The list is made first, so the glyphs that set_codepoints adds are not in it.
    for glyph in list(font.glyphs()):
        codes = [code for code in glyph_codepoints(glyph) if _cells(code)]
        if len({_cells(code) for code in codes}) > 1:
            # One glyph for characters of 1 and 2 cells: keep the first.
            codes = [code for code in codes if _cells(code) == _cells(codes[0])]
        set_codepoints(font, glyph, codes)


def _set_cells(font):
    """
    Gives each glyph the width of its cells, and narrows the symbols of 1 cell
    that do not fit in it.
    """
    for glyph in font.glyphs():
        width = HANKAKU * _cells(glyph.unicode)
        left, _, right, _ = glyph.boundingBox()
        fits = left >= 0 and right <= width
        if glyph.width != width or (glyph.unicode in ONE_CELL and not fits):
            fit_in_cells(glyph, width)


def fit_in_cells(glyph, width):
    """Shrinks glyph if it is too wide, and centres it in width."""
    center = (ASCENT - DESCENT) / 2
    left, _, right, _ = glyph.boundingBox()
    ink = width * ONE_CELL_INK
    ratio = min(1, ink / (right - left)) if right > left else 1
    # Shrink towards the centre of the line.
    origin = psMat.translate(-(left + right) / 2, -center)
    glyph.transform(psMat.compose(origin, psMat.scale(ratio)))
    glyph.transform(psMat.translate(width / 2, center))
    glyph.width = width
