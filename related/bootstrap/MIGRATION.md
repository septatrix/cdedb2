# Bootstrap migration notes

This file lists the known differences between Bootstrap versions
that affect the CdEDB,
and whether and how we compensate for them.
The goal is that the layout stays compact and looks like before,
while using the components and classes of the new version.

The class renames themselves are done by `bin/migrate_bootstrap.py`,
see its mapping tables for the full list.

## Bootstrap 3 → 4

The files named here are those of the Bootstrap 4 build,
their successors are `_variables5.scss` and `_components5.scss`,
which carry over all compensations which are still needed.

Legend:
✅ compensated,
➖ partially compensated,
❌ not compensated (accepted change).

### Typography

| Change | Status | Notes |
|---|---|---|
| Base font size 16px instead of 14px, line height 1.5 instead of 1.3 | ✅ | `$font-size-base`, `$line-height-base` in `_variables4.scss`. This is the biggest visual change, everything else scales with it. |
| Native font stack of the OS instead of Helvetica/Arial | ✅ | `$font-family-sans-serif`. |
| Heading sizes, weight 500 and line height 1.1 | ✅ | `$h*-font-size`, `$headings-*`. |
| Headings have no top margin | ✅ | Ported to `_components4.scss` (18px for `h1`–`h3`, 9px for `h4`–`h6`). |
| Paragraphs and lists have a bottom margin of 1rem instead of 9px | ✅ | `$paragraph-margin-bottom` and `_components4.scss`. |
| `small` is 80% instead of 85% | ✅ | `$small-font-size`. |
| `small` in headings is no longer 65% (h1–h3) or 75% (h4–h6) and muted | ✅ | Restored in `_components4.scss`. |
| Margin below `dl` is half as large | ✅ | Restored in `_components4.scss`. |
| Labels are no longer bold | ✅ | `_components4.scss`, except for checkbox and radio labels as before. |
| `code` has no background, `pre` has no border | ✅ | Ported to `_components4.scss`. |
| `dd` has a bottom margin | ✅ | Reset in `_components4.scss`. |
| `.dl-horizontal` was removed | ✅ | Its layout already lived in `cdedb.css`, only the clearfix is added. |

### Colors

| Change | Status | Notes |
|---|---|---|
| New brand colors | ✅ | The BS3 colors of our old `config.json` are used for `$primary` et al. |
| Contextual text colors are derived from the brand colors, e.g. `.text-warning` is barely readable | ✅ | The BS3 state colors are restored for `.text-*`, alerts and list group items. |
| `.bg-success` et al. are saturated instead of subtle | ✅ | Replaced by custom `.bg-*-subtle` utilities, named like their BS 5.3 counterparts. |
| `.btn-default` was removed | ✅ | Replaced by `.btn-light`, which is restyled to be white with a gray border like before. |
| Utilities like `.text-muted` use `!important` | ✅ | Our lighter color for muted links got `!important` as well. |
| Focus ring on buttons | ❌ | BS4 shows a colored ring around focused buttons. Kept as an accessibility improvement. |

### Layout and grid

| Change | Status | Notes |
|---|---|---|
| New breakpoints (`xs` < 576px, `sm` ≥ 576px, `md` ≥ 768px, `lg` ≥ 992px, `xl` ≥ 1200px) | ✅ | `$grid-breakpoints` keeps the BS3 breakpoints (`sm` ≥ 768px, `md` ≥ 992px, `lg` ≥ 1200px), so all responsive classes keep their names and meaning. Adopting the new breakpoints is left to a follow-up. |
| Container widths | ✅ | `$container-max-widths` keeps the BS3 widths (750px, 970px, 1170px) at the BS3 breakpoints. |
| Flex grid: every child of `.row` is a column | ✅ | Fixed the few templates that had other children. |
| Flex grid: columns of different height no longer "pack" like floats | ✅ | The cards on the event overview use CSS columns (`.card-columns-md` in `cdedb.css`) instead of the grid, so a card moves up into the shorter column like before. |
| Grid column classes no longer size table cells | ✅ | Ported to `_components4.scss`. |
| `hidden-*`/`visible-*` were removed | ✅ | Replaced by `d-*` utilities. As these use `!important`, elements toggled by jQuery's `.show()`/`.hide()` got a wrapper. |
| `.pull-left`/`.pull-right` | ✅ | Replaced by `.float-left`/`.float-right`. |

