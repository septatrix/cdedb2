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

* `scss/bootstrap4.scss` – entry point of the Bootstrap build.
* `scss/_variables4.scss` – overrides of Bootstrap's variables.
* `scss/_components4.scss` – additional components
  and compatibility classes which are not part of Bootstrap.
* `scss/selectize4.scss` – entry point of the selectize theme.
* `MIGRATION.md` – known differences between Bootstrap versions
  and how we compensate for them.
