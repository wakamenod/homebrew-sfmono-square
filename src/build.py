# -*- coding:utf-8 -*-
import sys
from os import getenv

from concurrent.futures import ProcessPoolExecutor, as_completed
import font_patcher
import shippori_mincho
import biz_ud_mincho
import biz_ud_gothic
import gofont_mono
import latin_mono
import openmono
import sfmono_square
import fonttools
import zenkaku_fonts

# Which font to build: "shippori" (Go Mono Square, the default), "ud" (Go Mono
# Square UD, with BIZ UD Mincho), "openmono" (OpenMono Square, with BIZ UD
# Gothic), another key of VARIANTS, or "all".  build() takes it as an argument;
# without one, it reads this environment variable.
VARIANT_ENV = "GOMONO_SQUARE_VARIANT"
DEFAULT_VARIANT = "shippori"

GOFONT_MONO = [
    ["Go-Mono.ttf"],
    ["Go-Mono-Bold.ttf"],
    ["Go-Mono-Italic.ttf"],
    ["Go-Mono-Bold-Italic.ttf"],
]
# Go Mono files made by gofont_mono.modify, and the style each one becomes.
GOFONT_MONO_1X2 = [
    ["GoMono-1x2-Go-Mono.ttf", "Mono", "Regular"],
    ["GoMono-1x2-Bold.ttf", "Bold", "Bold"],
    ["GoMono-1x2-Italic.ttf", "Italic", "RegularItalic"],
    ["GoMono-1x2-Bold-Italic.ttf", "Bold-Italic", "BoldItalic"],
]
# The family names of the fonts made from latin_mono.py and zenkaku_fonts.py.
# This is the only place to change them.  "Plex" and "PT Mono" are reserved
# font names, so no name may contain them.
FAMILIES = {
    "jetbrains": "JB Mono Square",
    "plex": "Oxo Mono Square",
    "commit": "Commit Mono Square",
    "geist": "Geist Mono Square",
    "ptmono": "Pencil Mono Square",
}
STYLES = {
    "Regular": "Regular",
    "Bold": "Bold",
    "Italic": "RegularItalic",
    "BoldItalic": "BoldItalic",
}


def _latin(name, key, zenkaku, files):
    """
    An entry of HANKAKU for a font made by latin_mono.modify.
    key: the name of the files it makes.
    zenkaku: the source zenkaku font.
    files: for Regular, Bold, Italic and BoldItalic, the source file and the
           arguments of latin_mono.modify after zenkaku.
    """
    ext = files[0][0][-4:]
    return {
        "name": name,
        "module": latin_mono,
        "source": [
            [file, key, style, zenkaku, *args]
            for style, (file, *args) in zip(STYLES, files)
        ],
        "1x2": [
            [f"{key}-1x2-{style}{ext}", style, fs_style]
            for style, fs_style in STYLES.items()
        ],
        "orig": files[0][0],
    }


def _square(key, hankaku_name, zenkaku_name, zenkaku, bold="Bold"):
    """
    An entry of VARIANTS for a font made by latin_mono and zenkaku_fonts.
    zenkaku: the source zenkaku files, without their style.
    bold: the style of the zenkaku file for Bold.
    """
    return {
        "name": zenkaku_name,
        "hankaku": key,
        "module": zenkaku_fonts,
        "family": FAMILIES[key],
        # This font is a modified version of both fonts, which are under the OFL.
        "license": "Licensed under the SIL Open Font License, Version 1.1, "
        f"as a modified version of {hankaku_name} and of {zenkaku_name}.",
        "source": [[f"{zenkaku}-Regular.ttf"], [f"{zenkaku}-{bold}.ttf"]],
        "modified": [
            [f"modified-{zenkaku}-Regular.ttf"],
            [f"modified-{zenkaku}-{bold}.ttf"],
        ],
        "zenkaku": [
            f"modified-{zenkaku}-Regular.ttf",
            f"modified-{zenkaku}-{bold}.ttf",
            f"modified-{zenkaku}-Oblique.ttf",
            f"modified-{zenkaku}-{bold}Oblique.ttf",
        ],
        "plain_styles": True,
    }


