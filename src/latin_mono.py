# -*- coding:utf-8 -*-
# Makes hankaku glyphs from a monospaced Latin font whose cell is not half the
# em (JetBrains Mono, IBM Plex Mono, Commit Mono, Geist Mono and PT Mono: 600
# of 1000).  One cell becomes 1024 units of a 2048 em, as in openmono.py.
import json
import math
import unicodedata
from pathlib import Path
from os.path import splitext
from tempfile import TemporaryDirectory

import fontforge
import psMat

import openmono
import zenkaku_fonts
from biz_ud_mincho import OBLIQUE_SKEW


WIDTH = openmono.WIDTH
ASCENT = openmono.ASCENT
DESCENT = openmono.DESCENT
# The vertical centre of the line.
CENTER = (ASCENT - DESCENT) / 2
FAMILY_SUFFIX = openmono.FAMILY_SUFFIX
# Features that may use lookups which join glyphs or look at their neighbours.
# In every other feature only one-to-one replacements are kept, so no font has
# ligatures.
JOINING_FEATURES = {"ccmp", "locl"}
SINGLE_LOOKUPS = {"gsub_single", "gsub_alternate"}
CONTROL_GLYPHS = {"NULL", ".null", "CR", "nonmarkingreturn"}
# Box drawing and block elements: a glyph as tall as the line, and the range.
# They meet their neighbours, so they are not made bold or slanted.
LINE_GLYPHS = [(0x253C, range(0x2500, 0x2580)), (0x2588, range(0x2580, 0x25A0))]
MARK_LOOKUPS = {"gpos_mark2base", "gpos_mark2ligature", "gpos_mark2mark"}
# Triangles drawn here when the font has none: (direction, size).
TRIANGLES = {
    0x25B6: (0, 800),  # ▶
    0x25B8: (0, 480),  # ▸
    0x25B4: (90, 480),  # ▴
    0x25C0: (180, 800),  # ◀
    0x25C2: (180, 480),  # ◂
    0x25BE: (270, 480),  # ▾
}
# White triangles and other shapes, drawn for Go Mono's cell.
GEOMETRIC_SHAPES_FILE = "src/glyphs/geometric_shapes.sfd"
GEOMETRIC_SHAPES_CELL = 1229
BRAILLE_JSON = Path(__file__).parent / "braille.json"
BRAILLE_X = (256, 768)
BRAILLE_Y = (1382, 870, 358, -154)
BRAILLE_RADIUS = 105


def modify(in_file, name, style, zenkaku, weight=None, embolden=0, slant=False):
    """
    in_file: the source font.
    name, style: the out file is {name}-1x2-{style}, with the same extension.
    zenkaku: the source zenkaku font.  The ambiguous-width characters that
             take 2 cells are left to it, if it has them.
    weight: for a variable font, the value of its wght axis.
    embolden: if not 0, makes the strokes this much thicker, in 1/1000 of the
              source em, for a font that has no bold of its own.
    slant: slants the glyphs, for a font that has no italic of its own.
    """
    ext = splitext(in_file)[1]
    font = _open(in_file, weight)
    font.selection.all()
    font.unlinkReferences()
    _remove_joining_features(font)
    _leave_to_zenkaku(font, zenkaku)
    if embolden:
        _embolden(font, embolden)
    openmono._set_proportion(font)
    _fill_line(font)
    _fit_shapes(font)
    if slant:
        _slant(font)
    _add_shapes(font)
    _add_braille(font)
    font.familyname = f"{name} {FAMILY_SUFFIX}"
    font.fullname = f"{name} {FAMILY_SUFFIX} {style}"
    font.fontname = f"{name}-{FAMILY_SUFFIX}-{style}"
    out_file = f"{name}-{FAMILY_SUFFIX}-{style}{ext}"
    print(f"Generate {out_file}")
    font.generate(out_file, flags=("opentype",))
    # An open font is given out again, with its changes, to the next open().
    font.close()
    return 0


def _open(in_file, weight):
    if weight is None:
        return fontforge.open(in_file)
    # fontforge opens a variable font at its default weight only.
    from fontTools.ttLib import TTFont
    from fontTools.varLib import instancer

    with TemporaryDirectory() as directory:
        instance = f"{directory}/instance.ttf"
        font = instancer.instantiateVariableFont(TTFont(in_file), {"wght": weight})
        font.save(instance)
        return fontforge.open(instance)


def _remove_joining_features(font):
    for lookup in font.gpos_lookups:
        if font.getLookupInfo(lookup)[0] not in MARK_LOOKUPS:
            font.removeLookup(lookup)
    for lookup in font.gsub_lookups:
        kind, _, features = font.getLookupInfo(lookup)
        if kind in SINGLE_LOOKUPS:
            continue
        # A lookup without features is used by a contextual one; if it joins
        # glyphs, it makes the ligatures of code, such as Geist Mono's.
        if not features and kind != "gsub_ligature":
            continue
        if not any(tag in JOINING_FEATURES for tag, _ in features):
            font.removeLookup(lookup)


def _is_blank(glyph, code):
    """Control characters, and characters that the font has only in name."""
    category = unicodedata.category(chr(code))
    if category == "Cc":
        return True
    # U+2800 is the empty braille pattern.
    return category[0] in "LNPS" and code != 0x2800 and not len(glyph.foreground)


