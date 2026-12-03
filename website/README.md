# Website prototype

The website is built with Zensical. Its content is staged through an explicit publication manifest before Zensical sees it.

## Local preview

Requirements: Python 3.11 or newer.

~~~sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-site.txt
python scripts/prepare_site.py --mode preview
zensical serve
~~~

## Production build

~~~sh
python scripts/prepare_site.py --mode release
zensical build --clean
~~~

A release build currently fails intentionally: production release is disabled in website/publication-manifest.yml and no entry has production publication approval. Do not enable it merely to make the command pass.

## Layout

- pages/ contains newly authored public-facing source pages.
- editions/ is reserved for sanitised, separately reviewed editions of canonical documents.
- site-docs/ is generated staging content and is ignored by Git.
- publication-manifest.yml is the exact allowlist.
- publication-policy.md defines the review and release rules.

The website build workflow validates a preview build only. It does not deploy the site to GitHub Pages.
