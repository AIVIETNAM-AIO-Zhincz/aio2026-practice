"""
AIO2026 M01W04 - NLP text collection (web scraping) — 24/06/2026

Collect input text for the NLP pipeline with requests + BeautifulSoup
(scraping dantri.com.vn news). This is step 0 of any real NLP project.

Note: respect robots.txt, set a User-Agent and add a delay when scraping many pages.
If the site's HTML structure changes, the selectors (class_=...) need updating.
"""

from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "test"}
TIMEOUT = 10


def get_link_dantri(url: str) -> list[str]:
    """Get the article URLs from a dantri category page."""
    html = requests.get(url, headers=HEADERS, timeout=TIMEOUT).text
    soup = BeautifulSoup(html, "html.parser")

    urls: list[str] = []
    div = soup.find(class_="article list")
    if div is None:
        return urls
    for article in div.find_all(class_="article-item"):
        thumb = article.find(class_="article-thumb")
        a_tag = thumb.find("a", href=True) if thumb else None
        if a_tag:
            urls.append(urljoin(url, a_tag["href"]))  # make it an absolute URL
    return urls


def get_content_dantri(url: str) -> str:
    """Get the text content (the <p> tags) of one dantri article."""
    html = requests.get(url, headers=HEADERS, timeout=TIMEOUT).text
    soup = BeautifulSoup(html, "html.parser")

    div_tag = soup.find(class_="singular-content")
    if div_tag is None:
        return ""
    article: list[str] = []
    for p_tag in div_tag.find_all("p"):
        article.extend(p_tag.stripped_strings)  # strip extra whitespace
    return " ".join(article)


if __name__ == "__main__":
    links = get_link_dantri("https://dantri.com.vn/kinh-doanh/trang-2.htm")
    print(f"Found {len(links)} links")  # ~20 links
    if links:
        text = get_content_dantri(links[0])
        print(text[:300], "...")  # first 300 characters of the first article
