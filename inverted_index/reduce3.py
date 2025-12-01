#!/usr/bin/env python3
"""
Reduce 3.

https://github.com/eecs485staff/madoop/blob/main/README_Hadoop_Streaming.md
"""
import sys
import itertools
import math


def read_total_document_count():
    """Read the total document count from a file."""
    with open("total_document_count.txt", "r", encoding="utf-8") as file:
        return int(file.read().strip())


def keyfunc(line):
    """Return the key from a TAB-delimited key-value pair."""
    return line.partition("\t")[0]  # Use term part only


def reduce_one_group(term, group):
    """Calculate IDF and retain TF information for one term."""
    # print(f"DEBUG finding termss... {term}", file=sys.stderr)
    # print(f"DEBUG finding groups... {group}", file=sys.stderr)
    doc_count = 0
    tf_entries = []
    for line in group:
        # print(f"DEBUG finding line...
        # {line.strip().split("\t")}", file=sys.stderr)
        term, value = line.strip().split("\t")
        if ',' in line:
            docid, tf = value.split(',')
            tf_entries.append((term, docid, tf))
        else:
            doc_count += 1

    if doc_count > 0:
        # Compute and output term IDF combined with stored TF entries
        # print(f"DEBUG finding tf entries... {tf_entries}", file=sys.stderr)
        for t, docid, tf in tf_entries:
            total_doc_count = read_total_document_count()
            idf = math.log10(total_doc_count/doc_count)
            print(f"{t},{docid}\t{tf},{idf}")


def main():
    """Divide sorted lines into groups that share a key."""
    for term, group in itertools.groupby(sys.stdin, keyfunc):
        reduce_one_group(term, group)


if __name__ == "__main__":
    main()
