# -*- coding:utf-8 -*-
# Makes the hankaku glyphs of OpenMono Square from OpenMono: one cell is
# 1024 units wide, half the 2048 em, as in gofont_mono.py for Go Mono.
import unicodedata
from os.path import splitext

import fontforge
from psMat import scale, translate


EM = 2048
WIDTH = 1024
# These must match sfmono_square.ASCENT / DESCENT.
ASCENT = 1638
DESCENT = 410
PS_FAMILY = "OpenMono"
FAMILY_SUFFIX = "1x2"
# OpenMono's file style, and the style of the file made from it.
STYLES = {
    "Regular": "Mono",
    "Bold": "Bold",
    "Italic": "Italic",
    "BoldItalic": "Bold-Italic",
}
# Ambiguous-width characters (East Asian Width "A") left to BIZ UD Gothic,
# which draws them in 2 cells.  These are the characters that Go Mono Square
# UD gives 2 cells, but that OpenMono draws in 1.
ZENKAKU_AMBIGUOUS = [
    0x2010,  # ‐  HYPHEN
    0x2016,  # ‖  DOUBLE VERTICAL LINE
    0x2025,  # ‥  TWO DOT LEADER
    0x203B,  # ※  REFERENCE MARK
    0x2103,  # ℃  DEGREE CELSIUS
    0x2121,  # ℡  TELEPHONE SIGN
    0x212B,  # Å  ANGSTROM SIGN
    *range(0x2160, 0x216C),  # Ⅰ-Ⅻ  ROMAN NUMERAL ONE - TWELVE
    *range(0x2170, 0x217A),  # ⅰ-ⅹ  SMALL ROMAN NUMERAL ONE - TEN
    0x25C6,  # ◆  BLACK DIAMOND
    0x25C7,  # ◇  WHITE DIAMOND
    0x266D,  # ♭  MUSIC FLAT SIGN
    0x266F,  # ♯  MUSIC SHARP SIGN
]
# GSUB features that join or replace glyphs as ligatures.  OpenMono's
# upper-case features (APLF, HSKL, ..., NWID, WWID) are Iosevka's ligation
# sets and width variants, and are removed too.
LIGATURE_FEATURES = {"calt", "clig", "dlig", "liga", "rlig"}


def modify(in_file):
    """in_file: OpenMono-{Regular,Bold,Italic,BoldItalic}.ttf"""
    name, ext = splitext(in_file)
    style = STYLES[name.split("-")[-1]]
    font = fontforge.open(in_file)
    _narrow_wide_glyphs(font)
    _remove_ambiguous(font)
    _remove_ligatures(font)
    _set_proportion(font)
    font.familyname = f"{PS_FAMILY} {FAMILY_SUFFIX}"
    font.fullname = f"{PS_FAMILY} {FAMILY_SUFFIX} {style}"
    font.fontname = f"{PS_FAMILY}-{FAMILY_SUFFIX}-{style}"
    out_file = f"{PS_FAMILY}-{FAMILY_SUFFIX}-{style}{ext}"
    print(f"Generate {out_file}")
    font.generate(out_file, flags=("opentype",))
    return 0


def _narrow_wide_glyphs(font):
    """
    OpenMono draws some symbols, such as arrows, ■ and …, in 2 cells.  Most
    of them are not East Asian Wide, so terminals give them 1 cell: they take
    the 1-cell form from OpenMono's NWID feature.  East Asian Wide glyphs that
    OpenMono draws in 1 cell are centred in 2 cells.
    """
    cell = font[font.findEncodingSlot(0x41)].width
    nwid = _nwid_map(font)
    narrowed, still_wide, widened = [], [], []
    for glyph in list(font.glyphs()):
        if glyph.unicode < 0:
            continue
        wide_char = unicodedata.east_asian_width(chr(glyph.unicode)) in "WF"
        if wide_char and glyph.width == cell:
            glyph.transform(translate(cell / 2, 0))
            glyph.width = 2 * cell
            widened.append(glyph.unicode)
        elif not wide_char and glyph.width > cell:
            narrow = nwid.get(glyph.glyphname)
            if narrow and font[narrow].width == cell:
                font.selection.select(narrow)
                font.copy()
                font.selection.select(glyph.glyphname)
                font.paste()
                narrowed.append(glyph.unicode)
            else:
                still_wide.append(glyph.unicode)
    print(
        f"narrowed {len(narrowed)} glyphs; "
        f"no 1-cell form: {''.join(map(chr, still_wide))}; "
        f"widened: {''.join(map(chr, widened))}"
    )


def _nwid_map(font):
    """{glyph name: its 1-cell form} from OpenMono's NWID feature."""
    subtables = []
    for lookup in font.gsub_lookups:
        kind, _, features = font.getLookupInfo(lookup)
        if kind == "gsub_single" and any(tag == "NWID" for tag, _ in features):
            subtables += font.getLookupSubtables(lookup)
    mapping = {}
    for glyph in font.glyphs():
        for subtable in subtables:
            for possub in glyph.getPosSub(subtable):
                if possub[1] == "Substitution":
                    mapping[glyph.glyphname] = possub[2]
    return mapping


def _remove_ambiguous(font):
    for code in ZENKAKU_AMBIGUOUS:
        if code not in font:
            continue
        glyph = font[font.findEncodingSlot(code)]
        if glyph.unicode != code or glyph.altuni:
            raise ValueError(f"U+{code:04X} shares its glyph {glyph.glyphname}")
        font.removeGlyph(glyph)


def _remove_ligatures(font):
    for lookup in font.gsub_lookups:
        _, _, features = font.getLookupInfo(lookup)
        if not features:
            continue
        kept = tuple(
            (tag, scripts)
            for tag, scripts in features
            if tag not in LIGATURE_FEATURES and not tag.isupper()
        )
        if not kept:
            font.removeLookup(lookup)
        elif len(kept) != len(features):
            font.lookupSetFeatureList(lookup, kept)


def _set_proportion(font):
    """
    Scales the glyphs so that one cell is WIDTH in an EM em.  The baseline
    stays where it is.
    """
    cell = font[font.findEncodingSlot(0x41)].width
    widths = {glyph.glyphname: glyph.width for glyph in font.glyphs()}
    old_em = font.em
    font.selection.all()
    font.unlinkReferences()
    font.ascent = round(float(ASCENT) / EM * old_em)
    font.descent = round(float(DESCENT) / EM * old_em)
    font.em = EM
    font.selection.all()
    font.transform(scale(float(WIDTH) * old_em / (cell * EM)))
    for glyph in font.glyphs():
        glyph.width = round(widths[glyph.glyphname] * WIDTH / cell)
