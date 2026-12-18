# Monarch themes

Monarch JSON imports based on the seventeen Alfred themes in the repository root, plus an Ink–Tide gradient variant. The structure follows the supplied Monarch Light, Catppuccin, Gruvbox and Phoenix exports.

| Theme | Appearance | Background |
| --- | --- | --- |
| [z-blueprint](z-blueprint.json) | Dark | Solid |
| [z-butter](z-butter.json) | Light | Solid |
| [z-cherry](z-cherry.json) | Dark | Solid |
| [z-clay](z-clay.json) | Dark | Solid |
| [z-cobalt](z-cobalt.json) | Dark | Solid |
| [z-editorial](z-editorial.json) | Light | Solid |
| [z-frosted](z-frosted.json) | Dark | Translucent |
| [z-ink](z-ink.json) | Dark | Solid |
| [z-ink-tide-gradient](z-ink-tide-gradient.json) | Dark | Gradient |
| [z-matcha](z-matcha.json) | Light | Solid |
| [z-mono](z-mono.json) | Dark | Solid |
| [z-orchid](z-orchid.json) | Dark | Solid |
| [z-paper](z-paper.json) | Light | Solid |
| [z-plum](z-plum.json) | Dark | Solid |
| [z-porcelain](z-porcelain.json) | Light | Solid |
| [z-signal](z-signal.json) | Dark | Solid |
| [z-terminal](z-terminal.json) | Dark | Solid |
| [z-tide](z-tide.json) | Dark | Solid |

## Import and fonts

Download a JSON file and import it through Monarch's theme settings. Every theme except Terminal sets Monarch's `font` to **Comic Sans MS**. Terminal sets `font` to **Menlo**. These fonts must be available on your Mac; the font files are not bundled. The Alfred themes continue to use their original fonts.

The supplied format exposes one `font` setting. Comic Sans MS was checked in Monarch 0.9.72's live search field, result titles, subtitles, detail pane and action bar using Butter. Typed search text aligns with the caret. Monarch still draws the empty-field placeholder too high, so `showPrompt` is disabled: an idle launcher shows the search icon and caret, and typing works normally. You can enable Prompt in the theme editor if you prefer the placeholder despite its alignment.

The Ink–Tide gradient was also checked with Comic Sans MS, and Terminal was checked with Menlo in the live search field, result rows and action bar. These checks used the saved JSON files and a fresh Monarch launch. Other palettes and Frosted's native compositing still need individual visual checks.

## Mapping and limitations

Window color, opacity and corner radius come from Alfred's window settings. Text and secondary text come from result titles and subtitles. Placeholder color retains the subtitle color for users who enable Prompt; the caret and accent use the selection hue. Two-line rows preserve the title/subtitle layout shown by the Gruvbox sample. Search icons and the action bar stay enabled. Separators retain Alfred's transparent color.

The samples expose no selected-text color. Solid themes therefore retain their selection hue with the highest alpha that keeps primary and secondary text at a contrast ratio of at least 4.5:1 against the composited highlight. This can make highlights subtler than their Alfred counterparts. Accent colors retain the original full-strength hue.

`z-ink-tide-gradient` blends Ink's background into Tide's background and uses their accent hues for a gradient selection. It follows Phoenix's `gradient`, `backgroundEnd` and `highlightEnd` fields. Selection alpha is checked at 21 points across the gradient.

Frosted retains its approximately 5% background tint and translucent text and selection colors. Its contrast depends on the material behind it and is excluded from solid-background contrast checks. The supplied format has no equivalent of Alfred's native blur mode, so the same frosted appearance cannot be guaranteed. Alfred's width, individual font sizes, row padding, shortcut colors and selected-text overrides also have no fields in these samples.

## Regenerate and verify

From the repository root, run:

```sh
python3 monarch_theme/generate.py
python3 monarch_theme/generate.py --check
```

The generator reads the root `.alfredappearance` files. Check mode verifies the exact export set and content, including computed highlight contrast. It does not launch Monarch or verify native rendering.
