"""Rebuild both product icon themes. See README for the development dependencies."""
import argparse
import json
import xml.etree.ElementTree as ET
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
OUTLINE = {
    'files': 'M5 11H4Q2 11 2 9V3.5q0-2 2-2h4q2 0 2 2v1M7 5h5q2 0 2 2v5.5q0 2-2 2H7q-2 0-2-2V7q0-2 2-2Z',
    'file': sheet,
    'magnifying-glass': circle(6.8, 6.8, 5) + 'M10.5 10.5l4 4',
    'git-branch': branch,
    'squares-four': 'M3 2h2.3q1.2 0 1.2 1.2v2.3q0 1.2-1.2 1.2H3q-1.2 0-1.2-1.2V3.2Q1.8 2 3 2Z'
                  'M3 9h2.3q1.2 0 1.2 1.2v2.3q0 1.2-1.2 1.2H3q-1.2 0-1.2-1.2v-2.3Q1.8 9 3 9Z'
                  'M10 9h2.3q1.2 0 1.2 1.2v2.3q0 1.2-1.2 1.2H10q-1.2 0-1.2-1.2v-2.3Q8.8 9 10 9Z'
                  'M11 1.5q.7-.7 1.4 0l2 2q.7.7 0 1.4l-2 2q-.7.7-1.4 0l-2-2q-.7-.7 0-1.4Z',
    'user-circle': circle(8, 8, 6.6) + circle(8, 6.4, 2.3) + 'M3.4 12.5Q8 7.4 12.6 12.5',
    'gear-six': circle(8, 8, 2.4) + circle(8, 8, 5.35)
                          + 'M8 1v1.5M8 13.5V15M1 8h1.5M13.5 8H15M3 3l1.1 1.1M11.9 11.9 13 13M3 13l1.1-1.1M11.9 4.1 13 3',
    'sliders-horizontal': 'M2 5h2m4 0h6M2 11h6m4 0h2' + circle(6, 5, 2) + circle(10, 11, 2),
    'terminal-window': frame + 'M4.5 5.8 7 8l-2.5 2.2M9 10.4h2.7',
    'columns': frame + 'M8 3v10',
    'rows': frame + 'M2 8h12',
    'file-plus': 'M8 14.5H5q-2 0-2-2v-9q0-2 2-2h4l4 4v2M9 1.5v4h4M12 9v5.5M9.25 11.75h5.5',
    'folder-plus': 'M7 13H3.5q-2 0-2-2V5q0-2 2-2H6l2 2h4.5q2 0 2 2M12 9v5.5M9.25 11.75h5.5',
    'arrow-clockwise': refresh,
    'minus-square': 'M4 11H3q-1.5 0-1.5-1.5V3q0-1.5 1.5-1.5h6.5Q11 1.5 11 3v1M6.5 5H13q1.5 0 1.5 1.5V13q0 1.5-1.5 1.5H6.5Q5 14.5 5 13V6.5Q5 5 6.5 5ZM7.8 9.75h4',
    'arrow-left': 'M7 3 2 8l5 5M2 8h12',
    'arrow-right': 'M9 3l5 5-5 5M2 8h12',
    'caret-left': 'M10 3.5 5.5 8l4.5 4.5',
    'caret-right': 'M6 3.5 10.5 8 6 12.5',
    'caret-up': 'M3.5 10 8 5.5l4.5 4.5',
    'caret-down': 'M3.5 6 8 10.5 12.5 6',
    'x': cross,
    'check': 'M2 8.2 6 12l8-8',
    'plus': 'M2.5 8h11M8 2.5v11',
    'minus': 'M2.5 8h11',
    'dots-three': dots,
    'play': play,
    'pause': 'M5.5 3v10M10.5 3v10',
    'stop': 'M5 3h6q2 0 2 2v6q0 2-2 2H5q-2 0-2-2V5q0-2 2-2Z',
    'bell': 'M3.6 6a4.4 4.4 0 1 1 8.8 0q0 3 1.4 4.4.9 1.2-.8 1.2H3q-1.7 0-.8-1.2Q3.6 9 3.6 6ZM6.5 14q1.5 1.3 3 0',
    'info': circle(8, 8, 6.5) + 'M8 7.3v4M8 4.6v.15',
    'x-circle': circle(8, 8, 6.5) + 'M5.8 5.8 10.2 10.2M10.2 5.8 5.8 10.2',
    'warning': 'M6.8 2.7q1.2-2.2 2.4 0l5.3 9.3q1 1.8-1.2 1.8H2.7Q.5 13.8 1.5 12ZM8 6v3M8 11.3v.1',
}


