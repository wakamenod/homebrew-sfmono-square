#!/usr/bin/env python3
"""
Packs the built fonts into one .tar.xz for each family, with the licenses of
their parts, and writes SHA256SUMS.

usage: script/package.py VERSION FONTS_DIR LICENSES_DIR OUT_DIR [VARIANT...]

FONTS_DIR holds the .otf files that build.py wrote.  LICENSES_DIR holds the
licenses of the source fonts, under the names in FAMILIES.  Without VARIANT,
all families in FAMILIES are packed.

The same input gives the same archives: names are in order, and times, owners
and modes are fixed.  (Another version of liblzma may compress differently.)
"""
import hashlib
import io
import lzma
import sys
import tarfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

GLYPHS = Path(__file__).resolve().parent.parent / "src" / "glyphs"
MTIME = 1798588800  # 2026-12-30 00:00:00 UTC
OFL = "SIL Open Font License 1.1"
GOOGLE = "https://github.com/google/fonts/tree/main/ofl/"

# The licenses of the Nerd Fonts glyph sets, for every family.
NERD_FONTS = {
    "Codicons-LICENSE.txt": "codicons/LICENSE.txt",
    "FontAwesome-LICENSE.txt": "font-awesome/LICENSE.txt",
    "MaterialDesignIcons-LICENSE.txt": "materialdesign/LICENSE",
    "Octicons-LICENSE.txt": "octicons/LICENSE",
    "PowerlineSymbols-LICENSE.txt": "powerline-symbols/LICENSE.txt",
    "WeatherIcons-OFL.txt": "weather-icons/OFL.txt",
    **{
        name: f"licenses/{name}"
        for name in (
            "Apache-2.0.txt",
            "Devicons-LICENSE.txt",
            "FontLogos-LICENSE.txt",
            "Nerd-Fonts-LICENSE.txt",
            "Pomicons-OFL.txt",
            "PowerlineExtra-LICENSE.txt",
            "README.txt",
        )
    },
}

OLD_STYLES = ("Mono", "Bold", "Italic", "Bold-Italic")
STYLES = ("Regular", "Bold", "Italic", "BoldItalic")

# Source fonts: name, address, maker, license, license file, reserved names.
LINE_SEED = (
    "LINE Seed JP",
    GOOGLE + "lineseedjp",
    "LY Corporation",
    OFL,
    "LINESeedJP-OFL.txt",
    None,
)
FAMILIES = {
    "ud": {
        "family": "Go Mono Square UD",
        "styles": OLD_STYLES,
        "sources": [
            (
                "Go Mono",
                "https://go.dev/blog/go-fonts",
                "Bigelow & Holmes Inc.",
                "BSD-style license, the same as Go",
                "Go-LICENSE.txt",
                None,
            ),
            (
                "BIZ UD Mincho",
                GOOGLE + "bizudmincho",
                "Type Bank Co. and Morisawa Inc.",
                OFL,
                "BIZUDMincho-OFL.txt",
                None,
            ),
        ],
        "scale": 88,
        "changes": [],
    },
    "openmono": {
        "family": "OpenMono Square",
        "styles": OLD_STYLES,
        "sources": [
            (
                "OpenMono 1.002",
                "https://github.com/anomalyco/openmono",
                "Anomaly, based on Iosevka by Renzhi Li",
                OFL,
                "OpenMono-OFL.txt",
                None,
            ),
            (
                "BIZ UD Gothic",
                GOOGLE + "bizudgothic",
                "Type Bank Co. and Morisawa Inc.",
                OFL,
                "BIZUDGothic-OFL.txt",
                None,
            ),
        ],
        "scale": 92,
        "changes": ["Ligatures are removed."],
    },
    "jetbrains": {
        "family": "JB Mono Square",
        "styles": STYLES,
        "sources": [
            (
                "JetBrains Mono 2.304",
                "https://github.com/JetBrains/JetBrainsMono",
                "JetBrains",
                OFL,
                "JetBrainsMono-OFL.txt",
                None,
            ),
            LINE_SEED,
        ],
        "scale": 95,
        "changes": [
            "Ligatures are removed.",
            "Bold is JetBrains Mono ExtraBold.",
        ],
    },
    "plex": {
        "family": "Oxo Mono Square",
        "styles": STYLES,
        "sources": [
            (
                "IBM Plex Mono",
                GOOGLE + "ibmplexmono",
                "IBM Corp.",
                OFL,
                "IBMPlexMono-OFL.txt",
                '"Plex"',
            ),
            (
                "IBM Plex Sans JP",
                GOOGLE + "ibmplexsansjp",
                "IBM Corp.",
                OFL,
                "IBMPlexSansJP-OFL.txt",
                '"Plex"',
            ),
        ],
        "scale": 93,
        "changes": ["Ligatures are removed."],
    },
    "commit": {
        "family": "Commit Mono Square",
        "styles": STYLES,
        "sources": [
            (
                "Commit Mono 1.143",
                "https://github.com/eigilnikolajsen/commit-mono",
                # Its license file has no copyright notice; this is the font's.
                "Eigil Nikolajsen (Copyright 2023 Commit Mono authors)",
                OFL,
                "CommitMono-OFL.txt",
                None,
            ),
            (
                "Zen Maru Gothic",
                GOOGLE + "zenmarugothic",
                "The Zen Maru Gothic Project Authors",
                OFL,
                "ZenMaruGothic-OFL.txt",
                None,
            ),
        ],
        "scale": 95,
        "changes": ["Ligatures are removed."],
    },
    "geist": {
        "family": "Geist Mono Square",
        "styles": STYLES,
        "sources": [
            (
                "Geist Mono",
                GOOGLE + "geistmono",
                "Vercel",
                OFL,
                "GeistMono-OFL.txt",
                None,
            ),
            LINE_SEED,
        ],
        "scale": 95,
        "changes": [
            "Ligatures are removed.",
            "Geist Mono is used at the weights 440 and 780.",
        ],
    },
    "ptmono": {
        "family": "Pencil Mono Square",
        "styles": STYLES,
        "sources": [
            (
                "PT Mono",
                GOOGLE + "ptmono",
                "ParaType",
                OFL,
                "PTMono-OFL.txt",
                '"PT Sans", "PT Serif", "PT Mono" and "ParaType"',
            ),
            (
                "Klee One",
                GOOGLE + "kleeone",
                "Fontworks",
                OFL,
                "KleeOne-OFL.txt",
                None,
            ),
        ],
        "scale": 100,
        "changes": [
            "Ligatures are removed.",
            "PT Mono has one style only: Bold is made by thickening its strokes, "
            "and the italics by slanting it.",
            "Bold takes Klee One SemiBold.",
        ],
    },
}


