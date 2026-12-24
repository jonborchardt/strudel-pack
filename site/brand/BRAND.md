# Brand

strudel-pack's visual identity, v1.0: a monochrome wave packed in a crate. The closed
rounded-square outline represents an organized collection of sound assets; the wave
represents the source audio. In the horizontal lockup, two vertical cuts divide the
wave into three pieces, representing bar-exact segmentation of song stems into loops,
hits and phrases. The wordmark is geometric and monospace-inspired, with a slightly
heavier emphasis on "pack".

The identity should feel like a well-labeled crate of parts: exact, orderly and
practical. It reflects a searchable sound catalog for Strudel, not a music shop
or a performance tool. The wave geometry is shared with strudel-bench.

## Assets

The following two approved SVGs are the canonical assets. They live with this guide
in `site/brand/`, and the paths below are relative to it. `packer serve` serves the
repository root, so the site's pages reach them as `brand/...`, the same way they
reach `site.css`. Reference these assets from documentation and any application
surface rather than redrawing or approximating them.

| Asset | Use | ViewBox | Recommended minimum width |
| --- | --- | --- | --- |
| [Horizontal](strudel-pack-logo.svg) | README, documentation, headers and navigation | 0 0 480 120 | 192 px |
| [Favicon / mark](strudel-pack-favicon.svg) | Browser tab, compact placements and project icon | 0 0 32 32 | 16 px |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="strudel-pack-logo-white.svg">
  <img src="strudel-pack-logo-black.svg" alt="strudel-pack" width="288">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="strudel-pack-favicon-white.svg">
  <img src="strudel-pack-favicon-black.svg" alt="strudel-pack mark" width="64">
</picture>

The favicon uses the uncut wave because the segmentation would be too fine at
small sizes. It is also the standalone mark at larger sizes. Do not make a separate
filled-square, stacked or app-tile lockup without a deliberate identity revision.

Beside the masters are four generated deployment copies, for the places a
`currentColor` SVG would render black whatever the theme (a browser tab, an image
on GitHub): `strudel-pack-logo-black.svg`, `strudel-pack-logo-white.svg`,
`strudel-pack-favicon-black.svg` and `strudel-pack-favicon-white.svg`. Each is its
master with `currentColor` replaced by `#000000` or `#FFFFFF` and nothing else.
Never edit them by hand. After a master changes, regenerate them from the
repository root; `tests/test_brand.py` fails while a copy differs from its master:

```
python site/brand/make_copies.py
```

## Rules

- Color: black `#000000` on light surfaces, white `#FFFFFF` on dark. The identity
  is strictly monochrome and transparent. No gradients, shadows, fills within the
  crate, gray, opacity, filters, or decorative effects. This covers the identity,
  not the text and controls of the page it sits on.
- The master SVGs use `currentColor`. For inline use, set the surrounding text
  color to the correct black or white. For an external image or favicon, do not
  assume the surrounding CSS color carries into the SVG; use a tinted CSS mask
  where supported or generate black and white deployment copies from the master
  by substituting only the color token. Never modify the master geometry.
- Clear space: leave at least one quarter of the crate's outer width on every
  side of the complete lockup or standalone mark, including intrinsic SVG padding.
- Preserve aspect ratios. Use the mark alone when the horizontal lockup would be
  smaller than 192 px. Never render the mark below 16 px.
- The crate is a closed rounded-square outline, never a filled square. The wave
  uses round caps and the same visual stroke weight as the crate. The full logo
  has exactly two vertical gaps; the favicon has none.
- The wordmark is vector geometry, not live text. Keep the name lowercase and
  retain the hyphen: `strudel-pack`. Do not substitute a typeface for the logo.
- The accessible name of the logo or a logo-only link is `strudel-pack`. Decorative
  instances adjacent to an equivalent text label use empty alternative text.
- Supporting documentation and UI text may use a neutral, system sans-serif;
  use a system monospace for paths, sample identifiers, bar counts and other
  technical metadata. Do not add a font dependency just for the brand.
- Avoid pastry spirals, musical notes, shopping carts, bags, cardboard flaps,
  zip icons and other unrelated visual metaphors.

## Integration

- Use the horizontal lockup in the README, catalog header and documentation
  wherever there is enough space. Use the standalone mark in tight navigation
  and as the browser favicon if a browser interface is provided.
- Keep one source of truth for the logo geometry. If an application has a theme
  system, centralize logo size and color there and let the current theme determine
  the appropriate contrast. Do not create per-component redraws or overrides.
- For standalone documentation and browser tabs, provide light and dark
  rendering based on `prefers-color-scheme` where supported, with an appropriate
  default. For a themed application, follow its active theme rather than the OS
  alone.
- If copies are deployed at immutable, long-lived cache URLs, give revised
  assets new filenames when the brand changes.

The minimum dimensions and clear-space rule are recommended v1.0 usage standards.

## What is implemented

- Site header (`site/index.html`, `site/play.html`): the horizontal lockup, 240 px
  wide, above the navigation, as a `div` with `role="img"` and the accessible name
  `strudel-pack`. It is the master `strudel-pack-logo.svg` used as a CSS mask over a
  white background, so no geometry is copied into the pages. The site has one theme,
  dark (`color-scheme: dark` in `site/site.css`), so the header logo is always white
  and does not follow the OS. Its size, margin and normal colour are set in the `.logo`
  rule of `site/site.css`; the 6 px margin plus the SVG's own padding gives the clear
  space above, below and to the right. The left margin is -6.75 px, which cancels the
  SVG's left padding so the crate sits on the edge the navigation and heading hang
  on; the page's 20 px padding is the clear space on that side. In forced colors
  (Windows High Contrast) the rule after it overrides the colour with the system text
  colour, `CanvasText`, because the browser would otherwise paint it the page's own.
  Neither header is tight, so the mark is not used in the navigation.
- Browser tab: both pages link `strudel-pack-favicon-black.svg` as the default icon
  and `strudel-pack-favicon-white.svg` under `media="(prefers-color-scheme: dark)"`.
  Chromium and Firefox follow the OS theme; Safari ignores `media` on an icon link
  and shows the black one. There is no PNG or ICO fallback.
- `README.md` and this guide: `<picture>` elements with the black copy as the image
  and the white copy as the `prefers-color-scheme: dark` source, which GitHub maps to
  its own theme. The README lockup is 288 px wide with empty alternative text,
  because the `strudel-pack` heading is directly below it.
- A mask needs HTTP: opened from `file://` the header logo does not draw. The site
  is only used through `packer serve`, which sends `Cache-Control: no-cache`, so the
  filenames are not versioned.
