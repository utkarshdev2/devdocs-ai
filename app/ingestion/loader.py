from dataclasses import dataclass
from urllib.parse import urlparse

import httpx
import re
from bs4 import BeautifulSoup

@dataclass
class Document:
    '''Represents one downloaded documentation page'''

    title: str
    url: str
    content: str

def load_document(url: str) -> Document:
    '''Download a documentation page and extract its readable content'''

    #parse and validate url
    parsed_url = urlparse(url)

    if parsed_url.scheme not in {'http', 'https'} or not parsed_url.netloc:
        raise ValueError(f"Invalid URL: {url}")

    #get html page
    response = httpx.get(
        url,
        timeout=30.0,
        follow_redirects= True,
        headers={"User-Agent": "DevDocsAI/1.0"},
    )
    response.raise_for_status()

    #parse HTML
    soup = BeautifulSoup(response.text, "html.parser")

    #Remove elements that don't have documentation
    for element in soup(
        ["script", "style", "nav", "footer", "header", "noscript"]
    ):
        element.decompose()
    for anchor in soup.find_all("a", class_="headerlink"):
        anchor.decompose()

    #Main docs content
    main_content = (
        soup.find("main")
        or soup.find("article")
        or soup.body
        or soup
    )

    #Extract title
    title_tag = soup.find("title")
    title = title_tag.get_text(" ", strip=True) if title_tag else url

    #Extract readable text
    raw_text = main_content.get_text(separator="\n", strip=True)

    # Strip leftover terminal styling tags 
    cleaned_text = re.sub(
        r"</?(?:font|span|u|b)\b[^>]*>",
        "",
        raw_text,
        flags=re.IGNORECASE | re.DOTALL,
    )

    #Clean up any broken whitespace/newlines left behind
    content = re.sub(r"\n{3,}", "\n\n", cleaned_text).strip()

    if not content:
        raise ValueError(f"No readable content found at {url}")

    return Document(
        title=title,
        url=url,
        content=content,
    )

if __name__ == "__main__":
    test_url = "https://fastapi.tiangolo.com/tutorial/"

    document = load_document(test_url)

    print("Title:", document.title)
    print("URL:", document.url)
    print("Extracted characters:", len(document.content))
    print("\nContent preview:\n")
    print(document.content[:1500])