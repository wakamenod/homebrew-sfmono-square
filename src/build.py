# -*- coding:utf-8 -*-
import sys
from os import getenv

from concurrent.futures import ProcessPoolExecutor, as_completed
import font_patcher
import shippori_mincho
import biz_ud_mincho
import gofont_mono
import sfmono_square
import fonttools

# Which font to build: "shippori" (Go Mono Square, the default), "ud" (Go Mono
# Square UD, with BIZ UD Mincho) or "all".  build() takes it as an argument;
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
VARIANTS = {
    "shippori": {
        "name": "Shippori Mincho",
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
    print("---- modifying Go Mono ----")
    if concurrent_execute(gofont_mono.modify, GOFONT_MONO):
        return 1
    for name in names:
        if build_family(VARIANTS[name], version):
            return 1
    return 0


def build_family(v, version):
    family = v["family"]
    zenkaku_orig = v["source"][0][0]
    out_files = [
        [f"{family.replace(' ', '')}-{style}.otf", fs_style]
        for (_, style, fs_style) in GOFONT_MONO_1X2
    ]
    print(f"---- generate {family} ----")
    args = [
        [hankaku[0], zenkaku, version, family, zenkaku_orig, v.get("license")]
        for (hankaku, zenkaku) in zip(GOFONT_MONO_1X2, v["zenkaku"])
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