# SwiftDark shapes use the same 16 px grid as the workbench.
MARKS = {
    'regex': 'M3 12h.2M10 2v8M6.5 4l7 4m0-4-7 4',
    'whole-word': 'M2 11v2h12v-2M5 9l2-6h2l2 6M6 7h4',
    'variable': 'M4 2Q0 8 4 14M12 2q4 6 0 12M6 6l4 4M10 6l-4 4',
}
BADGES = {
    'arrow': 'M9 14l5-5m-4 0h4v4', 'up': 'M12 15V9m-3 3 3-3 3 3',
    'down': 'M12 9v6m-3-3 3 3 3-3', 'minus': 'M9 12h6',
    'check': 'M9 12l2 2 4-5', 'cross': 'M9.6 9.6l4.8 4.8m0-4.8-4.8 4.8',
    'plus': 'M9 12h6M12 9v6', 'slash': 'M9.5 14.5l5-5',
    'warning': 'M12 9v3m0 2.6v.1', 'sleep': 'M10 9h4l-4 5h4',
    'clock': circle(12, 12, 3) + 'M12 10.5V12l1 1',
    'chat': 'M9 10h6v4h-4l-2 1Z', 'lock': 'M9.5 11h5v4h-5ZM11 11V9q1-2 2 0v2',
    'bug': circle(12, 12, 2.4) + 'M12 10v4M9 9l1 1m3.8 0L15 9M9 12H8m7 0h.3M9 15l1-1m4 0 1 1',
}


def shape(svg, stroke=0, scale=64):
    path = pathops.Path()
    parse_path(svg, path.getPen())
    path = path.transform(scale, 0, 0, -scale, 0, 896)
    if stroke:
        path.stroke(stroke, pathops.LineCap.ROUND_CAP, pathops.LineJoin.ROUND_JOIN, 4)
        path.convertConicsToQuads(.25)
    path.simplify(clockwise=True)
    return path


def combine(a, b, subtract=False):
    operation = pathops.PathOp.DIFFERENCE if subtract else pathops.PathOp.UNION
    return pathops.op(a, b, operation, clockwise=True)


def panel(name, filled):
    edge = shape(frame, 106 if filled else 80)
    if name.endswith('-off'):
        return combine(edge, shape({'panel-left-off': 'M6 3v2m0 3v.1m0 3v2',
                                    'panel-right-off': 'M10 3v2m0 3v.1m0 3v2',
                                    'panel-bottom-off': 'M2 9h3m3 0h.1m3 0h3'}[name], 62))
    if not filled:
        divider = {'panel-left': 'M6 3v10', 'panel-right': 'M10 3v10', 'panel-bottom': 'M2 9h12'}
        return combine(edge, shape(divider[name], 84))
    bar = {'panel-left': 'M4 4v8', 'panel-right': 'M12 4v8', 'panel-bottom': 'M3.5 11.5h9'}[name]
    return combine(edge, shape(bar, 292))


def bot(filled):
    body = 'M5 4h6q3 0 3 3v4q0 3-3 3H5q-3 0-3-3V7q0-3 3-3Z'
    shell = shape(body, 0 if filled else 88)
    antenna = shape('M8 4V1.5M7.6 1.5h.8M1 8v2M15 8v2', 98)
    face = shape('M5.5 7.7v1M10.5 7.7v1M6.5 11q1.5 1 3 0', 96 if filled else 82)
    return combine(combine(shell, antenna), face, subtract=filled)


def artwork(assets, name, filled):
    # Explicit weights preserve state markers such as empty and full stars.
    key, _, variant = name.partition('/')
    if key == 'blank':
        return pathops.Path()  # Host spacer
    if key.startswith('panel-'):
        return panel(key, filled)
    if key == 'robot':
        return bot(filled)
    if key in MARKS:
        return shape(MARKS[key], 112 if filled else 82)
    if key in ('small-disc', 'small-ring'):
        return shape(circle(8, 8, 3.7), 0 if key == 'small-disc' else 80)
    if key == 'git-branch' and filled:
        return combine(
            shape('M4 3V13M4 11Q4 8 8 8T12 4', 120),
            shape(circle(4, 3, 2.45) + circle(4, 13, 2.45) + circle(12, 4, 2.45)))
    if key == 'squares-four' and filled:
        return shape(OUTLINE[key])
    use_stroke = not filled or key in ('x', 'plus', 'minus', 'check', 'dots-three')
    if use_stroke and key in OUTLINE and variant not in ('fill', 'regular'):
        path = shape(OUTLINE[key], 122 if filled else 88)
    else:
        weight = 'fill' if filled else 'regular'
        if variant in ('regular', 'fill', 'rotate-fill'):
            weight = variant.split('-')[-1]
        suffix = '' if weight == 'regular' else '-' + weight
        svg = ET.parse(assets / weight / f'{key}{suffix}.svg').getroot()
        assert all(el.tag.endswith('}path') for el in svg) and svg.get('viewBox') == '0 0 256 256', key
        path = shape(' '.join(el.attrib['d'] for el in svg), scale=4)
    if variant == 'mirror':
        return path.transform(-1, 0, 0, 1, 1024, 0)
    if variant.startswith('rotate'):
        return path.transform(0, -1, 1, 0, 128, 896)
    if variant == 'small':
        return path.transform(.76, 0, 0, .76, 123, 92)
    return path


