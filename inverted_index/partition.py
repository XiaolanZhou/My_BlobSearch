#!/usr/bin/env -S python3 -u
"""Partitioner."""
import sys

NUM_REDUCERS = int(3)

for line in sys.stdin:
    _, _, txt = line.partition("\t")
    docid = txt.split()[0]
    # print(f"DEBUG: {docid}", file=sys.stderr)
    print(int(docid) % NUM_REDUCERS)
