# App pages

Privacy policies and support pages for David Xie's apps, served by GitHub Pages.

## Layout

```
index.html                  list of apps
assets/style.css            shared style (no web fonts, scripts or trackers)
<app>/privacy/index.html    https://davidaxie.github.io/apps/<app>/privacy/
<app>/support/index.html    https://davidaxie.github.io/apps/<app>/support/
_template/page.html         copy this for a new page
.nojekyll                   plain HTML, no Jekyll build
```

Each page links the shared style with `../../assets/style.css` and links back to the list with `../../`.
App folders use the lowercase store name with hyphens (`flightpost`, `best-card-picker`).

## Publishing

Published from `main` (root) of the public repo `davidaxie/apps` with GitHub Pages (Settings > Pages >
Deploy from a branch). A push to `main` updates the site.

Both apps share one support address, daxxct@gmail.com, already filled in. A new page can write the
token `SUPPORT_CONTACT` instead and fill it in with:

```
grep -rl SUPPORT_CONTACT --include='*.html' . | xargs sed -i '' 's/SUPPORT_CONTACT/daxxct@gmail.com/g'
```

Before publishing, `grep -rn SUPPORT_CONTACT .` must find nothing but this README.

`flightpost/data/` is the OpenFlights-derived database Flightpost ships with, offered under the ODbL as
that licence requires. When the app's `Packages/ContrailKit/Sources/ContrailKit/Resources/*.json` or
`scripts/build-data.py` change, copy them here again.
