# Personal website

Live site: <https://uskudnik.github.io/website>

CV/intro page and blog for Urban Skudnik. Static site, built with
[Pelican](https://getpelican.com/) and published on GitHub Pages.

## Layout

- `content/pages/index.md` — the CV page, served at the site root.
- `content/pages/silly-little-projects.md` — the "Silly little projects"
  page, served at `/silly-little-projects/`.
- `content/blog/*.md` — blog posts, served at `/blog/<slug>/`.
- `theme/stream/` — custom theme. LaTeX-style typography (vendored Latin
  Modern fonts), green palette, Pygments code highlighting.
- `pelicanconf.py` — development settings. `publishconf.py` — production
  settings (`SITEURL`).
- `tests/test_build.py` — build smoke tests.
- `docs/superpowers/specs/` — design document.

## Setup

1. Install [mise](https://mise.jdx.dev/). mise installs uv.
2. Run `mise install`.
3. Run `mise run install`.

## Commands

| Command | Effect |
| --- | --- |
| `mise run dev` | Serve at http://localhost:8000 with auto-reload |
| `mise run build` | Build the production site into `output/` |
| `mise run test` | Run the build tests |
| `mise run clean` | Remove `output/` |
| `mise run new-post -- <slug>` | Create a new post file |

## Write a post

1. Run `mise run new-post -- my-post`.
2. Edit the file in `content/blog/`. Set `Title:` and write Markdown below
   the metadata. Use fenced code blocks for code.
3. Push to `main`. GitHub Actions builds and deploys the site.

## Edit the CV

Edit `content/pages/index.md`. The `TODO` comments mark the placeholder
sections.

## Deployment

`.github/workflows/deploy.yml` runs the tests, builds the site, and deploys
it to GitHub Pages on each push to `main`.

One-time setup on GitHub:

1. Create the repository and push this code to `main`.
2. Open **Settings → Pages** and set **Source** to **GitHub Actions**.

The `SITEURL` in `publishconf.py` is `https://uskudnik.github.io`. This is
correct for a repository named `uskudnik.github.io`. For a different
repository name, set `SITEURL` to
`https://uskudnik.github.io/<repository-name>`.
