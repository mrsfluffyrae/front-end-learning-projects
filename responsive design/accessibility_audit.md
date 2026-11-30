# Accessibility audit

Target: WCAG 2.1 AA. axe-core was also run with the `wcag22aa` and `best-practice` tags.

## Scope and method

**Pages audited:** `index.html` (recipe page) and `submit.html` (submit-a-recipe form).

**Where the "before" came from.** The real recipe site's pages were not available in this task, so the baseline (`audit/site_before/`) is the Task 3 site plus two additions I wrote: a recipe photo and a first-draft Submit page with its form styles, written the quick way (placeholders instead of labels, fixed pixel widths, `outline: none`, pixel font sizes). Every number below is real output from running the audit scripts on that baseline and then on the fixed `site/`. The issue list is therefore specific to this baseline. To audit your own pages, run the same scripts on them (see "Re-running the audit").

**What was run** (all in headless Chrome 158, scripts in `audit/`):

| Check | How |
|-------|-----|
| Automated rules | axe-core 4.14.1 at 1280px and at 320px, light theme, plus dark theme on the fixed site |
| Keyboard | Scripted Tab walk through every stop, recording whether each focused element has a visible outline or shadow |
| Skip link | Tab once, check it is the first stop and on screen, press Enter, check focus lands in `main`, press Tab again |
| Reflow | `scrollWidth` against `clientWidth` at 320, 768, 1280 and a landscape phone (667x375), listing any element wider than the viewport |
| Large font setting | Same reflow check with `html { font-size: 200% }`, at 320 and 1280 |
| Screen reader proxy | Chrome's accessibility tree for the form (role, accessible name, description, required state) |
| Form behaviour | Typed into the fixed form and submitted, then submitted it empty |
| Reduced motion | Computed `scroll-behavior` and transition duration with `prefers-reduced-motion` set to reduce and to no-preference |

**Not done:** no real screen reader (NVDA, JAWS, VoiceOver) and no physical devices were used. The accessibility tree shows what a screen reader is given, not how it sounds. Do a Tab-only pass and a screen reader pass on your own machine before sign-off.

## Results at a glance

| Measure | Before | After |
|---------|--------|-------|
| axe violations (nodes) | 5 (`index`: 1, `submit`: 4) | 0 |
| axe violations in dark theme | not run | 0 |
| Horizontal scroll at 320px | `submit`: yes (page 832px wide) | none |
| Horizontal scroll at 768px | `submit`: yes (832px) | none |
| Horizontal scroll, landscape 667x375 | `submit`: yes (832px) | none |
| Horizontal scroll with 200% font at 320px | `submit`: yes (864px) | none |
| Tab stops with no visible focus indicator | 6 of 15 on `submit` | 0 of 13 |
| Skip link moves focus to `main` | no (focus stayed on `body`) | yes |
| Form controls without a proper label | 6 of 10 (the `select` has no name, five inputs rely on placeholder text) | 0 of 10 |

## Issues found and fixed

Severity scale: **Critical** blocks the task for assistive technology users. **Serious** makes it hard or impossible for a group of users. **Moderate** causes confusion or extra effort. **Low** is a robustness or polish problem.

| # | Issue | Severity | WCAG | Found by | Fix |
|---|-------|----------|------|----------|-----|
| 1 | Recipe photo has no `alt` | Critical | 1.1.1 | axe `image-alt` | Added descriptive `alt` |
| 2 | Category `select` has no accessible name | Critical | 1.3.1, 4.1.2 | axe `select-name` | Visible `label` tied with `for`/`id` |
| 3 | Low text contrast on hint text and the Submit button | Serious | 1.4.3 | axe `color-contrast` | Colours moved to tokens that pass |
| 4 | Form overflows the viewport (fixed 400px inputs) | Serious | 1.4.10 | Reflow check | `width: 100%`, grid with `minmax(0, 1fr)`, `min-width: 0` on groups |
| 5 | Focus outline removed from six form controls | Serious | 2.4.7 | Keyboard walk | Removed `outline: none`; global `:focus-visible` ring applies |
| 6 | Fields named only by placeholder text | Serious | 1.3.1, 3.3.2 | Accessibility tree and manual review (axe accepts placeholders as names, so it did not flag this) | Visible labels, hints linked with `aria-describedby` |
| 7 | Radio buttons not grouped | Moderate | 1.3.1 | Accessibility tree | `fieldset` with `legend` |
| 8 | Required fields marked only by a red asterisk | Moderate | 1.4.1, 3.3.2 | Manual review | "(required)" in the label plus the `required` attribute |
| 9 | Font sizes in pixels (14px, 12px) ignore the user's font setting | Moderate | 1.4.4 | Computed styles and CSS review | `rem` and `clamp()` throughout |
| 10 | Heading jumps from h1 to h3 | Moderate | 1.3.1 | axe `heading-order` | Section headings are h2 |
| 11 | No `autocomplete` on name and email | Moderate | 1.3.5 | Manual review | `autocomplete="name"` and `"email"` |
| 12 | No confirmation announced after submitting | Moderate | 4.1.3 | Manual review | `role="status"` region filled by a short script |
| 13 | Skip link target never receives focus | Low | 2.4.1 | Skip-link test (`activeElement` was `body`) | `tabindex="-1"` on `main` |
| 14 | Nav has duplicate and placeholder links (Home and Recipes both go to `index.html`, About goes nowhere) | Low | 2.4.4 | Manual review | Nav reduced to the two real destinations |

