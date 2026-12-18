# z-alfred-theme

Seventeen Alfred 6 themes with a 546-point window. Sixteen use ComicShannsMono Nerd Font Mono, and Terminal uses Menlo. Open the [preview gallery](preview.html) in a browser to compare all seventeen themes. The gallery uses synthetic commands and approximates native Alfred rendering.

Twenty-nine Monarch themes are available in [`monarch_theme`](monarch_theme/README.md): all seventeen Alfred palettes, an Ink–Tide gradient variant and eleven original gradient palettes, using Comic Sans MS with Menlo for Terminal.

| Theme | Palette | Character |
| --- | --- | --- |
| [z-ink](z-ink.alfredappearance) | Midnight, ice, electric lime | Compact and energetic |
| [z-clay](z-clay.alfredappearance) | Espresso, cream, persimmon | Warm with generous spacing |
| [z-orchid](z-orchid.alfredappearance) | Aubergine, lavender, peach | Soft purple with peach shortcut hints |
| [z-paper](z-paper.alfredappearance) | Ivory, ink, cobalt | Light with small corners |
| [z-tide](z-tide.alfredappearance) | Deep teal, pearl, seafoam | Rounded and spacious |
| [z-cherry](z-cherry.alfredappearance) | Black cherry, cream, rose | Rich burgundy with rose selection |
| [z-signal](z-signal.alfredappearance) | Graphite, white, tangerine | Dense rows and small corners |
| [z-matcha](z-matcha.alfredappearance) | Pale sage, forest, moss | Soft light green |
| [z-cobalt](z-cobalt.alfredappearance) | Royal blue, ice, sky | Saturated blue with pale selection |
| [z-butter](z-butter.alfredappearance) | Buttercream, cocoa, blue | Warm light surface and blue selection |
| [z-terminal](z-terminal.alfredappearance) | Near-black, phosphor green | Menlo typography, tight rows and square corners |
| [z-blueprint](z-blueprint.alfredappearance) | Drafting blue, ivory, cyan | Small corners and precise spacing |
| [z-porcelain](z-porcelain.alfredappearance) | Chalk white, slate, jade | Light with soft rounded corners |
| [z-editorial](z-editorial.alfredappearance) | Newsprint, charcoal, oxblood | Large ComicShannsMono search field |
| [z-plum](z-plum.alfredappearance) | Dusty purple, parchment, chartreuse | Broad rounded rows and generous spacing |
| [z-mono](z-mono.alfredappearance) | Graphite, silver, white | Restrained grayscale hierarchy |
| [z-frosted](z-frosted.alfredappearance) | Translucent charcoal, white | Rounded with native background blur |

## Theme previews

Browser-rendered mockups using the gallery palettes, fonts and spacing. Alfred renders its own icons and layout. Each image links to the installable theme.

### z-terminal

Phosphor green on near-black, with Menlo throughout and compact square rows.

[![z-terminal theme preview](assets/previews/z-terminal.png)](z-terminal.alfredappearance)

### z-blueprint

Drafting blue, ivory text and cyan selection with precise spacing.

[![z-blueprint theme preview](assets/previews/z-blueprint.png)](z-blueprint.alfredappearance)

### z-porcelain

Chalk white and slate with deep jade selection and soft corners.

[![z-porcelain theme preview](assets/previews/z-porcelain.png)](z-porcelain.alfredappearance)

### z-editorial

Warm newsprint and oxblood selection with a larger ComicShannsMono search field.

[![z-editorial theme preview](assets/previews/z-editorial.png)](z-editorial.alfredappearance)

### z-plum

Dusty purple, parchment text and chartreuse selection with broad rounded rows.

[![z-plum theme preview](assets/previews/z-plum.png)](z-plum.alfredappearance)

### z-mono

Graphite, silver and white with restrained grayscale hierarchy.

[![z-mono theme preview](assets/previews/z-mono.png)](z-mono.alfredappearance)

### z-ink

Midnight blue, ice text and electric-lime selection.

[![z-ink theme preview](assets/previews/z-ink.png)](z-ink.alfredappearance)

### z-clay

Espresso and cream with warm persimmon selection.

[![z-clay theme preview](assets/previews/z-clay.png)](z-clay.alfredappearance)

### z-orchid

Aubergine and lavender with peach shortcut hints.

[![z-orchid theme preview](assets/previews/z-orchid.png)](z-orchid.alfredappearance)

### z-paper

Warm ivory and ink with cobalt selection and small corners.

[![z-paper theme preview](assets/previews/z-paper.png)](z-paper.alfredappearance)

### z-tide

Deep teal and pearl with seafoam selection and generous spacing.

[![z-tide theme preview](assets/previews/z-tide.png)](z-tide.alfredappearance)

### z-cherry

Black cherry and cream with rose selection.

[![z-cherry theme preview](assets/previews/z-cherry.png)](z-cherry.alfredappearance)

### z-signal

