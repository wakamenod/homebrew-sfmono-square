# -*- coding:utf-8 -*-
# Makes the zenkaku glyphs of OpenMono Square from BIZ UD Gothic, in the same
# way as biz_ud_mincho.py does from BIZ UD Mincho: the same glyphs are left
# out, and each glyph takes 1 or 2 cells by its width in BIZ UD Gothic.
from os import getenv

import biz_ud_mincho

# The size of BIZ UD Gothic glyphs, in percent.
try:
    SCALE = float(getenv("BIZ_UD_GOTHIC_SCALE", "92")) / 100
except ValueError:
    SCALE = 0.92


def modify(in_file):
    """in_file: BIZUDGothic-{Regular,Bold}.ttf"""
    return biz_ud_mincho.modify(in_file, SCALE)


def oblique(in_file):
    """in_file: modified-BIZUDGothic-{Regular,Bold}.ttf"""
    return biz_ud_mincho.oblique(in_file)
