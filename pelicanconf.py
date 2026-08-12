AUTHOR = "Urban Skudnik"
SITENAME = "Urban Skudnik"
SITEURL = ""

PATH = "content"
PAGE_PATHS = ["pages"]
ARTICLE_PATHS = ["blog"]
STATIC_PATHS = []

TIMEZONE = "Europe/Ljubljana"
DEFAULT_LANG = "en"

THEME = "theme/stream"

GITHUB_URL = "https://github.com/uskudnik"
LINKEDIN_URL = "https://www.linkedin.com/in/urbanskudnik/"

# URL layout: CV page at the root, posts under /blog/<slug>/.
ARTICLE_URL = "blog/{slug}/"
ARTICLE_SAVE_AS = "blog/{slug}/index.html"
PAGE_URL = "{slug}/"
PAGE_SAVE_AS = "{slug}/index.html"
INDEX_SAVE_AS = "blog/index.html"

# Only the blog index; no tag/category/author/archive pages.
DIRECT_TEMPLATES = ["index"]
AUTHOR_SAVE_AS = ""
AUTHORS_SAVE_AS = ""
CATEGORY_SAVE_AS = ""
CATEGORIES_SAVE_AS = ""
TAG_SAVE_AS = ""
TAGS_SAVE_AS = ""
ARCHIVES_SAVE_AS = ""

DEFAULT_PAGINATION = False

# No feeds during development.
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None