# Hankaku (ASCII) fonts.  "source" files are made into "1x2" files by
# "module", for Regular, Bold, Italic and Bold-Italic; "orig" is read for its
# copyright.
HANKAKU = {
    "gomono": {
        "name": "Go Mono",
        "module": gofont_mono,
        "source": GOFONT_MONO,
        "1x2": GOFONT_MONO_1X2,
        "orig": "Go-Mono.ttf",
    },
    "openmono": {
        "name": "OpenMono",
        "module": openmono,
        "source": [
            ["OpenMono-Regular.ttf"],
            ["OpenMono-Bold.ttf"],
            ["OpenMono-Italic.ttf"],
            ["OpenMono-BoldItalic.ttf"],
        ],
        "1x2": [
            ["OpenMono-1x2-Mono.ttf", "Mono", "Regular"],
            ["OpenMono-1x2-Bold.ttf", "Bold", "Bold"],
            ["OpenMono-1x2-Italic.ttf", "Italic", "RegularItalic"],
            ["OpenMono-1x2-Bold-Italic.ttf", "Bold-Italic", "BoldItalic"],
        ],
        "orig": "OpenMono-Regular.ttf",
    },
    # ExtraBold, because the strokes of LINE Seed JP Bold are as thick.
    "jetbrains": _latin(
        "JetBrains Mono",
        "JBMono",
        "LINESeedJP-Regular.ttf",
        [
            ["JetBrainsMono-Regular.ttf"],
            ["JetBrainsMono-ExtraBold.ttf"],
            ["JetBrainsMono-Italic.ttf"],
            ["JetBrainsMono-ExtraBoldItalic.ttf"],
        ],
    ),
    "plex": _latin(
        "IBM Plex Mono",
        "OxoMono",
        "IBMPlexSansJP-Regular.ttf",
        [
            ["IBMPlexMono-Regular.ttf"],
            ["IBMPlexMono-Bold.ttf"],
            ["IBMPlexMono-Italic.ttf"],
            ["IBMPlexMono-BoldItalic.ttf"],
        ],
    ),
    "commit": _latin(
        "Commit Mono",
        "CommitMono",
        "ZenMaruGothic-Regular.ttf",
        [
            ["CommitMono-400-Regular.otf"],
            ["CommitMono-700-Regular.otf"],
            ["CommitMono-400-Italic.otf"],
            ["CommitMono-700-Italic.otf"],
        ],
    ),
    # A variable font: the weights with strokes as thick as LINE Seed JP's.
    "geist": _latin(
        "Geist Mono",
        "GeistMono",
        "LINESeedJP-Regular.ttf",
        [
            ["GeistMono[wght].ttf", 440],
            ["GeistMono[wght].ttf", 780],
            ["GeistMono-Italic[wght].ttf", 440],
            ["GeistMono-Italic[wght].ttf", 780],
        ],
    ),
    # PT Mono has one style only.  Bold gets strokes 28/1000 em thicker (from
    # 83 to 111); both italics are slanted.
    "ptmono": _latin(
        "PT Mono",
        "PencilMono",
        "KleeOne-Regular.ttf",
        [
            ["PTM55FT.ttf"],
            ["PTM55FT.ttf", None, 28],
            ["PTM55FT.ttf", None, 0, True],
            ["PTM55FT.ttf", None, 28, True],
        ],
    ),
}
VARIANTS = {
    "shippori": {
        "name": "Shippori Mincho",
        "hankaku": "gomono",
        "module": shippori_mincho,
        "family": "Go Mono Square",
        "source": [["ShipporiMincho-Regular.ttf"], ["ShipporiMincho-Bold.ttf"]],
        "modified": [
            ["modified-ShipporiMincho-regular.ttf"],
            ["modified-ShipporiMincho-bold.ttf"],
        ],
        # zenkaku fonts for Regular, Bold, Italic and Bold-Italic
        "zenkaku": [
            "modified-ShipporiMincho-Regular.ttf",
            "modified-ShipporiMincho-Bold.ttf",
            "modified-ShipporiMincho-oblique.ttf",
            "modified-ShipporiMincho-bold-oblique.ttf",
        ],
    },
    "ud": {
        "name": "BIZ UD Mincho",
        "hankaku": "gomono",
        "module": biz_ud_mincho,
        "family": "Go Mono Square UD",
        # This font is a modified version of BIZ UD Mincho, so the OFL applies.
        "license": "Licensed under the SIL Open Font License, Version 1.1, "
        "as a modified version of BIZ UD Mincho.",
        "source": [["BIZUDMincho-Regular.ttf"], ["BIZUDMincho-Bold.ttf"]],
        "modified": [
            ["modified-BIZUDMincho-Regular.ttf"],
            ["modified-BIZUDMincho-Bold.ttf"],
        ],
        "zenkaku": [
            "modified-BIZUDMincho-Regular.ttf",
            "modified-BIZUDMincho-Bold.ttf",
            "modified-BIZUDMincho-Oblique.ttf",
            "modified-BIZUDMincho-BoldOblique.ttf",
        ],
    },
    "openmono": {
        "name": "BIZ UD Gothic",
        "hankaku": "openmono",
        "module": biz_ud_gothic,
        "family": "OpenMono Square",
        # This font is a modified version of OpenMono and of BIZ UD Gothic,
        # both under the OFL.
        "license": "Licensed under the SIL Open Font License, Version 1.1, "
        "as a modified version of OpenMono and of BIZ UD Gothic.",
        "source": [["BIZUDGothic-Regular.ttf"], ["BIZUDGothic-Bold.ttf"]],
        "modified": [
            ["modified-BIZUDGothic-Regular.ttf"],
            ["modified-BIZUDGothic-Bold.ttf"],
        ],
        "zenkaku": [
            "modified-BIZUDGothic-Regular.ttf",
            "modified-BIZUDGothic-Bold.ttf",
            "modified-BIZUDGothic-Oblique.ttf",
            "modified-BIZUDGothic-BoldOblique.ttf",
        ],
    },
    "jetbrains": _square("jetbrains", "JetBrains Mono", "LINE Seed JP", "LINESeedJP"),
    "plex": _square("plex", "IBM Plex Mono", "IBM Plex Sans JP", "IBMPlexSansJP"),
    "commit": _square("commit", "Commit Mono", "Zen Maru Gothic", "ZenMaruGothic"),
    "geist": _square("geist", "Geist Mono", "LINE Seed JP", "LINESeedJP"),
    "ptmono": _square("ptmono", "PT Mono", "Klee One", "KleeOne", bold="SemiBold"),
}
OUT_DIR = "build"


