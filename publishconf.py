import os
import sys

sys.path.append(os.curdir)
from pelicanconf import *  # noqa: F401,F403

# Change this if the site does not live at uskudnik.github.io.
SITEURL = "https://uskudnik.github.io"
RELATIVE_URLS = False

FEED_ALL_ATOM = "feeds/all.atom.xml"

DELETE_OUTPUT_DIRECTORY = True
