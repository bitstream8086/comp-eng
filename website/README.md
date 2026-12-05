# Website publication layer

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

## Validation

~~~sh
python scripts/test_prepare_site.py -v
python scripts/check_rendering.py
python scripts/prepare_site.py --mode preview
zensical build --clean
python scripts/verify_outputs.py preview
python scripts/check_site_qa.py
~~~

See `validation/pre-deployment-gates.md` for the recorded validation and deployment results.

## Production build

~~~sh
python scripts/prepare_site.py --mode release
zensical build --clean
python scripts/verify_outputs.py release
~~~

A release build stages only entries recorded as `publish` with a matching content hash. It requires `release_enabled: true` in the manifest and runs through `.github/workflows/pages.yml`, which deploys to GitHub Pages from `main` only.

## Layout

- pages/ contains newly authored public-facing source pages.
- editions/ contains sanitised, separately reviewed editions of canonical documents.
- site-docs/ is generated staging content and is ignored by Git.
- publication-manifest.yml is the exact allowlist.
- publication-policy.md defines the review and release rules.

The preview workflow (`.github/workflows/website-build.yml`) validates builds on pull requests and pushes. Production deployment runs only from `main` through `.github/workflows/pages.yml`.