def _leave_to_zenkaku(font, zenkaku):
    available = zenkaku_fonts.codepoints(zenkaku)
    for glyph in list(font.glyphs()):
        codes = zenkaku_fonts.glyph_codepoints(glyph)
        if not codes:
            # Without a codepoint, but fontforge gives them one by their names.
            if glyph.glyphname in CONTROL_GLYPHS:
                font.removeGlyph(glyph)
            continue
        kept = [
            code
            for code in codes
            if unicodedata.east_asian_width(chr(code)) not in "WF"
            and not (code in zenkaku_fonts.TWO_CELLS and code in available)
            and not _is_blank(glyph, code)
        ]
        zenkaku_fonts.set_codepoints(font, glyph, kept)


def _embolden(font, amount):
    """
    Draws a line along the outlines and joins it to the glyphs.  Then the capitals
    get their old height again, from the baseline up.
    """
    amount *= font.em / 1000
    _, bottom, _, top = font[ord("H")].boundingBox()
    ratio = (top - bottom) / (top - bottom + amount)
    squeeze = psMat.compose(psMat.translate(0, amount / 2), psMat.scale(1, ratio))
    for glyph in font.glyphs():
        if _is_line_glyph(glyph) or not len(glyph.foreground):
            continue
        width = glyph.width
        glyph.removeOverlap()
        glyph.correctDirection()
        # Its own outline is kept: stroke() alone may lose a part of a glyph.
        outline = glyph.foreground
        glyph.stroke(
            "circular", amount, "butt", "round", removeinternal=False, simplify=False
        )
        glyph.foreground = outline + glyph.foreground
        glyph.removeOverlap()
        glyph.correctDirection()
        glyph.transform(squeeze)
        glyph.width = width


def _is_line_glyph(glyph):
    return any(glyph.unicode in codes for _, codes in LINE_GLYPHS)


def _fill_line(font):
    """Stretches box drawing and block elements that are shorter than the line."""
    for tallest, codes in LINE_GLYPHS:
        if tallest not in font:
            continue
        _, bottom, _, top = font[tallest].boundingBox()
        if bottom <= -DESCENT and top >= ASCENT:
            continue
        ratio = (ASCENT + DESCENT) / (top - bottom)
        mat = (1, 0, 0, ratio, 0, -DESCENT - bottom * ratio)
        for code in codes:
            if code in font:
                width = font[code].width
                font[code].transform(mat)
                font[code].width = width


def _fit_shapes(font):
    """Shrinks the geometric shapes that are wider than their cell."""
    for glyph in font.glyphs():
        left, _, right, _ = glyph.boundingBox()
        if 0x25A0 <= glyph.unicode <= 0x25FF and (left < 0 or right > WIDTH):
            zenkaku_fonts.fit_in_cells(glyph, WIDTH)


def _add_shapes(font):
    """
    Adds the triangles and other shapes that the font lacks, one cell wide.  They
    come before those of the zenkaku font.
    """
    shapes = fontforge.open(GEOMETRIC_SHAPES_FILE)
    ratio = WIDTH / GEOMETRIC_SHAPES_CELL
    for glyph in shapes.glyphs():
        code = glyph.unicode
        if not 0x25A0 <= code <= 0x25FF or code in font:
            continue
        new = font.createChar(code)
        contours = glyph.foreground
        contours.transform(psMat.scale(ratio))
        new.foreground = contours
        new.width = WIDTH
    shapes.close()
    for code, (degrees, size) in TRIANGLES.items():
        if code in font:
            continue
        glyph = font.createChar(code)
        pen = glyph.glyphPen()
        half = size / 2
        points = [(-half, -half), (-half, half), (half, 0)]
        turn = psMat.rotate(math.radians(degrees))
        move = psMat.compose(turn, psMat.translate(WIDTH / 2, CENTER))
        for i, (x, y) in enumerate(points):
            point = (
                round(move[0] * x + move[2] * y + move[4]),
                round(move[1] * x + move[3] * y + move[5]),
            )
            pen.lineTo(point) if i else pen.moveTo(point)
        pen.closePath()
        pen = None
        glyph.width = WIDTH


def _add_braille(font):
    with BRAILLE_JSON.open() as f:
        braille = json.load(f)
    for item in braille:
        code = int(item["code"], 16)
        if code in font:
            continue
        glyph = font.createChar(code)
        layer = fontforge.layer()
        for point in item["points"]:
            dot = fontforge.unitShape(0)
            dot.transform(
                psMat.compose(
                    psMat.scale(BRAILLE_RADIUS),
                    psMat.translate(BRAILLE_X[point // 4], BRAILLE_Y[point % 4]),
                )
            )
            layer += dot
        glyph.foreground = layer
        glyph.width = WIDTH


def _slant(font):
    # Around the centre of the line, so that glyphs stay in their cells.
    skew = psMat.skew(OBLIQUE_SKEW)
    mat = psMat.compose(skew, psMat.translate(-OBLIQUE_SKEW * CENTER, 0))
    for glyph in font.glyphs():
        if _is_line_glyph(glyph):
            continue
        width = glyph.width
        glyph.transform(mat)
        glyph.width = width