All 14 are fixed. Items 1, 2, 3 and 10 came from the automated tool, 4, 5 and 13 from my own scripted checks, and the rest from manual review and the accessibility tree.

## Before and after

### 1. Image without alt

Before:

    <img src="img/chicken.svg" width="800" height="500">

After:

    <img src="img/chicken.svg" width="800" height="500" alt="Roast chicken with golden skin on a white platter, surrounded by lemon halves and onion">

axe: `image-alt` (critical) gone.

### 2. Select without a name

Before: `<select>` with no label. Accessibility tree: `combobox ""`.

After:

    <label class="form__label" for="category">Category</label>
    <select class="form__control" id="category" name="category">

Accessibility tree: `combobox "Category"`.

### 3. Contrast

Measured before:

| Text | Colours | Ratio | Needs |
|------|---------|-------|-------|
| Hint text | `#999` on `#fffaf4` | 2.74 | 4.5 |
| Submit button | `#fff` on `#e07b4f` | 2.95 | 4.5 |
| Placeholder | `#aaa` on `#fff` | 2.32 | 4.5 |
| Success message | `#2ecc71` on `#fffaf4` | 2.02 | 4.5 |

After, from tokens: hint text 7.80, button 6.87 (hover 9.63), success message 6.32. In the dark theme the same pairs are 10.06, 9.07 (hover 10.58) and 10.64. Form field borders also meet the 3:1 needed for UI components (4.48 light, 5.50 dark). Placeholders are no longer used.

### 4. Overflow

Before: inputs set to `width: 400px` inside a two-column flex row. The page was 832px wide inside a 320px viewport (also 768px and 667px landscape). Offenders: `input right=416`, `input right=832`, `select right=416`.

