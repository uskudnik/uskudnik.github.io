import os
import sys

sys.path.append(os.curdir)
from pelicanconf import *  # noqa: F401,F403

# User site: served from the root of uskudnik.github.io.
SITEURL = "https://uskudnik.github.io"
RELATIVE_URLS = False

FEED_ALL_ATOM = "feeds/all.atom.xml"

DELETE_OUTPUT_DIRECTORY = True