### Components

| Change | Status | Notes |
|---|---|---|
| Panels were replaced by cards | ✅ | Contextual card variants (`.card-success` et al.) are added with the subtle BS3 panel colors. Header and body paddings and the bottom margin are restored. |
| `.btn-xs` was removed | ✅ | Re-added in `_components4.scss`. |
| Paddings of buttons and inputs | ✅ | `$input-btn-padding-*`, giving the BS3 heights of about 30px (normal) and 27px (small). |
| Input borders and focus glow | ✅ | `$input-*`. |
| `.form-horizontal` was removed | ✅ | Form groups now carry `.row`, labels are right aligned with `.text-md-right`. Some forms rendered by our macros were not inside a `.form-horizontal` before and had left aligned labels, they now have right aligned labels like all other forms. |
| Validation states were replaced by `.is-valid`/`.is-invalid` on the control | ✅ | BS4 has no warning state and needs the feedback next to the control. We keep `.has-success`/`.has-warning`/`.has-error` on the form group and ported their styling. |
| Validation icons | ❌ | Disabled, our Content-Security-Policy blocks their `data:` URIs. |
| `.checkbox`/`.radio` were replaced by `.form-check` | ✅ | Inputs stay nested in their label. |
| `.input-group-addon`/`.input-group-btn` were replaced by `.input-group-prepend`/`-append` | ✅ | Selectize controls inside input groups are made flex items to keep the height of their neighbors. |
| Navbar markup changed | ✅ | Rebuilt with `.navbar-expand-md` and restyled in `cdedb.css`. The toggler icon is a FontAwesome icon, since the default one is a `data:` URI. |
| Nav tabs and pills need `.nav-item`/`.nav-link` | ✅ | The active state moved from the `li` to the link. |
| Breadcrumbs | ✅ | Padding, background and divider color restored. |
| List groups have no bottom margin and larger padding | ✅ | Restored. |
| Alerts | ✅ | BS3 padding and colors restored. |
| Tables | ✅ | Cell padding and border color restored. |
| Pagination is a flex container | ✅ | Centered with `.justify-content-center`. |
| The pager component was removed | ✅ | Emulated with pill shaped link buttons. |
| A plain `.badge` has no color | ✅ | Uses `.badge-pill .badge-secondary`, which looks like the BS3 badge. |
| Labels (`.label-*`) were replaced by badges | ➖ | Slightly smaller padding than before. |
| Modal header is a flex container | ✅ | The close button moved after the title. |
| Tabs only deactivate the first active pane | ✅ | Our tab script deactivates all panes first, since they are all active without JS. |

### Selectize

The selectize theme is now compiled from its SCSS sources
together with our Bootstrap variables (`scss/selectize4.scss`),
so colors, borders and radii match the rest of the forms.
Our sizing overrides in `cdedb.css` were kept,
as they already match the BS3 input heights.
Inside input groups the control is a flex item
which stretches to the height of the addons and buttons.
Unlike normalize.css in BS3,
the reboot of BS4 no longer hides the cancel button of search inputs.
In Chrome it reserved room inside the auto-sized selectize input
and clipped placeholders like the one of the registration quick search,
so it is hidden again in `scss/selectize4.scss`.

## Bootstrap 4 → 5

The build uses Bootstrap 5.3.
The legend is the same as above.

### Typography and colors

