# z-alfred-theme

Eleven Alfred 6 themes with system fonts and a 780-point window. Open the [preview gallery](preview.html) in a browser to compare the ten colour themes. The gallery uses synthetic commands and approximates native Alfred rendering.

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
| [z-frosted](z-frosted.alfredappearance) | Translucent charcoal, white | Rounded with native background blur |

## Install

Requires macOS and Alfred 6 with the Powerpack. Double-click a `.alfredappearance` file to import it and open its preview in Alfred Preferences. Alfred may select it immediately. Select any imported theme in Appearance to switch between them.

The ten colour themes use opaque surfaces, with individual corner radii, row spacing, selection colours and shortcut accents. Primary, secondary, shortcut and selected text were checked against their solid backgrounds at a minimum contrast ratio of 4.5 to 1. These checks cover colour pairs. Live native rendering and workflow sheets still need visual checks.

## z-frosted

The theme uses a 780-point window, a 28-point corner radius, system fonts and a 5% charcoal tint over Alfred's native dark visual effect. The lighter tint follows the requested less-frosted revision. The search field has a transparent background so it shares the window material. Results use a pale translucent highlight and bright text. The shape follows the supplied rounded-bar reference.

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
