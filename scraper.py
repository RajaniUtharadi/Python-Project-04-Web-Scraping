
import requests
from bs4 import BeautifulSoup
import json
import time
from collections import Counter
from urllib.parse import urljoin

# Website details
BASE_URL = "https://quotes.toscrape.com/"
HEADERS = {
    "User-Agent": "StudentLearningProject/1.0 (Educational Web Scraper)"
}

# HTML selectors
QUOTE_SELECTOR = "div.quote"
TEXT_SELECTOR = "span.text"
AUTHOR_SELECTOR = "small.author"
TAGS_SELECTOR = "div.tags a.tag"
NEXT_SELECTOR = "li.next a"

def fetch_page(url):
    """Fetch HTML content from a webpage."""
    response = requests.get(
        url,
        headers=HEADERS,
        timeout=10
    )

    response.raise_for_status()

    return BeautifulSoup(response.text, "html.parser")


def scrape_quotes():
    """Extract quotes from all available pages."""
    all_quotes = []
    current_url = BASE_URL

    while current_url:
        try:
            print("Scraping:", current_url)

            soup = fetch_page(current_url)

            quote_blocks = soup.select(QUOTE_SELECTOR)

            for block in quote_blocks:
                text_element = block.select_one(TEXT_SELECTOR)
                author_element = block.select_one(AUTHOR_SELECTOR)

                # Check elements before extracting text
                if text_element is None or author_element is None:
                    continue

                quote_data = {
                    "quote": text_element.get_text(strip=True),
                    "author": author_element.get_text(strip=True),
                    "tags": [
                        tag.get_text(strip=True)
                        for tag in block.select(TAGS_SELECTOR)
                    ]
                }

                all_quotes.append(quote_data)

            # Find the next page
            next_link = soup.select_one(NEXT_SELECTOR)

            if next_link and next_link.get("href"):
                current_url = urljoin(
                    current_url,
                    next_link["href"]
                )
                time.sleep(1)
            else:
                current_url = None

        except requests.RequestException as error:
            print("Request error:", error)
            break

    return all_quotes


def save_json(quotes):
    """Save quotes in JSON format."""
    with open("quotes.json", "w", encoding="utf-8") as file:
        json.dump(
            quotes,
            file,
            indent=2,
            ensure_ascii=False
        )

    print("quotes.json saved successfully!")


def save_text(quotes):
    """Save quotes in readable text format."""
    with open("quotes.txt", "w", encoding="utf-8") as file:
        for number, item in enumerate(quotes, start=1):
            file.write(f"Quote {number}\n")
            file.write(f"Quote: {item['quote']}\n")
            file.write(f"Author: {item['author']}\n")
            file.write(f"Tags: {', '.join(item['tags'])}\n")
            file.write("-" * 60 + "\n")

    print("quotes.txt saved successfully!")


def print_summary(quotes):
    """Display a summary of scraped quotes."""
    print("\n========== SCRAPING SUMMARY ==========")

    print("Total quotes:", len(quotes))

    if not quotes:
        print("No quotes were collected.")
        return

    author_counts = Counter(
        item["author"] for item in quotes
    )

    tag_counts = Counter(
        tag
        for item in quotes
        for tag in item["tags"]
    )

    most_quoted_author = author_counts.most_common(1)[0]
    most_common_tag = tag_counts.most_common(1)

    print("Most quoted author:", most_quoted_author[0])
    print("Quotes by this author:", most_quoted_author[1])

    if most_common_tag:
        print("Most common tag:", most_common_tag[0][0])
        print("Tag frequency:", most_common_tag[0][1])
    else:
        print("No tags found.")

    print("======================================")


def main():
    print("PERSONAL WEB SCRAPER")
    print("=" * 40)

    quotes = scrape_quotes()

    save_json(quotes)
    save_text(quotes)
    print_summary(quotes)


if __name__ == "__main__":
    main()
