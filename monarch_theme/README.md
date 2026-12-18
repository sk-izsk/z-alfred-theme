# Monarch themes

Twenty-nine Monarch JSON imports: seventeen based on the Alfred themes in the repository root, an Ink–Tide gradient variant and eleven original gradient palettes from the concept previews. The structure follows the supplied Monarch Light, Catppuccin, Gruvbox and Phoenix exports.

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

## Original gradients

All themes use a `z-` prefix in Monarch, and gradient theme names end with `-gradient` so they are easy to identify. These gradients use the background endpoints, primary text and accents from the two concept sheets. Each has a rounded 24-point window, Comic Sans MS, detailed rows and a translucent accent-colored selection. Secondary text and selection opacity are chosen for readability; native Monarch layout may differ from the illustrated mockups.

| Theme | Appearance | Background gradient |
| --- | --- | --- |
| [z-midnight-orchid-gradient](z-midnight-orchid.json) | Dark | `#111827` → `#352040` |
| [z-deep-ocean-gradient](z-deep-ocean.json) | Dark | `#0B1628` → `#123D42` |
| [z-cherry-espresso-gradient](z-cherry-espresso.json) | Dark | `#241B20` → `#482334` |
| [z-northern-lights-gradient](z-northern-lights.json) | Dark | `#171B38` → `#163A35` |
| [z-peach-cloud-gradient](z-peach-cloud.json) | Light | `#FAE8DA` → `#E8E2F2` |
| [z-amber-smoke-gradient](z-amber-smoke.json) | Dark | `#1C2027` → `#4A3527` |
| [z-arctic-dawn-gradient](z-arctic-dawn.json) | Light | `#DDECF5` → `#EAE3F6` |
| [z-velvet-rose-gradient](z-velvet-rose.json) | Dark | `#201827` → `#513344` |
| [z-jade-mist-gradient](z-jade-mist.json) | Light | `#DFEEE5` → `#F4EBD8` |
| [z-solar-dusk-gradient](z-solar-dusk.json) | Dark | `#26203F` → `#593329` |
| [z-moonstone-gradient](z-moonstone.json) | Dark | `#252D3B` → `#454054` |

## Import and fonts

Download a JSON file and import it through Monarch's theme settings. Every theme except Terminal sets Monarch's `font` to **Comic Sans MS**. Terminal sets `font` to **Menlo**. These fonts must be available on your Mac; the font files are not bundled. The Alfred themes continue to use their original fonts.

The supplied format exposes one `font` setting. Comic Sans MS was checked in Monarch 0.9.72's live search field, result titles, subtitles, detail pane and action bar using Butter. Typed search text aligns with the caret. Monarch still draws the empty-field placeholder too high, so `showPrompt` is disabled: an idle launcher shows the search icon and caret, and typing works normally. You can enable Prompt in the theme editor if you prefer the placeholder despite its alignment.

The Ink–Tide, Midnight Orchid and Peach Cloud gradients were also checked with Comic Sans MS, and Terminal was checked with Menlo in the live search field, result rows and action bar. These checks used the saved JSON files and a fresh Monarch launch. All 29 themes were imported and checked against the repository exports. Other palettes and Frosted's native compositing still need individual visual checks.

## Mapping and limitations

Window color, opacity and corner radius come from Alfred's window settings. Text and secondary text come from result titles and subtitles. Placeholder color retains the subtitle color for users who enable Prompt; the caret and accent use the selection hue. Two-line rows preserve the title/subtitle layout shown by the Gruvbox sample. Search icons and the action bar stay enabled. Separators retain Alfred's transparent color.

The samples expose no selected-text color. Opaque themes therefore retain their selection hue with the highest alpha that keeps primary and secondary text at a contrast ratio of at least 4.5:1 against the composited highlight. This can make highlights subtler than their Alfred counterparts. Accent colors retain the original full-strength hue. All gradient backgrounds are checked at 21 points, including both endpoints.

`z-ink-tide-gradient` blends Ink's background into Tide's background and uses their accent hues for a gradient selection. It follows Phoenix's `gradient`, `backgroundEnd` and `highlightEnd` fields. Selection alpha is checked at 21 points across the gradient.

Frosted retains its approximately 5% background tint and translucent text and selection colors. Its contrast depends on the material behind it and is excluded from solid-background contrast checks. The supplied format has no equivalent of Alfred's native blur mode, so the same frosted appearance cannot be guaranteed. Alfred's width, individual font sizes, row padding, shortcut colors and selected-text overrides also have no fields in these samples.

## Regenerate and verify

From the repository root, run:

```sh
python3 monarch_theme/generate.py
python3 monarch_theme/generate.py --check
```

The generator reads the root `.alfredappearance` files and its `GRADIENT_PALETTES` definitions. Check mode verifies the exact set of 29 exports and their content, including computed highlight contrast. It does not launch Monarch or verify native rendering.