def variants(variant=None):
    variant = variant or getenv(VARIANT_ENV) or DEFAULT_VARIANT
    if variant == "all":
        return list(VARIANTS)
    if variant not in VARIANTS:
        raise ValueError(
            f"unknown variant: {variant} (choose {', '.join(VARIANTS)} or all)"
        )
    return [variant]


def build(version, variant=None):
    names = variants(variant)
    for name in names:
        v = VARIANTS[name]
        print(f"---- modifying {v['name']} ----")
        if concurrent_execute(v["module"].modify, v["source"]):
            return 1
        print(f"---- making oblique version of {v['name']} ----")
        if concurrent_execute(v["module"].oblique, v["modified"]):
            return 1
    for key in dict.fromkeys(VARIANTS[name]["hankaku"] for name in names):
        h = HANKAKU[key]
        print(f"---- modifying {h['name']} ----")
        if concurrent_execute(h["module"].modify, h["source"]):
            return 1
    for name in names:
        if build_family(VARIANTS[name], version):
            return 1
    return 0


def build_family(v, version):
    family = v["family"]
    zenkaku_orig = v["source"][0][0]
    h = HANKAKU[v["hankaku"]]
    out_files = [
        [f"{family.replace(' ', '')}-{style}.otf", fs_style]
        for (_, style, fs_style) in h["1x2"]
    ]
    print(f"---- generate {family} ----")
    args = [
        [
            hankaku[0],
            zenkaku,
            version,
            family,
            zenkaku_orig,
            v.get("license"),
            h["orig"],
            v.get("plain_styles", False),
        ]
        for (hankaku, zenkaku) in zip(h["1x2"], v["zenkaku"])
    ]
    if concurrent_execute(sfmono_square.generate, args):
        return 1
    print(f"---- adding nerd-fonts glyphs to {family} ----")
    args = [[a[0], OUT_DIR] for a in out_files]
    if concurrent_execute(font_patcher.patch, args):
        return 1
    print(f"---- overwriting table of {family} with fonttools")
    args = [[f"{OUT_DIR}/{a[0]}", a[1]] for a in out_files]
    if concurrent_execute(fonttools.update, args):
        return 1
    return 0


def concurrent_execute(func, args):
    executor = ProcessPoolExecutor()
    futures = [executor.submit(func, *a) for a in args]
    return 1 if any([r.result() for r in as_completed(futures)]) else 0
