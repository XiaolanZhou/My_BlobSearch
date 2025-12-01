#!/usr/bin/env python3
"""Map 1."""
import re
import sys
import bs4


def load_stopwords(filepath="stopwords.txt"):
    """Load stopwords from stopwords.txt."""
    with open(filepath, 'r', encoding="utf-8") as file:
        stopwords = set(line.strip() for line in file)
    return stopwords


def remove_stopwords(words, stopwords):
    """Remove stopwords from the raw content."""
    return [word for word in words if word not in stopwords]


def clean_text(text):
    """Clean the crawl text content."""
    # Remove non-alphanumeric characters
    text = re.sub(r"[^a-zA-Z0-9 ]+", "", text)
    # Convert to lowercase
    text = text.casefold()
    # Split into words
    text = text.split()
    # Remove stopwords
    stopwords = load_stopwords()
    cleaned_words = remove_stopwords(text, stopwords)
    # Return cleaned list of words
    return cleaned_words

# Parse one HTML document at a time.  Note that this is still O(1) memory
# WRT the number of documents in the dataset.


def main():
    """Get the cleaned text and its doc id."""
    html = ""
    for line in sys.stdin:
        # Assume well-formed HTML docs:
        # - Starts with <!DOCTYPE html>
        # - End with </html>
        # - Contains a trailing newline
        if "<!DOCTYPE html>" in line:
            html = line
        else:
            html += line

        # If we're at the end of a document, parse
        if "</html>" not in line:
            continue

        # Configure Beautiful Soup parser
        soup = bs4.BeautifulSoup(html, "html.parser")

        # Get docid from document
        doc_id = soup.find("meta",
                           attrs={"eecs485_docid": True}).get("eecs485_docid")

        # Parse content from document
        # get_text() will strip extra whitespace and
        # concatenate content, separated by spaces
        element = soup.find("html")
        content = element.get_text(separator=" ", strip=True)
        # Remove extra newlines
        content = content.replace("\n", "")
        # ID and document content (You will need them later!)
        cleaned_terms = clean_text(content)
        # Convert list of words to a single string
        cleaned_text = ' '.join(cleaned_terms)
        print(f"{doc_id}\t{cleaned_text}")


if __name__ == "__main__":
    main()
