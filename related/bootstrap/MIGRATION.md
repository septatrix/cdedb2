# Bootstrap migration notes

This file lists the known differences between Bootstrap versions
that affect the CdEDB,
and whether and how we compensate for them.
The goal is that the layout stays compact and looks like before,
while using the components and classes of the new version.

The class renames themselves are done by `bin/migrate_bootstrap.py`,
see its mapping tables for the full list.

## Bootstrap 3 → 4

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
| Flex grid: columns of different height no longer "pack" like floats | ❌ | E.g. on the event overview, the *Lock Event* card now always starts a new line. The previous layout depended on the height of the cards and was rather accidental. |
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
| `.form-horizontal` was removed | ✅ | Form groups now carry `.row`, labels are right aligned with `.text-sm-right`. Some forms rendered by our macros were not inside a `.form-horizontal` before and had left aligned labels, they now have right aligned labels like all other forms. |
| Validation states were replaced by `.is-valid`/`.is-invalid` on the control | ✅ | BS4 has no warning state and needs the feedback next to the control. We keep `.has-success`/`.has-warning`/`.has-error` on the form group and ported their styling. |
| Validation icons | ❌ | Disabled, our Content-Security-Policy blocks their `data:` URIs. |
| `.checkbox`/`.radio` were replaced by `.form-check` | ✅ | Inputs stay nested in their label. |
| `.input-group-addon`/`.input-group-btn` were replaced by `.input-group-prepend`/`-append` | ✅ | Selectize controls inside input groups are made flex items to keep the height of their neighbors. |
| Navbar markup changed | ✅ | Rebuilt with `.navbar-expand-sm` and restyled in `cdedb.css`. The toggler icon is a FontAwesome icon, since the default one is a `data:` URI. |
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
