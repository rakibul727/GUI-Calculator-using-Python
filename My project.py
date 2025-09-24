import requests
from bs4 import BeautifulSoup


def scrape_bbc_headlines():
    url = "https://www.bbc.com/news"
    headers = {"User-Agent": "Mozilla/5.0"}

    response = requests.get(url, headers=headers)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    headlines = []

    for h in soup.select("h2"):  # BBC headlines are often in h2
        text = h.get_text(strip=True)
        if text and len(text) > 30:  # filter out short junk
            headlines.append(text)

    return headlines


if __name__ == "__main__":
    for headline in scrape_bbc_headlines()[:10]:
        print(headline)

import requests
from bs4 import BeautifulSoup


def scrape_bbc_headlines():
    url = "https://www.bbc.com/news"
    headers = {"User-Agent": "Mozilla/5.0"}

    response = requests.get(url, headers=headers)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    headlines = []
    for h in soup.select("h2"):  # BBC headlines are often in h2
        text = h.get_text(strip=True)
        if text and len(text) > 30:  # filter out short junk
            headlines.append(text)

    return headlines


if __name__ == "__main__":
    for headline in scrape_bbc_headlines()[:10]:
        print(headline)

import requests
from bs4 import BeautifulSoup


def scrape_bbc_headlines():
    url = "https://www.bbc.com/news"
    headers = {"User-Agent": "Mozilla/5.0"}

    response = requests.get(url, headers=headers)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    headlines = []
    for h in soup.select("h2"):  # BBC headlines are often in h2
        text = h.get_text(strip=True)
        if text and len(text) > 30:  # filter out short junk
            headlines.append(text)

    return headlines


if __name__ == "__main__":
    for headline in scrape_bbc_headlines()[:10]:
        print(headline)
