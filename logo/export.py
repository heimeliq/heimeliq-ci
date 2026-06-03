#!/usr/bin/env python3
"""Export heimeliq SVG logos to PNG variants with trademark metadata.

Erzeugt für jede der vier Quell-SVGs (heimeliq-{icon,logo}{,-inverse}.svg)
PNG-Exporte in mehreren Größen und schreibt die Marken-/Urheberinformationen
aus TRADEMARK.md als PNG-Metadaten (tEXt-Chunks) in jede Datei.

Varianten pro SVG:
  * gruen-papier        — Reetgrün auf Papier (Original-Hintergrund)
  * invers              — Papier auf Reetgrün
  * transparent         — Reetgrün-Striche auf transparentem Hintergrund
  * invers-transparent  — Papier-Striche auf transparentem Hintergrund

Abhängigkeiten: inkscape (≥ 1.0), exiftool, python3.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = HERE                       # logo/
DST = os.path.join(HERE, 'exports')

ICON_SIZES = [32, 64, 128, 256, 512]
LOGO_SIZES = [440, 880, 1760]

TM_AUTHOR = 'Bastian Menningen'
TM_COPYRIGHT = '© Bastian Menningen — Name "heimeliq" und heimeliq-Logo sind geschützt'
TM_DESCRIPTION = (
    'Marke und Logo des Projekts heimeliq. Nutzung gemäß '
    'Marken-Nutzungsrichtlinie: '
    'https://github.com/heimeliq/heimeliq-ci/blob/main/TRADEMARK.md — '
    'Kontakt: info@heimeliq.de'
)
TM_SOURCE = 'https://github.com/heimeliq/heimeliq-ci'

# Hintergrund-Rechteck-ID je SVG-Datei (wird für die transparenten
# Varianten entfernt).
SVG_BG = {
    'heimeliq-icon.svg':         'rect2',
    'heimeliq-icon-inverse.svg': 'rect2',
    'heimeliq-logo.svg':         'rect1',
    'heimeliq-logo-inverse.svg': 'rect1',
}


def make_transparent_svgs(tmpdir):
    """Make copies of each SVG with the background rect removed."""
    for filename, bg_id in SVG_BG.items():
        with open(os.path.join(SRC, filename), 'r', encoding='utf-8') as f:
            svg = f.read()
        pattern = r'<rect[^<>]*?\sid="' + re.escape(bg_id) + r'"[^<>]*?/>'
        new_svg, n = re.subn(pattern, '', svg, count=1, flags=re.DOTALL)
        if n != 1:
            sys.exit(f'ERROR: bg rect "{bg_id}" not removed from {filename} '
                     f'(matches={n})')
        with open(os.path.join(tmpdir, filename), 'w', encoding='utf-8') as f:
            f.write(new_svg)


def export_png(svg_path, png_path, width):
    """Export an SVG to PNG at the given pixel width using Inkscape."""
    subprocess.run([
        'inkscape',
        '--export-type=png',
        f'--export-filename={png_path}',
        f'--export-width={width}',
        '--export-area-page',
        svg_path,
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def write_metadata(png_path, title):
    """Add trademark metadata as PNG tEXt chunks via exiftool."""
    subprocess.run([
        'exiftool', '-overwrite_original', '-q',
        f'-PNG:Title={title}',
        f'-PNG:Author={TM_AUTHOR}',
        f'-PNG:Copyright={TM_COPYRIGHT}',
        f'-PNG:Description={TM_DESCRIPTION}',
        f'-PNG:Source={TM_SOURCE}',
        '-PNG:Software=Inkscape',
        png_path,
    ], check=True)


def export_set(src_svg, prefix, sizes, kind_label):
    """Export PNGs at all sizes from a single SVG source."""
    title = f'heimeliq {kind_label}'
    for size in sizes:
        png_path = os.path.join(DST, f'{prefix}_{size}.png')
        export_png(src_svg, png_path, size)
        write_metadata(png_path, title)
        print(f'  {os.path.basename(png_path)}')


def main():
    for tool in ('inkscape', 'exiftool'):
        if shutil.which(tool) is None:
            sys.exit(f'ERROR: required tool not found: {tool}')

    os.makedirs(DST, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix='heimeliq-svg-') as tmp:
        print('Step 1: build transparent SVG variants')
        make_transparent_svgs(tmp)

        print('\nStep 2: export ICON variants')
        export_set(os.path.join(SRC, 'heimeliq-icon.svg'),
                   'heimeliq-icon_gruen-papier',       ICON_SIZES, 'Icon')
        export_set(os.path.join(SRC, 'heimeliq-icon-inverse.svg'),
                   'heimeliq-icon_invers',             ICON_SIZES, 'Icon (Inverse)')
        export_set(os.path.join(tmp, 'heimeliq-icon.svg'),
                   'heimeliq-icon_transparent',        ICON_SIZES, 'Icon')
        export_set(os.path.join(tmp, 'heimeliq-icon-inverse.svg'),
                   'heimeliq-icon_invers-transparent', ICON_SIZES, 'Icon (Inverse)')

        print('\nStep 3: export LOGO variants')
        export_set(os.path.join(SRC, 'heimeliq-logo.svg'),
                   'heimeliq-logo_gruen-papier',       LOGO_SIZES, 'Logo')
        export_set(os.path.join(SRC, 'heimeliq-logo-inverse.svg'),
                   'heimeliq-logo_invers',             LOGO_SIZES, 'Logo (Inverse)')
        export_set(os.path.join(tmp, 'heimeliq-logo.svg'),
                   'heimeliq-logo_transparent',        LOGO_SIZES, 'Logo')
        export_set(os.path.join(tmp, 'heimeliq-logo-inverse.svg'),
                   'heimeliq-logo_invers-transparent', LOGO_SIZES, 'Logo (Inverse)')

    print('\nDone.')


if __name__ == '__main__':
    main()
