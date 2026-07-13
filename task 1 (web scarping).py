"""
Task 1: Web Scraping - CodeAlpha Internship
--------------------------------------------
Scrapes quotes, authors, and tags from quotes.toscrape.com
(a site built for practicing web scraping) and saves them
into a clean CSV dataset.

Libraries used: requests (fetch pages), BeautifulSoup (parse HTML), csv (save data)
"""

import requests
from bs4 import BeautifulSoup
import csv
import time

BASE_URL = "https://quotes.toscrape.com"

def scrape_all_pages():
    """Loop through every page of the site and collect quote data."""
    all_data = []
    url = BASE_URL + "/page/1/"
    page_num = 1

    while url:
        print(f"Scraping page {page_num}: {url}")
        response = requests.get(url)

        # Always check the request succeeded before parsing
        if response.status_code != 200:
            print(f"Failed to fetch {url} (status {response.status_code})")
            break

        soup = BeautifulSoup(response.text, "html.parser")

        # Each quote is inside a <div class="quote"> block
        quote_blocks = soup.find_all("div", class_="quote")

        for block in quote_blocks:
            text = block.find("span", class_="text").get_text(strip=True)
            author = block.find("small", class_="author").get_text(strip=True)
            tags = [tag.get_text(strip=True) for tag in block.find_all("a", class_="tag")]

            all_data.append({
                "quote": text,
                "author": author,
                "tags": ", ".join(tags)
            })

        # Handle navigation: find the "Next" button, if it exists
        next_btn = soup.find("li", class_="next")
        if next_btn:
            next_href = next_btn.find("a")["href"]
            url = BASE_URL + next_href
            page_num += 1
            time.sleep(1)  # be polite - don't hammer the server with requests
        else:
            url = None  # no more pages, stop the loop

    return all_data


def save_to_csv(data, filename="quotes_dataset.csv"):
    """Save the collected data into a CSV file."""
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["quote", "author", "tags"])
        writer.writeheader()
        writer.writerows(data)
    print(f"\nSaved {len(data)} records to {filename}")


if __name__ == "__main__":
    dataset = scrape_all_pages()
    save_to_csv(dataset)
