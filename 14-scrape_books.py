"""Scrape book data from books.toscrape.com into CSV and Excel.

books.toscrape.com is a practice site built for learning web scraping.
This script is polite: it identifies itself, waits between requests,
and stops on any error status.

Usage:
    python scrape_books.py              # first 3 pages (60 books)
    python scrape_books.py --pages 5    # first 5 pages
"""
import argparse
import re
import time
from pathlib import Path

import pandas as pd
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"
HEADERS = {"User-Agent": "learning-scraper/1.0 (portfolio demo)"}
DELAY_SECONDS = 1
RATINGS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def parse_page(html):
    """Return a list of dicts, one per book on the page."""
    soup = BeautifulSoup(html, "lxml")
    books = []
    for card in soup.select("article.product_pod"):
        title = card.h3.a["title"]
        price_text = card.select_one("p.price_color").get_text()
        price = float(re.sub(r"[^0-9.]", "", price_text))      # "£51.77" -> 51.77
        rating_word = card.select_one("p.star-rating")["class"][1]
        in_stock = "In stock" in card.select_one("p.availability").get_text()
        books.append({
            "title": title.strip(),
            "price_gbp": price,
            "rating": RATINGS.get(rating_word),
            "in_stock": in_stock,
            "link": "https://books.toscrape.com/catalogue/" + card.h3.a["href"],
        })
    return books


def scrape(pages):
    all_books = []
    for page in range(1, pages + 1):
        url = BASE_URL.format(page)
        response = requests.get(url, headers=HEADERS, timeout=15)
        response.raise_for_status()          # stop on 404, 500, ...
        books = parse_page(response.text)
        print(f"Page {page}: {len(books)} books")
        all_books.extend(books)
        time.sleep(DELAY_SECONDS)            # be polite to the server
    return all_books


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pages", type=int, default=3, help="number of pages to scrape")
    args = parser.parse_args()

    df = pd.DataFrame(scrape(args.pages)).drop_duplicates(subset="link")

    # Quick quality checks before saving
    assert df["title"].notna().all(), "found a book without a title"
    assert (df["price_gbp"] > 0).all(), "found a non-positive price"
    assert df["rating"].between(1, 5).all(), "found a rating outside 1-5"

    out = Path("output")
    out.mkdir(exist_ok=True)
    df.to_csv(out / "books.csv", index=False, encoding="utf-8-sig")
    df.to_excel(out / "books.xlsx", index=False)

    print(f"\nSaved {len(df)} books to output/books.csv and output/books.xlsx")
    print(f"Average price: {df['price_gbp'].mean():.2f} GBP")
    print(f"Books rated 5 stars: {(df['rating'] == 5).sum()}")


if __name__ == "__main__":
    main()
