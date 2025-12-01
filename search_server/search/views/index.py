"""Search frontend."""
import threading
from urllib.parse import unquote
import heapq
import flask
import requests
import search


def search_func(endpoint, result, index, q, w):
    """Perform one search func."""
    r = requests.get(endpoint, params={'q': q, 'w': w}, timeout=60000)
    result[index] = r.json()['hits']


@search.app.route('/')
def show_index():
    """Ask485 index page."""
    q = flask.request.args.get("q")
    w = flask.request.args.get("w", 0.5)
    res = {
        'q': q,
        'w': w
    }
    if q:
        threads = []
        endpoints = search.app.config['SEARCH_INDEX_SEGMENT_API_URLS']
        result = [{}] * len(endpoints)
        for index, endpoint in enumerate(endpoints):
            thread = threading.Thread(target=search_func,
                                      args=(endpoint, result, index, q, w))
            thread.start()
            threads.append(thread)
        for thread in threads:
            thread.join()
        merged = list(heapq.merge(*result, key=lambda item: -item['score']))

        db = search.model.get_db()
        results = []
        for doc in merged[:10]:
            docid = doc["docid"]
            dbdoc = db.execute("SELECT url, summary, title "
                               "FROM documents WHERE docid = ?",
                               (docid, )).fetchone()
            doc["title"] = dbdoc["title"]
            doc["url"] = dbdoc["url"]
            doc["url_raw"] = unquote(dbdoc["url"])
            doc["summary"] = dbdoc["summary"] if dbdoc["summary"] else None
            results.append(doc)
        res["results"] = results
    return flask.render_template("index.html", **res)
