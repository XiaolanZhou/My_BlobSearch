#!/usr/bin/env python3
"""Map 0."""


import sys


def main():
    """Count file number."""
    for line in sys.stdin:
        # Assuming <!DOCTYPE html> is at the start of
        # each document in the input
        if "<!DOCTYPE html>" in line:
            # Emit a static key, e.g., "DOC", for each document
            print("DOC\t1")


if __name__ == "__main__":
    main()
