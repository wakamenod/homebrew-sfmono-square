# -*- coding:utf-8 -*-
# Makes the zenkaku glyphs of Go Mono Square UD from BIZ UD Mincho.
# biz_ud_gothic.py uses it for BIZ UD Gothic too, with its own scale.
from os import getenv
from os.path import splitext

import fontforge
import psMat


# These must match sfmono_square.ASCENT / DESCENT so that EM is 2048, exactly
# twice the 1024 width of the hankaku (Go Mono) glyphs.
ASCENT = 1638
DESCENT = 410
EM = ASCENT + DESCENT
HANKAKU = EM // 2
# Glyphs not taken from BIZ UD Mincho.  They stay as Go Mono's, or come from
# the fallback font.  BIZ UD Mincho draws most of them full-width, but
# terminals give them one cell.
EXCLUDED_RANGES = [
    (0x2190, 0x21FF),  # Arrows
    (0x2200, 0x22FF),  # Mathematical Operators
    (0x2300, 0x23FF),  # Miscellaneous Technical
    (0x2500, 0x257F),  # Box Drawing
    (0x2580, 0x259F),  # Block Elements
    (0x27C0, 0x27FF),  # Misc. Mathematical Symbols-A, Supplemental Arrows-A
    (0x2900, 0x297F),  # Supplemental Arrows-B
    (0x2980, 0x29FF),  # Miscellaneous Mathematical Symbols-B
    (0x2A00, 0x2AFF),  # Supplemental Mathematical Operators
    (0x2B00, 0x2BFF),  # Miscellaneous Symbols and Arrows
]
# Single glyphs not taken from BIZ UD Mincho: it draws them full-width, but
# their East Asian Width is Neutral, so every terminal gives them one cell.
EXCLUDED_CODEPOINTS = [
    0x2051,  # ⁑ TWO ASTERISKS ALIGNED VERTICALLY
    0x213B,  # ℻ FACSIMILE SIGN
    0x217A,  # ⅺ SMALL ROMAN NUMERAL ELEVEN
    0x217B,  # ⅻ SMALL ROMAN NUMERAL TWELVE
    0x217F,  # ⅿ SMALL ROMAN NUMERAL ONE THOUSAND
    0x2423,  # ␣ OPEN BOX
    0x24EA,  # ⓪ CIRCLED DIGIT ZERO
    0x2600,  # ☀ BLACK SUN WITH RAYS
    0x2601,  # ☁ CLOUD
    0x2602,  # ☂ UMBRELLA
    0x2603,  # ☃ SNOWMAN
    0x2616,  # ☖ WHITE SHOGI PIECE
    0x2617,  # ☗ BLACK SHOGI PIECE
    0x261D,  # ☝ WHITE UP POINTING INDEX
    0x261F,  # ☟ WHITE DOWN POINTING INDEX
    0x2713,  # ✓ CHECK MARK
    0x2756,  # ❖ BLACK DIAMOND MINUS WHITE X
    0x27A1,  # ➡ BLACK RIGHTWARDS ARROW
]
OBLIQUE_SKEW = 0.2
OBLIQUE_STYLE = {"Regular": "Oblique", "Bold": "BoldOblique"}

# The size of BIZ UD Mincho glyphs, in percent.  (MIGU1M_SCALE is for the
# Shippori Mincho build only.)
try:
    SCALE = float(getenv("BIZ_UD_SCALE", "88")) / 100
except ValueError:
    SCALE = 0.88


def modify(in_file, scale=None):
    """scale: the size of the glyphs, as a fraction; SCALE if not given."""
    font = fontforge.open(in_file)
    _remove_excluded(font)
    src_center = _set_new_em(font)
    _set_proportion(font, src_center, SCALE if scale is None else scale)
    _zenkaku_space(font)
    out_file = f"modified-{in_file}"
    print(f"Generate {out_file}")
    font.generate(out_file, flags=("opentype",))
    return 0


def oblique(in_file):
    """
    in_file: modified-BIZUDMincho-{Regular,Bold}.ttf, or the same of another
    font.  The out file has the oblique style in place of the last part.
    """
    font = fontforge.open(in_file)
    _make_oblique(font)
    name, ext = splitext(in_file)
    *base, style = name.split("-")
    out_file = f"{'-'.join(base)}-{OBLIQUE_STYLE[style]}{ext}"
    print(f"Generate {out_file}")
    font.generate(out_file, flags=("opentype",))
    return 0


def _remove_excluded(font):
    font.selection.none()
    for start, end in EXCLUDED_RANGES:
        font.selection.select(("more", "ranges", "unicode"), start, end)
    for codepoint in EXCLUDED_CODEPOINTS:
        font.selection.select(("more", "unicode"), codepoint)
    for glyph in list(font.selection.byGlyphs):
        font.removeGlyph(glyph)
    font.selection.none()


def _set_new_em(font):
    """
    Sets the new ascent & descent and scales glyphs to EM.  The ascent &
    descent are set (in the old units) before em, so that changing em scales
    glyphs without moving the baseline.

    Returns the vertical centre of the source font's em box, in new units.
    """
    old_em = font.em
    src_center = (font.ascent - font.descent) / 2 * EM / old_em
    font.selection.all()
    font.unlinkReferences()
    font.ascent = round(float(ASCENT) / EM * old_em)
    font.descent = round(float(DESCENT) / EM * old_em)
    if old_em != EM:
        font.em = EM
    return src_center


def _set_proportion(font, src_center, scale_ratio):
    """
    Scales every glyph by scale_ratio and puts it in a 1-cell (HANKAKU) or 2-cell
    (EM) box, chosen by its width in the source font: half-width glyphs (such
    as half-width kana) take 1 cell, the rest 2 cells.  The scaled glyph is
    centred horizontally in its box, and the scaled em box vertically on the
    line.
    """
    scale = psMat.scale(scale_ratio)
    # psMat.scale shrinks towards the baseline; move the scaled em box back so
    # its centre sits on the centre of the line (ASCENT / DESCENT).
    y_to_center = (ASCENT - DESCENT) / 2 - scale_ratio * src_center
    font.selection.all()
    processed_glyphs = set()

    for glyph in list(font.selection.byGlyphs):
        if glyph.glyphname in processed_glyphs:
            continue
        processed_glyphs.add(glyph.glyphname)

        src_width = glyph.width
        width = HANKAKU if src_width <= HANKAKU else EM
        x_to_center = (width - src_width * scale_ratio) / 2
        glyph.transform(psMat.compose(scale, psMat.translate(x_to_center, y_to_center)))
        glyph.width = width


def _zenkaku_space(font):
    """
    Makes IDEOGRAPHIC SPACE visible as ☐ ∩ ✚.  BIZ UD Mincho has neither
    source glyph, so U+3000 is left blank when they are missing.
    """
    if 0x2610 not in font or 0x271A not in font:
        print("skip zenkaku space: U+2610 or U+271A is missing")
        return
    font.selection.none()
    font.selection.select(0x2610)  # ☐  BALLOT BOX
    font.copy()
    font.selection.select(0x3000)  # 　 IDEOGRAPHIC SPACE
    font.paste()
    font.selection.select(0x271A)  # ✚  HEAVY GREEK CROSS
    font.copy()
    font.selection.select(0x3000)
    font.pasteInto()
    font.intersect()


def _make_oblique(font):
    mat = psMat.skew(OBLIQUE_SKEW)
    font.selection.all()
    font.transform(mat)
    font.removeOverlap()
