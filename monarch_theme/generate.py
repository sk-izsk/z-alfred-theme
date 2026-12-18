"""Generate Monarch imports from the repository's Alfred themes.

Run with --check to verify committed exports without changing files.
"""

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = Path(__file__).resolve().parent


def rgb(color):
    return tuple(int(color[i:i + 2], 16) for i in (1, 3, 5))


def mix(front, back, alpha):
    return tuple(a * alpha + b * (1 - alpha) for a, b in zip(front, back))


def luminance(color):
    channels = [v / 255 for v in color]
    linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4
              for v in channels]
    return sum(v * w for v, w in zip(linear, (0.2126, 0.7152, 0.0722)))


def contrast(first, second):
    a, b = sorted((luminance(first), luminance(second)))
    return (b + 0.05) / (a + 0.05)


def compact(color):
    return color[:7] if color.endswith('FF') else color


def readable_highlights(theme):
    """Use the strongest selection alpha readable with Monarch's shared text colors."""
    backgrounds = (rgb(theme['background']), rgb(theme['backgroundEnd'] or theme['background']))
    highlights = (rgb(theme['highlight']), rgb(theme['highlightEnd'] or theme['highlight']))
    texts = (rgb(theme['text']), rgb(theme['secondaryText']))
    for alpha in range(255, -1, -1):
        pairs = [(mix(highlights[1], highlights[0], step / 20),
                  mix(backgrounds[1], backgrounds[0], step / 20)) for step in range(21)]
        if all(contrast(text, mix(highlight, background, alpha / 255)) >= 4.5
               for highlight, background in pairs for text in texts):
            theme['highlight'] = theme['highlight'][:7] + (f'{alpha:02X}' if alpha < 255 else '')
            if theme['highlightEnd']:
                theme['highlightEnd'] = theme['highlightEnd'][:7] + (f'{alpha:02X}' if alpha < 255 else '')
            return
    raise ValueError(f"Unreadable base colors: {theme['id']}")


def convert(source):
    result, window = source['result'], source['window']
    accent = result['backgroundSelected'][:7]
    return {
        'accent': accent,
        'appearance': 'light' if source['visualEffectMode'] == 1 else 'dark',
        'background': window['color'][:7],
        'backgroundEnd': '',
        'backgroundOpacity': round(int(window['color'][7:9], 16) / 255, 6),
        'backgroundStyle': 'solid',
        'caret': accent,
        'cornerRadius': window['roundness'],
        'cursor': 'line',
        'cursorBlink': 'default',
        'cursorGlow': False,
        'font': 'Menlo' if source['name'] == 'z-terminal' else 'Comic Sans MS',
        'hidesActionBar': False,
        'highlight': compact(result['backgroundSelected']),
        'highlightEnd': '',
        'highlightStyle': 'solid',
        'icon': '',
        'iconTint': '',
        'id': source['name'],
        'match': '',
        'matchStyle': 'off',
        'name': source['name'],
        'placeholder': compact(result['subtext']['color']),
        'prompt': '',
        'rows': 'double',
        'secondaryText': compact(result['subtext']['color']),
        'separator': source['separator']['color'],
        # Monarch 0.9.72 draws its placeholder above the typed-text baseline.
        # Keep the idle field clean without shifting the actual search text.
        'showPrompt': False,
        'showsSearchIcon': True,
        'text': compact(result['text']['color']),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    themes = {}
    for path in sorted(ROOT.glob('*.alfredappearance')):
        theme = convert(json.loads(path.read_text())['alfredtheme'])
        if theme['backgroundOpacity'] == 1:
            readable_highlights(theme)
        themes[theme['id']] = theme

    gradient = dict(themes['z-ink'])
    gradient.update(id='z-ink-tide-gradient', name='z-ink-tide-gradient',
                    backgroundStyle='gradient', backgroundEnd=themes['z-tide']['background'],
                    highlightStyle='gradient', highlightEnd=themes['z-tide']['accent'])
    readable_highlights(gradient)
    themes[gradient['id']] = gradient

    expected = {OUTPUT / f'{name}.json' for name in themes}
    if args.check and set(OUTPUT.glob('*.json')) != expected:
        raise SystemExit('Missing or unexpected Monarch JSON files')
    for name, theme in themes.items():
        path = OUTPUT / f'{name}.json'
        serialized = json.dumps(theme, indent=2) + '\n'
        if args.check:
            if path.read_text() != serialized:
                raise SystemExit(f'Export differs from source: {path.name}')
        else:
            path.write_text(serialized)
    print(f'{"Verified" if args.check else "Generated"} {len(themes)} Monarch themes')


if __name__ == '__main__':
    main()
