#!/usr/bin/env python3
"""
Reduce 4.

https://github.com/eecs485staff/madoop/blob/main/README_Hadoop_Streaming.md
"""
import sys
import itertools
import math


def keyfunc(line):
    """Return the key from a TAB-delimited key-value pair."""
    return line.partition("\t")[0]  # Use term docid only


def reduce_one_group(term, group):
    """Calculate IDF and retain TF information for one term."""
    # print(f"DEBUG finding termss... {term}", file=sys.stderr)
    # print(f"DEBUG finding groups... {group}", file=sys.stderr)

    d2 = 0
    tfidf_entries = []
    for line in group:
        # print(f"DEBUG finding line... {line.strip()}", file=sys.stderr)
        _, value = line.strip().split("\t")
        val_len = len(value.split(','))
        value = value.split(',')
        if val_len == 3:
            word = value[0]
            tf = value[1]
            idf = value[2]
            tfidf_entries.append((word, tf, idf))
        else:
            d2 += float(value[1])
    for word, tf, idf in tfidf_entries:
        # print(f"DEBUG finding tf entry... {tf_entry}", file=sys.stderr)
        final_d = math.sqrt(d2)
        print(f"{word} {idf}\t{term} {tf} {final_d}")


def main():
    """Divide sorted lines into groups that share a key."""
    for term, group in itertools.groupby(sys.stdin, keyfunc):
        reduce_one_group(term, group)


if __name__ == "__main__":
    main()