Graphite and white with tangerine selection and compact rows.

[![z-signal theme preview](assets/previews/z-signal.png)](z-signal.alfredappearance)

### z-matcha

Pale sage and forest green with moss selection.

[![z-matcha theme preview](assets/previews/z-matcha.png)](z-matcha.alfredappearance)

### z-cobalt

Royal blue and ice with pale sky-blue selection.

[![z-cobalt theme preview](assets/previews/z-cobalt.png)](z-cobalt.alfredappearance)

### z-butter

Buttercream and cocoa with blue selection.

[![z-butter theme preview](assets/previews/z-butter.png)](z-butter.alfredappearance)

### z-frosted

Translucent charcoal with native blur. This mockup uses an illustrative backdrop. Actual frost follows macOS compositing.

[![z-frosted theme preview](assets/previews/z-frosted.png)](z-frosted.alfredappearance)

## Install

Requires macOS and Alfred 6 with the Powerpack. Double-click a `.alfredappearance` file to import it and open its preview in Alfred Preferences. Alfred may select it immediately. Select any imported theme in Appearance to switch between them.

The sixteen colour themes use opaque surfaces, with individual corner radii, row spacing, selection colours and shortcut accents. Primary, secondary, shortcut and selected text were checked against their solid backgrounds at a minimum contrast ratio of 4.5 to 1. These checks cover colour pairs. Live native rendering and workflow sheets still need visual checks.

Install **ComicShannsMono Nerd Font Mono** before importing these themes. All themes except Terminal use that family for search text, result titles, subtitles and shortcut hints. Terminal uses Menlo throughout. ComicShannsMono is a separately installed font. The font files are not bundled in this repository. If the family is missing, Alfred may substitute another font. The gallery approximates native layout and font metrics. The six new themes passed file-format and colour-contrast validation, while native import and rendering remain unverified.

## z-frosted

The theme uses a 546-point window, a 28-point corner radius, ComicShannsMono typography and a 5% charcoal tint over Alfred's native dark visual effect. The lighter tint follows the requested less-frosted revision. The search field has a transparent background so it shares the window material. Results use a pale translucent highlight and bright text. The shape follows the supplied rounded-bar reference.

In Appearance's theme editor, check the blur control in the upper left. Use the dark appearance and the native visual effect option available in your Alfred version. The exported theme includes `visualEffectMode: 2`, `blurMode: 0` and `appearanceMode: 0`, matching the bundled Alfred 6.0.6 **macOS Dark** theme. `window.blur: 0` is also present in that native-effect theme. Keep these mode fields together when editing.

macOS composites the frost at runtime. Its strength depends on the desktop behind Alfred, the macOS version and Accessibility → Display → Reduce transparency. With Reduce transparency enabled, the surface may appear solid. Check bright and busy backgrounds before settling on an opacity.

## Windows and sheets

Alfred's main search and Script Filter results use this theme directly. Embedded Alfred UI workflows can use theme selection colours through `alfredSelectedResultBackgroundColor` and `alfredSelectedResultTextColor`.

Alfred UI exposes `window.blur` (enabled by default) and an appearance setting for its windows. Workflow backgrounds can cover the material. A clear native container uses `background: null`. External Alfred UI windows have their own window configuration.

The documented sheet action exposes `id`, `close`, `closeonescape` and `root`. Alfred controls the sheet's underlying material. A theme file cannot assign a separate sheet blur, opacity or Liquid Glass refraction effect. Native sheets retain their system material, while their content should use transparent containers to expose it. A workflow that paints an opaque content background requires a source change in that workflow to expose the material.

This theme's native frost provides the available glass effect. Its blur strength is controlled by Alfred's material. The original 15% tint was visually checked in Alfred 6.0.6's Appearance preview. The revised 5% tint and live sheet appearance still need visual verification.

## Editing and validation

The `.alfredappearance` file is the editable theme source. Colours use `#RRGGBBAA`. Increase the final two digits of `window.color` for a darker tint. Adjust `result.backgroundSelected` to change the selection highlight.

The format and mode values were checked against Alfred 6.0.6's bundled **macOS Dark**, **macOS Light** and **Frosty Teal** themes and installed exported themes. The colours, dimensions and typography are original choices for z-frosted. Native import was verified on 10 December 2026. Opening the file imported and selected the theme immediately on that installation.

## References and credits

Alfred's documentation describes editing transparency, native blur, fonts and importing theme files. Its changelog records the Alfred 6 separation of window appearance and visual-effect mode. These references were checked on 10 December 2026.

- [Appearance and theming](https://www.alfredapp.com/help/appearance/)
- [Alfred changelog](https://www.alfredapp.com/changelog/)
- [Alfred UI window settings](https://www.alfredapp.com/help/alfredui/window/)
- [Alfred UI sheet action](https://www.alfredapp.com/help/alfredui/actions/json/sheet/)

Design by izsk, with AI assistance. Distributed under the repository's [MIT license](LICENSE).