| Change | Status | Notes |
|---|---|---|
| `.form-text` is rendered at 87.5% | ✅ | `$form-text-font-size`, BS3 help blocks used the base size. |
| Check boxes and radios are sized relative to the font | ✅ | `$form-check-input-width` gives the 13px of the native controls. |
| Contextual colors are now CSS custom properties with color modes | ✅ | `$*-text-emphasis`, `$*-bg-subtle` and `$*-border-subtle` use the BS3 state colors, so alerts, list group items and `.bg-*-subtle` look like before without extra CSS. |
| `.text-success` et al. use the saturated brand colors | ✅ | The script maps them to `.text-*-emphasis`, which are the BS3 text colors. |
| Links are underlined | ✅ | `$link-decoration`, only underlined on hover as before. |
| Custom properties are prefixed with `--bs-` | ✅ | Fixed the one use in `cdedb.css`. |
| Contextual alert classes only set custom properties for `.alert` | ✅ | `.alert-*` without `.alert` (e.g. on table cells) is colored again in `_components5.scss`. |
| Read-only inputs are no longer gray | ✅ | `.form-control[readonly]` gets the background of disabled inputs again, which is the BS3 `#eee` via `$gray-200`. |
| The reboot does not hide the cancel button of search inputs | ✅ | Hidden within selectize, where it clipped the placeholder. |

### Icons and the Content Security Policy

Bootstrap 5 draws several icons with SVG `data:` URIs,
so our Content-Security-Policy allows `data:` for `img-src` now.

| Change | Status | Notes |
|---|---|---|
| Arrow of `.form-select` | ➖ | Bootstrap's arrow instead of the native one of the browser. |
| Check marks of `.form-check-input` | ✅ | Native appearance with `accent-color`, as in BS3 and BS4, like our other check boxes. |
| Validation icons in inputs | ✅ | Not shown, as in BS3 (we use `.has-error` et al. anyway). |
| `.btn-close` | ➖ | Bootstrap's icon instead of the `×` glyph of `.close`. |
| Navbar toggler | ➖ | Bootstrap's icon instead of a FontAwesome icon, at the size of the old one. |

### Layout and grid

| Change | Status | Notes |
|---|---|---|
| New `xxl` breakpoint (≥ 1400px) | ✅ | Not added, `$grid-breakpoints` keeps the BS3 breakpoints. |
| Every child of `.row` gets `width: 100%` and gutter padding | ✅ | The absolutely positioned filter button on the violations page needed `width: auto`. |
| `.tab-content > .active` is `display: block` | ✅ | It overrides the flex layout of a `.row` on the same element, so the row of the static query form is nested inside its tab pane. |
| Directional utilities (`ml-*`, `float-right`, `text-left`, …) were renamed to logical ones (`ms-*`, `float-end`, `text-start`, …) | ✅ | Script. |
| `.form-row`, `.no-gutters` | ✅ | Script, replaced by gutter utilities. |
| `.media` | ✅ | Script, replaced by flex utilities. |

### Components and JavaScript

| Change | Status | Notes |
|---|---|---|
| Data attributes are prefixed with `data-bs-` | ✅ | Changed manually in templates and scripts. |
| The jQuery plugins are only registered on `DOMContentLoaded` | ✅ | Scripts use the native API (`bootstrap.Tab`, `bootstrap.Modal`) instead. Bootstrap still triggers jQuery events like `shown.bs.tab`. |
| `.form-group` was removed | ✅ | Kept as a project class with the BS3 margin, our scripts use `.closest('.form-group')`. |
| `.form-inline` was removed | ✅ | Replaced by flex utilities in the navbar, the only use. |
| `.custom-select` was merged into `.form-select`, plain `.form-control` no longer styles selects | ✅ | Script for `.custom-*`, the select macros in `util.tmpl` and the selects created by scripts use `.form-select` now. |
| `.input-group-prepend`/`-append` were removed | ✅ | Their content was unwrapped manually, addons and buttons are direct children of `.input-group`. |
| `.btn-group-toggle` and its JavaScript were removed | ✅ | The radio button groups of the violations filter are rendered by `util.input_button_group` with `.btn-check` inputs nested in their `.btn` labels (styled via `:has()` in `_components5.scss`), so they work without JavaScript and need no `for`/`id` pairs. |
| The navbar toggler has a focus ring | ✅ | Disabled via `$navbar-toggler-focus-width`, it is highlighted with a background as in BS3. |
| `.close` was replaced by `.btn-close` | ✅ | Modals use `.btn-close`, see above for its icon. |
| `.badge-*` colors were removed | ✅ | Script, replaced by `.text-bg-*`. |
| `.sr-only` | ✅ | Script, replaced by `.visually-hidden`. |
| Card colors | ✅ | `.card-primary` et al. are defined in `_components5.scss` with the subtle BS3 colors, using the custom properties of cards. |