def readme(entry, version):
    """The README.txt of a family: its sources, changes and license."""
    family = entry["family"]
    latin, japanese = entry["sources"]
    title = f"{family} {version}"
    changes = [
        f"The glyphs of {latin[0]} are scaled to a cell of 1024 units in an em "
        "of 2048.",
        f"The Japanese glyphs of {japanese[0]} are scaled to {entry['scale']}% "
        "and take one cell or two; they are slanted in the italic styles.",
        *entry["changes"],
        "Icons of Nerd Fonts are added.",
    ]
    lines = [
        title,
        "=" * len(title),
        "",
        f"A monospaced font for terminals and editors: {latin[0]} with the",
        f"Japanese glyphs of {japanese[0]} and the icons of Nerd Fonts.",
        "One Japanese character takes exactly two cells.",
        "",
        "Files:",
        *(f"* {name}" for name in font_files(entry)),
        "",
        "Sources, with their licenses in licenses/:",
    ]
    for name, address, maker, license_name, license_file, reserved in entry["sources"]:
        lines += [
            f"* {name}, by {maker}",
            f"  {address}",
            f"  {license_name}: {license_file}",
        ]
        if reserved:
            lines.append(f"  Reserved Font Names: {reserved}")
    lines += [
        "* Icons of Nerd Fonts: nerd-fonts/README.txt",
        "",
        "Changes:",
        *(f"* {change}" for change in changes),
        "",
        "The build scripts are a fork of SF Mono Square,",
        "https://github.com/delphinus/homebrew-sfmono-square.",
        "",
        f"{family} is a modified version of the fonts above and is under the",
        f"{OFL}.  It comes without any warranty.  The makers of",
        "the source fonts do not endorse it.",
        "",
    ]
    return "\n".join(lines)


def font_files(entry):
    compact = entry["family"].replace(" ", "")
    return [f"{compact}-{style}.otf" for style in entry["styles"]]


def package(variant, version, fonts, licenses, out):
    """Writes the archive of a family; returns the lines for SHA256SUMS."""
    entry = FAMILIES[variant]
    top = entry["family"].replace(" ", "")
    files = {"README.txt": readme(entry, version).encode()}
    for name in font_files(entry):
        files[name] = (fonts / name).read_bytes()
    for source in entry["sources"]:
        files[f"licenses/{source[4]}"] = (licenses / source[4]).read_bytes()
    for name, path in NERD_FONTS.items():
        files[f"licenses/nerd-fonts/{name}"] = (GLYPHS / path).read_bytes()

    data = io.BytesIO()
    with tarfile.open(fileobj=data, mode="w", format=tarfile.USTAR_FORMAT) as tar:
        for name in sorted(files):
            info = tarfile.TarInfo(f"{top}/{name}")
            info.size = len(files[name])
            info.mtime = MTIME
            info.mode = 0o644
            tar.addfile(info, io.BytesIO(files[name]))
    archive = lzma.compress(data.getvalue(), preset=9)
    archive_name = f"{top}-{version}.tar.xz"
    (out / archive_name).write_bytes(archive)
    return [(archive_name, archive)] + [
        (f"{top}/{name}", files[name]) for name in font_files(entry)
    ]


def main(version, fonts, licenses, out, *variants):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(max_workers=2) as executor:
        jobs = [
            executor.submit(package, v, version, Path(fonts), Path(licenses), out)
            for v in variants or FAMILIES
        ]
        sums = [
            f"{hashlib.sha256(content).hexdigest()}  {name}  {len(content)}"
            for job in jobs
            for name, content in job.result()
        ]
    print("\n".join(sums))
    archives = [line.rsplit("  ", 1)[0] for line in sums if ".tar.xz" in line]
    (out / "SHA256SUMS").write_text("\n".join(archives) + "\n")


if __name__ == "__main__":
    if len(sys.argv) < 5:
        sys.exit(__doc__)
    main(*sys.argv[1:])
