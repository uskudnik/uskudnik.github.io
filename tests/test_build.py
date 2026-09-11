"""Build smoke tests.

These tests verify the intent of the site, not Pelican internals:
- The CV page is the site root, with the owner's name and profile links.
- Blog posts render under /blog/<slug>/ with highlighted code.
- The blog index lists the posts.
- The "Silly little projects" page renders and is linked from the header.
"""

import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).parent.parent


@pytest.fixture(scope="session")
def output(tmp_path_factory) -> Path:
    out = tmp_path_factory.mktemp("output")
    subprocess.run(
        [sys.executable, "-m", "pelican", "content", "-s", "pelicanconf.py", "-o", str(out)],
        cwd=REPO,
        check=True,
    )
    return out


def test_cv_page_is_site_root(output: Path):
    index = (output / "index.html").read_text()
    assert "Urban Skudnik" in index
    assert "https://www.linkedin.com/in/urbanskudnik/" in index
    assert "https://github.com/uskudnik" in index


def test_sample_post_renders_with_highlighted_code(output: Path):
    post = (output / "blog" / "hello-world" / "index.html").read_text()
    assert "<h1" in post
    # Pygments wraps fenced code blocks in a div with class "highlight".
    assert 'class="highlight"' in post
    # Inline code must survive as <code>.
    assert "<code>" in post


def test_blog_index_lists_posts(output: Path):
    blog = (output / "blog" / "index.html").read_text()
    assert 'href="/blog/hello-world/"' in blog


def test_silly_little_projects_page_renders_and_is_in_nav(output: Path):
    page = (output / "silly-little-projects" / "index.html").read_text()
    assert "<h1>Silly little projects</h1>" in page
    assert "curiosity" in page
    index = (output / "index.html").read_text()
    assert 'href="/silly-little-projects/"' in index


def test_production_build_has_no_root_relative_links(tmp_path: Path):
    """With SITEURL set to a subpath, every internal link must carry it."""
    out = tmp_path / "prod"
    subprocess.run(
        [sys.executable, "-m", "pelican", "content", "-s", "publishconf.py", "-o", str(out)],
        cwd=REPO,
        check=True,
    )
    for html in out.rglob("*.html"):
        assert 'href="/' not in html.read_text(), html
    index = (out / "index.html").read_text()
    assert 'href="https://uskudnik.github.io/website/silly-little-projects/"' in index
    assert 'href="https://uskudnik.github.io/website/blog/"' in index
