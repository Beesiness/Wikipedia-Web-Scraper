import requests
from bs4 import BeautifulSoup
import os
import time
import re

START_URL = "https://en.wikipedia.org/wiki/Chicken"
OUTPUT_DIR = "wikipedia_pages"
BASE_URL = "https://en.wikipedia.org"


def is_article_href(href) -> bool:
    return bool(href) and href.startswith('/wiki/') and ':' not in href and not href.startswith('#')
    # This function checks for wikipedia links with '/wiki/'
    # And checks for category links with ':' and in-page anchors with '#'


def get_article_links(soup: BeautifulSoup, limit=20) -> list:
    # Using 'bodyContent' tag to only grab the body of the wikipedia page
    content = soup.find('div', id='bodyContent')
    if not content:
        return []

    links = []
    seen = set()

    for paragraph in content.find_all('p'):
        # Skip links inside tables 
        if paragraph.find_parent('table'):
            continue

        # Gathering links
        for a in paragraph.find_all('a', href=True):
            href = a['href']

            if not is_article_href(href):
                continue

            full = BASE_URL + href #type: ignore <- Using this to avoid Pylance error here
            if full in seen:
                continue

            seen.add(full)
            links.append(full)

            if len(links) >= limit:
                return links    # Stopping when hitting 'limit' (20)

    return links


def grab_text(url, output_path):
    # Using a User-Agent header to mimic a browser and avoid potential blocking by Wikipedia : Provided from Copilot
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

    try:
        resp = requests.get(url, headers=headers)
    except Exception as reqFail:
        print(f"Request failed for {url}: {reqFail}")
        return False, None

    if resp.status_code != 200:
        print(f"Non-200 status {resp.status_code} for {url}")
        return False, None

    soup = BeautifulSoup(resp.text, 'html.parser')
    content = soup.find('div', id='bodyContent')
    if not content:
        return False, soup

    paragraphs = []     # Paragraphs list for printing to text files
    for p in content.find_all('p'):
        if p.find_parent('table'):
            continue        # Avoid content in Tables
        text = p.get_text().strip()
        if text:
            paragraphs.append(text)

    try:
        with open(output_path, 'w') as output:
            output.write('\n'.join(paragraphs)) # Newline between each paragraph
    except Exception as writeFail:
        print(f"Failed writing {output_path}: {writeFail}")
        return False, soup

    return True, soup


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    first_file = os.path.join(OUTPUT_DIR, '01_chicken.txt')
    ok, soup = grab_text(START_URL, first_file)

    if not ok or soup is None:
        print('Failed to fetch the start page; aborting.')
        return

    print('Saved start page: 01_chicken.txt')

    links = get_article_links(soup) 
    print(f'Found {len(links)} links to scrape')

    for i, link in enumerate(links, start=2):
        page_name = link.split('/wiki/')[-1]    # Extracting end of link for page name
        safe_name = re.sub(r'[^\w\-]', '_', page_name)  # Replacing non-alphanumeric chars for cleaned filename 
        out_path = os.path.join(OUTPUT_DIR, f"{i:02d}_{safe_name}.txt")     # Naming files based on index_safe_name

        print(f'[{i}/21] {link}')   # Debugging - Progress Statements
        grab_text(link, out_path)
        time.sleep(0.5)     # Sleeping between requests

    print(f"Done. Collected {len(links)+1} documents in {OUTPUT_DIR}/")     # Finish Statement


if __name__ == '__main__':
    main()