def glyph(assets, spec, filled):
    name, _, badge = spec.partition('+')
    path = artwork(assets, name, filled)
    if badge:
        if name == 'robot':
            path = path.transform(.77, 0, 0, .77, 0, 196)
        if badge == 'dot':
            mark, clear = shape(circle(12.6, 3.4, 2.6)), shape(circle(12.6, 3.4, 3.65))
        else:
            clear = shape(circle(12, 12, 4.4))
            if badge == 'spark':
                mark = shape('M12 8Q12.5 11.5 16 12Q12.5 12.5 12 16Q11.5 12.5 8 12Q11.5 11.5 12 8Z')
            else:
                mark = shape(BADGES[badge], 80 if badge in ('clock', 'bug', 'lock', 'chat') else 108)
        path = combine(combine(path, clear, subtract=True), mark)
    # The horizontal activity bar has only 16 px. Fit its main symbols to
    # 15 px in both fonts, retaining a half-pixel inset and a fixed advance.
    if spec in {'files', 'file', 'magnifying-glass', 'git-branch', 'play+bug',
                'devices', 'squares-four', 'user-circle', 'gear-six', 'flask',
                'terminal-window', 'folder', 'folder-open', 'file-plus', 'folder-plus'}:
        if path.bounds is not None:
            left, bottom, right, top = path.bounds
            extent = max(right - left, top - bottom)
            if extent > 0:
                scale = max(1, 960 / extent)
                path = path.transform(scale, 0, 0, scale, 512 - scale * (left + right) / 2,
                                      384 - scale * (top + bottom) / 2)
    # Keep curves inside the em square after quadratic conversion.
    if path.bounds is not None:
        left, bottom, right, top = path.bounds
        if left < 4 or bottom < -124 or right > 1020 or top > 892:
            path = path.transform(.97, 0, 0, .97, 15, 12)
    pen = TTGlyphPen(None)
    path.draw(Cu2QuPen(pen, max_err=.5))
    return pen.glyph()


def build(assets, mapping, filled):
    suffix = '-filled' if filled else ''
    family = 'SwiftDarkFilled' if filled else 'SwiftDark'
    font_id = 'swiftdark' + suffix
    manifest = {'fonts': [{'id': font_id, 'weight': 'normal', 'style': 'normal',
                           'src': [{'path': f'./{font_id}.woff', 'format': 'woff'}]}],
                'iconDefinitions': {}}
    glyphs = {'.notdef': TTGlyphPen(None).glyph()}
    cmap = {}
    for code, (spec, ids) in enumerate(mapping.items(), 0xE001):
        name = f'uni{code:04X}'
        glyphs[name] = glyph(assets, spec, filled)
        cmap[code] = name
        for alias in ids:
            if alias in manifest['iconDefinitions']:
                raise ValueError(f'Duplicate product icon {alias}')
            manifest['iconDefinitions'][alias] = {'fontCharacter': f'\\{code:04X}'}

    font = FontBuilder(1024, isTTF=True)
    font.setupGlyphOrder(list(glyphs))
    font.setupCharacterMap(cmap)
    font.setupGlyf(glyphs)
    font.setupHorizontalMetrics({key: (1024, getattr(g, 'xMin', 0)) for key, g in glyphs.items()})
    font.setupHorizontalHeader(ascent=896, descent=-128)
    font.setupNameTable({'familyName': family, 'styleName': 'Regular',
                         'fullName': family + ' Regular', 'psName': family + '-Regular'})
    font.setupOS2(sTypoAscender=896, sTypoDescender=-128, usWinAscent=896, usWinDescent=128)
    font.setupPost()
    font.font.recalcTimestamp = False
    font.font['head'].created = font.font['head'].modified = 3800000000
    font.font.flavor = 'woff'
    font.save(ROOT / f'{font_id}.woff')
    (ROOT / f'swiftdark-product-icons{suffix}.json').write_text(json.dumps(manifest, indent=2) + '\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('phosphor', type=Path, help='Path to @phosphor-icons/core 2.1.1')
    args = parser.parse_args()
    if json.loads((args.phosphor / 'package.json').read_text())['version'] != '2.1.1':
        parser.error('Expected @phosphor-icons/core 2.1.1')
    mapping = json.loads((ROOT / 'scripts/product-icons.json').read_text())
    for filled in (False, True):
        build(args.phosphor / 'assets', mapping, filled)
