"""Rebuild the checked-in WOFF and manifest with Python 3, fonttools and skia-pathops."""
import json
from pathlib import Path

import pathops
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.svgLib.path import parse_path

ROOT = Path(__file__).resolve().parents[1]

# Round-ended strokes on a 16px grid. Aliases share one outline.
def circle(x, y, r):
    return f'M{x-r} {y}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0Z'


frame = 'M4 2.5h8q2.5 0 2.5 2.5v6q0 2.5-2.5 2.5H4q-2.5 0-2.5-2.5V5q0-2.5 2.5-2.5Z'
sheet = 'M5 1.5h4l4 4V12q0 2.5-2.5 2.5H5Q3 14.5 3 12.5v-9q0-2 2-2ZM9 1.5v3q0 1 1 1h3'
cross = 'M4 4l8 8M4 12l8-8'
play = 'M4 3Q4 1 6 2.2l8 5q1.2.8 0 1.6l-8 5Q4 15 4 13Z'
dots = ''.join(circle(x, 8, .45) for x in [3, 8, 13])
branch = circle(4, 3, 1.65) + circle(4, 13, 1.65) + circle(12, 4, 1.65) + 'M4 4.7v6.5M4 11Q4 8 8 8T12 5.6'
refresh = 'M13.5 6A5.8 5.8 0 1 0 13.4 10M13.5 2v4h-4'
icons = {
    'files': 'M5 11H4Q2 11 2 9V3.5q0-2 2-2h4q2 0 2 2v1M7 5h5q2 0 2 2v5.5q0 2-2 2H7q-2 0-2-2V7q0-2 2-2Z',
    'file': sheet,
    'search': circle(6.8, 6.8, 5) + 'M10.5 10.5l4 4',
    'source-control git-branch': branch,
    'extensions': 'M3 2h2.3q1.2 0 1.2 1.2v2.3q0 1.2-1.2 1.2H3q-1.2 0-1.2-1.2V3.2Q1.8 2 3 2Z'
                  'M3 9h2.3q1.2 0 1.2 1.2v2.3q0 1.2-1.2 1.2H3q-1.2 0-1.2-1.2v-2.3Q1.8 9 3 9Z'
                  'M10 9h2.3q1.2 0 1.2 1.2v2.3q0 1.2-1.2 1.2H10q-1.2 0-1.2-1.2v-2.3Q8.8 9 10 9Z'
                  'M11 1.5q.7-.7 1.4 0l2 2q.7.7 0 1.4l-2 2q-.7.7-1.4 0l-2-2q-.7-.7 0-1.4Z',
    'account': circle(8, 8, 6.6) + circle(8, 6.4, 2.3) + 'M3.4 12.5Q8 7.4 12.6 12.5',
    'settings-gear gear': circle(8, 8, 2.4) + circle(8, 8, 5.35)
                          + 'M8 1v1.5M8 13.5V15M1 8h1.5M13.5 8H15M3 3l1.1 1.1M11.9 11.9 13 13M3 13l1.1-1.1M11.9 4.1 13 3',
    'settings': 'M2 5h2m4 0h6M2 11h6m4 0h2' + circle(6, 5, 2) + circle(10, 11, 2),
    'terminal': frame + 'M4.5 5.8 7 8l-2.5 2.2M9 10.4h2.7',
    'split-horizontal': frame + 'M8 3v10',
    'split-vertical': frame + 'M2 8h12',
    'layout-sidebar-left': frame + 'M6 3v10',
    'layout-sidebar-right': frame + 'M10 3v10',
    'layout-panel': frame + 'M2 9h12',
    'new-file': 'M8 14.5H5q-2 0-2-2v-9q0-2 2-2h4l4 4v2M9 1.5v4h4M12 9v5.5M9.25 11.75h5.5',
    'new-folder': 'M7 13H3.5q-2 0-2-2V5q0-2 2-2H6l2 2h4.5q2 0 2 2M12 9v5.5M9.25 11.75h5.5',
    'refresh debug-restart': refresh,
    'collapse-all': 'M4 11H3q-1.5 0-1.5-1.5V3q0-1.5 1.5-1.5h6.5Q11 1.5 11 3v1M6.5 5H13q1.5 0 1.5 1.5V13q0 1.5-1.5 1.5H6.5Q5 14.5 5 13V6.5Q5 5 6.5 5ZM7.8 9.75h4',
    'arrow-left': 'M7 3 2 8l5 5M2 8h12',
    'arrow-right': 'M9 3l5 5-5 5M2 8h12',
    'chevron-left': 'M10 3.5 5.5 8l4.5 4.5',
    'chevron-right': 'M6 3.5 10.5 8 6 12.5',
    'chevron-up': 'M3.5 10 8 5.5l4.5 4.5',
    'chevron-down': 'M3.5 6 8 10.5 12.5 6',
    'tree-item-expanded': 'M4.5 6.25 8 9.75l3.5-3.5',
    'close x': cross,
    'check': 'M2 8.2 6 12l8-8',
    'add': 'M2.5 8h11M8 2.5v11',
    'remove': 'M2.5 8h11',
    'ellipsis toolbar-more': dots,
    'play debug-start': play,
    'debug-alt': 'M2 12V3Q2 1 4 2.2L12 7M2 13l4-2.4' + circle(11, 11.25, 2.8)
                 + 'M11 9v5M7 11h1M14 11h1M8 8l1 1M13 9l1-1M7.5 14l1.2-1M13.3 13l1.2 1',
    'debug-pause': 'M5.5 3v10M10.5 3v10',
    'debug-stop': 'M5 3h6q2 0 2 2v6q0 2-2 2H5q-2 0-2-2V5q0-2 2-2Z',
    'bell': 'M3.6 6a4.4 4.4 0 1 1 8.8 0q0 3 1.4 4.4.9 1.2-.8 1.2H3q-1.7 0-.8-1.2Q3.6 9 3.6 6ZM6.5 14q1.5 1.3 3 0',
    'info': circle(8, 8, 6.5) + 'M8 7.3v4M8 4.6v.15',
    'error': circle(8, 8, 6.5) + 'M5.8 5.8 10.2 10.2M10.2 5.8 5.8 10.2',
    'warning': 'M6.8 2.7q1.2-2.2 2.4 0l5.3 9.3q1 1.8-1.2 1.8H2.7Q.5 13.8 1.5 12ZM8 6v3M8 11.3v.1',
}


