# Customized Bootstrap

The CdEDB uses a customized build of [Bootstrap](https://getbootstrap.com/).
The customizations
(variable overrides and additional components)
live in `scss/`,
the compiled stylesheets are committed to `static/`
so that no build step is required for deployment.

To rebuild the stylesheets after changing anything in `scss/`
(or after updating the versions in `package.json`),
run

```sh
related/bootstrap/build.sh
```

This needs `node` and `npm`;
the dependencies are installed into `related/bootstrap/node_modules/`.

The build also compiles the Bootstrap theme of
[selectize.js](https://selectize.dev/) with our variables,
so that selectize inputs look like the other form inputs.

## Files

* `scss/bootstrap5.scss` – entry point of the Bootstrap build.
* `scss/_variables5.scss` – overrides of Bootstrap's variables.
* `scss/_components5.scss` – additional components
  and compatibility classes which are not part of Bootstrap.
* `scss/selectize5.scss` – entry point of the selectize theme.
* `MIGRATION.md` – known differences between Bootstrap versions
  and how we compensate for them.

## Color modes

The light and dark [color modes](https://getbootstrap.com/docs/5.3/customize/color-modes/)
of Bootstrap 5.3 are supported.
`static/cdedb_theme.js` sets the `data-bs-theme` attribute of the page
from the choice in the navigation bar,
which is stored in the `localStorage` of the browser
and defaults to the preference of the operating system.
Without JavaScript the light mode is used.

When adding colors, please use the custom properties of Bootstrap
(`--bs-body-bg`, `--bs-secondary-color`, `--bs-border-color`, `--bs-danger-bg-subtle`, …)
or those defined at the top of `static/cdedb.css`
and in `scss/_components5.scss` (`--cdedb-*`),
instead of fixed colors,
so that they adapt to the color mode.
