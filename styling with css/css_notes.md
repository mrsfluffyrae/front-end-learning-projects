# CSS notes

## Structure

| File | Role |
|------|------|
| `site/css/main.css` | Entry stylesheet. Imports `theme.css`, then `layout.css`. |
| `site/css/theme.css` | Custom properties in `:root`, dark overrides, and base typography (element selectors only). |
| `site/css/layout.css` | Layout and components. Single-class selectors only. |

The page links only `css/main.css`. Because `theme.css` is imported first, anything in `layout.css` wins when two rules have equal specificity.

## Tokens

- Colours: `--color-bg`, `--color-surface`, `--color-hover`, `--color-text`, `--color-text-muted`, `--color-link`, `--color-accent`, `--color-accent-contrast`, `--color-border`, `--color-focus`.
- Spacing: `--space-1` to `--space-6` (0.25rem to 3rem).
- Type: `--font-size-sm` to `--font-size-3xl` (1.25 scale, the largest uses `clamp()`), `--font-body`, `--font-heading`, two line heights.
- Other: `--radius`, `--measure` (65ch), `--page-width`.

No colour, spacing or font size is hard-coded in `layout.css`. Re-theming the site means editing `:root` only.

## How the cascade resolves two conflicts

### 1. Specificity: `a` against `.nav__link`

Both rules match every nav link and both set `color`:

- `a { color: var(--color-link); }` in `theme.css`, specificity (0,0,1).
- `.nav__link { color: var(--color-text); }` in `layout.css`, specificity (0,1,0).

The cascade compares specificity before source order. A class outranks an element selector, so the nav links use the text colour. This result would be the same if the files were imported in the opposite order. Nothing needs `!important`, and the base link rule stays in force for every link that has no component class.

### 2. Source order: `.list` against `.list--nested`

A nested list has `class="list list--nested"`, so both rules match it and both set `margin`:

- `.list { margin: 0 0 var(--space-3); }`
- `.list--nested { margin: var(--space-1) 0 0; }`

Both are (0,1,0), so specificity ties and the later rule in source order wins. `.list--nested` is written after `.list`, so the nested list gets the tight margin and the `circle` bullets. If the two blocks were swapped, the modifier would silently lose. The fix is to reorder them, not to add `!important` or a longer selector.

### Related cases in the same files

- `.nav__link:hover` is (0,2,0), which beats `.nav__link--current` at (0,1,0) on `background`. Hovering the current page would otherwise paint a pale background under white text. The rule `.nav__link--current:hover` is also (0,2,0) and comes later, so it wins the tie.
- `.list > * + *` has specificity (0,1,0), because `*` adds nothing. List spacing therefore does not outrank any component class.
- The `:visited` colour is not styled separately. An author `a` rule already overrides the browser's visited colour, which avoids a (0,1,1) `a:visited` rule beating the (0,1,0) component classes.

## Contrast (WCAG AA)

Ratios calculated from the token values. Normal text needs 4.5:1 and focus outlines need 3:1.

| Pair | Light | Dark |
|------|-------|------|
| text on bg | 15.48 | 15.09 |
| text on surface | 16.07 | 13.68 |
| text on hover | 13.25 | 11.30 |
| muted on bg | 7.80 | 10.06 |
| muted on surface | 8.10 | 9.12 |
| link on bg | 7.57 | 9.07 |
| link on surface | 7.86 | 8.23 |
| accent-contrast on accent | 6.87 | 9.07 |
| focus on bg | 5.99 | 8.83 |

## Edge cases

- Very long word or URL: `overflow-wrap: anywhere` on `.recipe` and `.card` lets it break instead of overflowing, and unlike `break-word` it also shrinks min-content widths in flex and grid.
- Nested list: `list--nested` gives a tighter margin and a different marker. The structure is a `ul` inside an `li`.
- 320px viewport: the container pads 1rem each side, nav links wrap onto a second line, the card grid uses `minmax(min(100%, 15rem), 1fr)` so a card can never be wider than the screen, and the h1 uses `clamp()`.
- Recipe measure: `.recipe` is capped at `--measure`, 65ch, in the readable 60-70 range.

## Dark theme

`@media (prefers-color-scheme: dark)` in `theme.css` overrides colour custom properties only. No other rule changes.