After:

    .form__control { display: block; width: 100%; ... }
    .form__row { display: grid; gap: 0 var(--space-4); }
    @media (min-width: 48rem) {
      .form__row { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    }

Page width equals viewport width at 320, 768, 1280, landscape and with a 200% font.

### 5. Focus removed

Before:

    .form input[type="text"], ... { outline: none; }

Keyboard walk: six stops had no outline or shadow (name, email, title, category, servings, ingredients).

After: no `outline: none` anywhere in the CSS, and every control inherits:

    :focus-visible { outline: 3px solid var(--color-focus); outline-offset: 2px; }

Keyboard walk: 13 of 13 stops on the form page and 7 of 7 on the recipe page show an indicator. The focus colour passes 3:1 in both themes (5.99 light, 8.83 dark on the page background).

### 6. Placeholder as label

Before: `<input type="text" placeholder="Your name *">`. The accessible name was the placeholder, which disappears while typing and was `#aaa` on white.

After:

    <label class="form__label" for="name">Your name <span class="form__req">(required)</span></label>
    <input class="form__control" id="name" name="name" type="text" autocomplete="name" required>

Accessibility tree: `textbox "Your name (required)" [required]`. The email hint is exposed as the description: `desc="Only used to confirm your recipe."`

### 7. Ungrouped radios

Before: a `span` saying "Difficulty" next to three radios. The tree listed `radio "Easy"`, `radio "Medium"`, `radio "Hard"` with no group.

After:

    <fieldset class="form__group">
      <legend class="form__legend">Difficulty</legend>

Tree: `group "Difficulty"` containing the three radios.

### 8. Required marked by colour and symbol only

Before: red `*` in the placeholder, with no `required` attribute. After: the word "(required)" in the label, the `required` attribute, and an intro sentence explaining the wording. Native validation now blocks an empty submit: "Please fill out this field."

### 9. Pixel font sizes

Before: smallest rendered text was 12px and form controls were 14px, so they stayed fixed when the browser font setting changed.

After: all sizes are `rem` based and fluid (see below). The smallest text is 14.88px and form controls are at least 16px.

### 10. Heading order

Before: `h1`, then `h3` "Your details". After: `h1`, `h2` "Your details", `h2` "The recipe".

### 11. Autocomplete

Before: none. After: `autocomplete="name"` and `autocomplete="email"`.

### 12. Submit feedback

Before: `action="#"` and an empty `<p class="status">` that was never filled, so nothing was announced. After: an empty `role="status"` live region and `js/form.js`, which fills it with "Thanks, your recipe has been received." and resets the form. Tested: the message appeared and the fields cleared.

### 13. Skip link target

Before: Enter on the skip link set the URL hash to `#main` but `document.activeElement` stayed `body`, so some browsers and assistive technologies would not move their position.

After: `<main id="main" tabindex="-1">`. Enter now leaves `main#main` focused and the next Tab lands on the first control inside `main`. A short inset outline (`.page:focus-visible { outline-offset: -3px; }`) shows where focus went.

### 14. Nav links

Before: Home, Recipes, Submit, About, with three of the four pointing at `index.html`. After: Recipes and Submit a recipe, one destination each, with `aria-current="page"` on the current one.

## Responsive and fluid design

- **Relative units everywhere.** Type and spacing use `rem` and `clamp()`. Examples: the base size is `clamp(1rem, 0.95rem + 0.25vw, 1.125rem)`, h1 is `clamp(1.75rem, 1.2rem + 2.5vw, 2.441rem)`, and the larger spacing steps are fluid. Because every clamp has a `rem` component, text still scales with the user's font setting.
- **Breakpoints** (in `rem`, so they move with the user's font size):
  - base (small screens): nav links wrap under the brand, one-column form.
  - `min-width: 40rem`: nav sits beside the brand with larger links.
  - `min-width: 48rem`: the name and email fields sit side by side.
  - `max-height: 30rem` and landscape: tighter header and page padding for landscape phones.
- **Tested widths:** 320, 768 and 1280px (plus landscape 667x375). Screenshots are in `audit/results/screens/`.
- **Notched phones:** `viewport-fit=cover` and `env(safe-area-inset-*)` keep content clear of the notch in landscape.
- **Reduced motion (stretch):** smooth scrolling and the 0.15s button and nav transitions only apply under `prefers-reduced-motion: no-preference`. Measured: with "reduce", `scroll-behavior: auto` and transitions at `0s`; with no preference, `smooth` and `0.15s`.
- **Dark theme:** colour tokens only. axe reports 0 violations on both pages in dark mode.

## Edge cases

| Case | Result |
|------|--------|
| Large font setting | At `html { font-size: 200% }` there is no horizontal scroll at 320 or 1280px. Labels and buttons wrap. The closed category dropdown shows a shortened label ("Choose a cate..."), which is native `select` behaviour, and the full option text is readable when it opens. |
| Landscape phone (667x375) | No horizontal scroll on either page, with reduced vertical padding. |
| Screen reader reading the form | Every control has a name, required fields announce as required, hints are read as descriptions, the difficulty radios are announced inside the group "Difficulty", and the status message is a live region. Verified through the accessibility tree only (see "Not done"). |

## Remaining risks and manual checks

- Run a Tab-only pass and a real screen reader pass on your own pages. Automated tools catch only part of WCAG, which is why items 4, 5, 6, 8 and 13 needed other checks.
- Test at 400% browser zoom on a desktop. The 320px results are equivalent for layout, but zoom is how many people reach that width.
- Nothing here has been tested on real mobile devices.
- Validation errors use the browser's native messages. If the client needs custom messages, add an error summary that moves focus to the first invalid field.

## Re-running the audit

From `audit/`:

    npm install
    node audit.mjs ../site after results
    node audit.mjs site_before before results
    node dark.mjs ../site
    node submit_test.mjs ../site

Raw results are in `audit/results/before.json` and `audit/results/after.json`.
