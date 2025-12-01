#!/usr/bin/env python3
"""Map 4."""
import sys


def main():
    """Get d and idf."""
    for line in sys.stdin:
        # line format: docid\tcontent
        term, docid = line.strip().split('\t')[0].split(',')
        tf, idf = line.strip().split('\t')[1].split(',')
        d2 = (int(tf)*float(idf))**2
        print(f"{docid}\t{term},{d2}")
        print(f"{docid}\t{term},{tf},{idf}")


if __name__ == "__main__":
    main()
