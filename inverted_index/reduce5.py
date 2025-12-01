#!/usr/bin/env python3
"""
Reduce 5.

https://github.com/eecs485staff/madoop/blob/main/README_Hadoop_Streaming.md
"""
import sys
import itertools


def keyfunc(line):
    """Return the key from a TAB-delimited key-value pair."""
    return line.partition("\t")[0]  # Use term docid only


def reduce_one_group(group):
    """Calculate IDF and retain TF information for one term."""
    # print(f"DEBUG finding termss... {term}", file=sys.stderr)
    # print(f"DEBUG finding groups... {group}", file=sys.stderr)
    cat_doc = ""
    for line in group:
        # print(f"DEBUG finding line... {line.strip()}", file=sys.stderr)
        key, value = line.strip().split("\t")
        cat_doc += value + " "
    print(f"{key} {cat_doc[:-1]}")


def main():
    """Divide sorted lines into groups that share a key."""
    for _, group in itertools.groupby(sys.stdin, keyfunc):
        reduce_one_group(group)


if __name__ == "__main__":
    main()
