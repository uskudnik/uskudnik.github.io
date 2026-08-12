# Personal Website Design

Date: 2026-08-12

## Purpose

A static personal website for Urban Skudnik. It serves as a CV/intro page and a blog.

## Requirements

- Host on GitHub Pages as a static site. Minimum maintenance.
- LaTeX-style typography. Support code blocks and inline code.
- Python-based static site generator, if practical.
- Green nature/stream/mountain theme direction.
- README documents all steps. `mise.toml` holds the commands.
- Links: https://www.linkedin.com/in/urbanskudnik/ and https://github.com/uskudnik.

## Decision: generator

Options examined:

1. **Pelican** (Python). Active project. Blog-first. Jinja2 themes. Markdown with Pygments. — **Selected.**
2. MkDocs + Material (Python). Documentation-first. A blog is possible but not its purpose.
3. Hugo / Astro (Go / JS). Popular, but not Python. The industry did not standardize on one of them for personal sites.

Pelican satisfies the Python preference and the blog requirement. It is the standard Python choice.

## Architecture

```
content/
  pages/index.md      # CV/intro page (site root)
  blog/*.md           # blog posts
theme/stream/
  templates/*.html    # Jinja2: base, index (blog list), article, page
  static/css/*.css    # LaTeX-style CSS + Pygments style
  static/fonts/       # Latin Modern (woff2, vendored)
pelicanconf.py        # dev settings
publishconf.py        # production settings (SITEURL)
tests/test_build.py   # build smoke tests
.github/workflows/deploy.yml  # build + deploy to GitHub Pages
mise.toml             # commands
```

- The CV page is the site root (`/`). The blog list lives at `/blog/`.
- Posts live at `/blog/<slug>/`.
- No plugins. No JavaScript. No comments system. No external requests at runtime.

## Theme

- Body font: Latin Modern Roman (vendored woff2). Fallback: Georgia, serif.
- Justified text with hyphenation, as in LaTeX documents.
- Code: monospace, Pygments highlight, light green-tinted block background.
- Palette: dark green accents (`#1f513f` range) on near-white paper. Dark mode follows the same palette, inverted.

## Testing

Pytest builds the site into a temporary directory and asserts:

- `index.html` exists and contains the owner name and links.
- The sample post renders at `blog/<slug>/index.html`.
- Code blocks render with Pygments markup.
- The blog list page renders and links to the post.

## Deployment

GitHub Actions workflow on push to `main`: install with uv, run tests, build with `publishconf.py`, upload artifact, deploy with `actions/deploy-pages`. GitHub Pages source must be set to "GitHub Actions" once, in the repo settings.

## Out of scope

- RSS/Atom customization beyond Pelican defaults.
- Tags, categories pages, search, analytics, comments.
