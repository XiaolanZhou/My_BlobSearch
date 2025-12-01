#!/usr/bin/env python3
"""Reduce 1."""

import sys


def main():
    """Get docid, content."""
    for line in sys.stdin:
        # Simply output each line received from map1.py
        print(line.strip())


if __name__ == "__main__":
    main()
