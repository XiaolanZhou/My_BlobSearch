#!/usr/bin/env python3
"""Map 2."""
import sys


def main():
    """Return (term, docid) 1."""
    terms = []
    for line in sys.stdin:
        # line format: docid\tcontent
        docid, terms = line.split('\t')
        terms = terms.split()
        for t in terms:
            print(f"{t},{docid}\t1")


if __name__ == "__main__":
    main()
