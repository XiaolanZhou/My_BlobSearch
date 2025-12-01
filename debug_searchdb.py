
import os
from bs4 import BeautifulSoup

INPUT_DIR="./inverted_index/crawl/"
print(f"Checking {INPUT_DIR}")
if not os.path.exists(INPUT_DIR):
    print("Directory does not exist")
else:
    files = os.listdir(INPUT_DIR)
    print(f"Found {len(files)} files")
    for i, file in enumerate(files):
        if i > 2: break
        print(f"Processing {file}")
        try:
            with open(os.path.join(INPUT_DIR, file), "r", encoding="UTF-8") as fp:
                file_string = fp.read()
                soup = BeautifulSoup(file_string, "html.parser")
                meta_url = soup.find("meta", attrs={"eecs485_url": True})
                if meta_url:
                    print(f"  URL: {meta_url.get('eecs485_url')}")
                else:
                    print("  URL meta tag NOT FOUND")
                
                meta_docid = soup.find("meta", attrs={"eecs485_docid": True})
                if meta_docid:
                    print(f"  DOCID: {meta_docid.get('eecs485_docid')}")
                else:
                    print("  DOCID meta tag NOT FOUND")
        except Exception as e:
            print(f"  Error: {e}")

