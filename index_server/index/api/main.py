"""index_server/index/api/main.py."""

from collections import defaultdict
import re
from flask import Blueprint, request, jsonify, current_app
from flask import Flask

bp = Blueprint("api", __name__)


def clean_terms(text, stopwords):
    """Clean the terms."""
    text = re.sub(r"[^a-zA-Z0-9 ]+", "", text)
    text = text.casefold()
    terms = text.split()
    return [t for t in terms if t not in stopwords]


def _build_query_vector(terms, index):
    """
    Return query TF-IDF vector and length.

    Uses IDF from index; assumes each term appears once (TF=1).
    """
    tfidf_q = {t: index[t]["idf"] for t in terms}
    q_len = sum(v*v for v in tfidf_q.values()) ** 0.5
    return tfidf_q, q_len


def _accumulate_dot(terms, tfidf_q, index):
    """
    Return dot product, doc norms, and term coverage count.

    Computes partial cosine scores for matching docs.
    """
    dot, denom_d, cover = defaultdict(float), {}, defaultdict(int)
    for t in terms:
        q_val = tfidf_q[t]
        for docid, tfidf_dk, norm_d in index[t]["postings"]:
            dot[docid] += q_val * tfidf_dk
            denom_d[docid] = norm_d
            cover[docid] += 1
    return dot, denom_d, cover


@bp.route("/api/v1/", methods=["GET"])
def api_info():
    """
    Return a JSON object describing available endpoints.

    The response matches your example exactly.
    """
    return jsonify({
        "hits": "/api/v1/hits/",
        "url": "/api/v1/"
    }), 200


@bp.route("/api/v1/hits/", methods=["GET"])
def api_hits():
    """Return JSON hits for /api/v1/hits/?q=...&w=..."""
    query = request.args.get("q", "")
    weight = float(request.args.get("w", 0.5))
    stop = current_app.config["STOPWORDS"]
    index = current_app.config["INVERTED_INDEX"]

    terms = clean_terms(query, stop)
    if not terms or any(t not in index for t in terms):
        return jsonify({"hits": []}), 200

    tfidf_q, q_len = _build_query_vector(terms, index)
    dot, denom_d, term_cover = _accumulate_dot(terms, tfidf_q, index)

    doc_scores = {}
    for docid, numer in dot.items():
        if term_cover[docid] != len(terms):
            continue
        cos_sim = numer / (q_len * denom_d[docid])
        doc_scores[docid] = (
            (1 - weight) * cos_sim
            + weight * current_app.config["PAGERANK"].get(docid, 0.0)
        )

    hits = [{"docid": d, "score": s} for d, s in doc_scores.items()]
    hits.sort(key=lambda h: -h["score"])
    return jsonify({"hits": hits}), 200


app = Flask(__name__)
app.register_blueprint(bp)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=9000, debug=True)
