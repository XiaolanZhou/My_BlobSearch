#!/usr/bin/env python3
"""Map 3."""
import sys


def main():
    """Get (tf, docid) for term."""
    for line in sys.stdin:
        # line format: docid\tcontent
        term, docid = line.strip().split('\t')[0].split(',')
        tf = line.strip().split('\t')[1]
        print(f"{term}\t1")
        print(f"{term}\t{docid},{tf}")


if __name__ == "__main__":
    main()
