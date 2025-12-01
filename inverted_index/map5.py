#!/usr/bin/env python3
"""Map 5."""
import sys


def main():
    """Get the final output."""
    for line in sys.stdin:
        # line format: docid\tcontent
        print(line.strip())


if __name__ == "__main__":
    main()
