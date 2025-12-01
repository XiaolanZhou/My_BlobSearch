"""Search development configuration."""

import pathlib

SEARCH_INDEX_SEGMENT_API_URLS = [
    "http://localhost:9000/api/v1/hits/",
    "http://localhost:9001/api/v1/hits/",
    "http://localhost:9002/api/v1/hits/",
]

# Root of this application, useful if it doesn't occupy an entire domain
APPLICATION_ROOT = '/'

# Secret key for encrypting cookies
SECRET_KEY = (b'K\x18\xc3\xfd\xa2\xeeM}\x0e\xb7\xf0\x11'
              b'Y\x94\xe1\x04\xc7{yW\xe0\x00\x9e\x7d')

SEARCH_ROOT = pathlib.Path(__file__).resolve().parent.parent

# Database file is var/search.sqlite3
DATABASE_FILENAME = SEARCH_ROOT/'..'/'var'/'search.sqlite3'
