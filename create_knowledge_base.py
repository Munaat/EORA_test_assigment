import requests
import html2text
import os
from urllib.parse import urlparse
from links import links
from time import sleep


h = html2text.HTML2Text()
h.ignore_links = False
h.ignore_images = True
h.ignore_emphasis = True
h.ignore_tables = False
h.body_width = 0
h.single_line_break = True

output_dir = "eora_cases_md"
os.makedirs(output_dir, exist_ok=True)


def extract_case_id(url):
    path = urlparse(url).path
    return path.split('/')[-1]


for url in links:
    sleep(1)
    try:
        case_id = extract_case_id(url)
        if not case_id:
            raise ValueError(f"Invalid URL format: {url}")

        print(f"Fetching: {url}")
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        md_content = h.handle(response.text)

        output_path = os.path.join(output_dir, f"{case_id}.md")
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(f"# Source URL: {url}\n\n")
            f.write(md_content)

        print(f"Saved: {output_path}")

    except requests.exceptions.RequestException as e:
        print(f"Failed to fetch {url}: {str(e)}")
    except Exception as e:
        print(f"Error processing {url}: {str(e)}")

print("\nProcessing complete!")