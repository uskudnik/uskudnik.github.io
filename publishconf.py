import os
import sys

sys.path.append(os.curdir)
from pelicanconf import *  # noqa: F401,F403

# Change this if the repository name changes.
SITEURL = "https://uskudnik.github.io/website"
RELATIVE_URLS = False

FEED_ALL_ATOM = "feeds/all.atom.xml"

DELETE_OUTPUT_DIRECTORY = True