def glyph(svg):
    path = pathops.Path()
    parse_path(svg, path.getPen())
    path = path.transform(64, 0, 0, -64, 0, 896)
    path.stroke(88, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 4)
    path.convertConicsToQuads(.25)
    path.simplify(clockwise=True)
    pen = TTGlyphPen(None)
    path.draw(Cu2QuPen(pen, max_err=.5))
    return pen.glyph()


def build():
    manifest = {'fonts': [{'id': 'swiftdark', 'weight': 'normal', 'style': 'normal',
                           'src': [{'path': './swiftdark.woff', 'format': 'woff'}]}],
                'iconDefinitions': {}}
    glyphs = {'.notdef': TTGlyphPen(None).glyph()}
    cmap = {}
    for code, (names, svg) in enumerate(icons.items(), 0xE001):
        name = names.split()[0]
        glyphs[name] = glyph(svg)
        cmap[code] = name
        for alias in names.split():
            manifest['iconDefinitions'][alias] = {'fontCharacter': f'\\{code:04X}'}

    font = FontBuilder(1024, isTTF=True)
    font.setupGlyphOrder(list(glyphs))
    font.setupCharacterMap(cmap)
    font.setupGlyf(glyphs)
    font.setupHorizontalMetrics({key: (1024, getattr(g, 'xMin', 0)) for key, g in glyphs.items()})
    font.setupHorizontalHeader(ascent=896, descent=-128)
    font.setupNameTable({'familyName': 'SwiftDark', 'styleName': 'Regular',
                         'fullName': 'SwiftDark Regular', 'psName': 'SwiftDark-Regular'})
    font.setupOS2(sTypoAscender=896, sTypoDescender=-128, usWinAscent=896, usWinDescent=128)
    font.setupPost()
    font.font.recalcTimestamp = False
    font.font['head'].created = font.font['head'].modified = 3800000000
    font.font.flavor = 'woff'
    font.save(ROOT / 'swiftdark.woff')
    (ROOT / 'swiftdark-product-icons.json').write_text(json.dumps(manifest, indent=2) + '\n')


if __name__ == '__main__':
    build()
