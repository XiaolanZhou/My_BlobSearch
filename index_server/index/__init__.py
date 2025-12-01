"""index_server/index/__init__.py."""

import os
from pathlib import Path
from flask import current_app
from index.api.main import app  # this imports your Flask app instance
import index.api.main  # noqa: E402
# ---  Directory & Path setup  ----------------------------------------------

BASE_DIR = Path(__file__).parent
INDEX_DIR = BASE_DIR / "inverted_index"
DEFAULT_INDEX = INDEX_DIR / "inverted_index_1.txt"
STOPWORDS_FILE = BASE_DIR / "stopwords.txt"
PAGERANK_FILE = BASE_DIR / "pagerank.out"

# Let an env var override which segment to load
app.config["INDEX_PATH"] = Path(
    os.getenv("INDEX_PATH", str(DEFAULT_INDEX))
)
app.config["STOPWORDS_PATH"] = STOPWORDS_FILE
app.config["PAGERANK_PATH"] = PAGERANK_FILE

# ---  Loader function  ------------------------------------------------------


def _load_stopwords(path: Path) -> set[str]:
    """
    Return a set of lowercase stop‑words.

    Reads one per line from *stopwords.txt*.
    """
    with open(path, "r", encoding="utf-8") as f:
        return {ln.strip().casefold() for ln in f if ln.strip()}


def _load_pagerank(path: Path) -> dict[int, float]:
    """
    Return {docid: PageRank} from pagerank.out.

    Each file line is “docid,score”.
    """
    pr = {}
    with open(path, "r", encoding="utf-8") as f:
        for ln in f:
            if ln := ln.strip():
                docid, score = ln.split(",", 1)
                pr[int(docid)] = float(score)
    return pr


def _load_segment(path: Path) -> dict[str, dict]:
    """
    Return a dict term → {idf, postings}.

    Postings are (docid, tf*idf, norm) triples.
    """
    idx = {}
    with open(path, "r", encoding="utf-8") as f:
        for raw in map(str.strip, f):
            if not raw:
                continue
            try:
                term, idf_str, rest = raw.split(maxsplit=2)
            except ValueError:
                continue
            idf = float(idf_str)
            triples = rest.split()
            postings = []
            for i in range(0, len(triples), 3):
                try:
                    docid = int(triples[i])
                    tf = float(triples[i+1])
                    norm = float(triples[i+2])
                except (IndexError, ValueError):
                    continue
                postings.append((docid, tf*idf, norm))
            if postings:
                idx[term] = {"idf": idf, "postings": postings}
    return idx


def load_index():
    """
    Load stop‑words, PageRank.

    Load one inverted‑index segment into memory.
    """
    app.config["STOPWORDS"] = _load_stopwords(app.config["STOPWORDS_PATH"])
    app.config["PAGERANK"] = _load_pagerank(app.config["PAGERANK_PATH"])
    app.config["INVERTED_INDEX"] = _load_segment(app.config["INDEX_PATH"])

#  ——————————————————————————————————————————————————————————————


# Load everything once, at startup
load_index()