### Selectize

The theme is compiled from `selectize.bootstrap5` (`scss/selectize5.scss`).
The small variants in `cdedb.css` also apply to `.form-select-sm`,
as selects no longer use `.form-control-sm`.

## Breakpoints

The migration branches keep the breakpoints and container widths of Bootstrap 3
(see above).
The follow-up uses the defaults of Bootstrap 5 instead.
To keep the points at which the layout changes,
all responsive classes were moved up by one breakpoint
(`col-sm-*` → `col-md-*`, `col-md-*` → `col-lg-*`, `col-lg-*` → `col-xl-*`, …),
as Bootstrap 3's `sm` (≥ 768px), `md` (≥ 992px) and `lg` (≥ 1200px)
correspond to Bootstrap 5's `md`, `lg` and `xl`.

| Change | Status | Notes |
|---|---|---|
| Responsive classes | ✅ | Moved up by one breakpoint, the layout changes at the same widths as before. |
| New `sm` breakpoint (≥ 576px) | ➖ | Not used by our classes, but containers get a maximum width of 540px between 576px and 768px instead of the full width. |
| Container widths | ➖ | Bootstrap 5's 720px, 960px and 1140px instead of 750px, 970px and 1170px, i.e. 30px narrower. |
| New `xxl` breakpoint (≥ 1400px) | ➖ | Containers are 1320px wide on large screens instead of 1170px. |

## Overrides dropped

The follow-up also drops the overrides whose effect is small
or where the Bootstrap 5 default is preferable,
based on screenshots of each override removed on its own.
The overrides not listed here are still in place.

| Override | Status | Effect without it |
|---|---|---|
| Heading sizes, weight and line height | ❌ | Headings use Bootstrap 5's sizes relative to the 14px base size and a line height of 1.2. |
| `small` is 85% | ❌ | 87.5%, the Bootstrap 5 default. |
| Margin below `ul` and `ol` | ❌ | 1rem instead of 9px. |
| Color and margins of `hr` | ❌ | A translucent line in the text color with 1rem margins. |
| Bootstrap 3 grays and body color | ❌ | Body text is #212529 instead of #333, muted text and `.btn-secondary` use Bootstrap 5's grays. Read-only and disabled inputs are #e9ecef instead of #eee. |
| White text on all brand colors | ❌ | Bootstrap 5 picks dark text where white has too little contrast, e.g. on `.btn-info` and `.btn-warning`. |
| Border radii of 4px, 6px and 3px | ❌ | 6px, 8px and 4px. |
| Input colors and focus glow | ❌ | Bootstrap 5's border color and blue focus ring. |
| Column widths on table cells | ✅ | Not needed: Bootstrap 5's `.col-*` set the width on any element. |
| Paddings and colors of cards | ❌ | 1rem padding, a translucent border and header background. |
| Padding of alerts | ❌ | 1rem instead of 15px. |
| Padding of nav links | ❌ | 8px × 16px instead of 10px × 15px. |
| Padding of the pagination | ✅ | Not needed: identical to Bootstrap 5's defaults. |
