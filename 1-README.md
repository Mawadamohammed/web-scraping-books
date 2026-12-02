# Web Scraping to CSV and Excel: Books Demo

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![requests](https://img.shields.io/badge/requests-HTTP-2C5BB4)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-HTML%20parsing-4B8BBE)
![pandas](https://img.shields.io/badge/pandas-export-150458?logo=pandas&logoColor=white)

A small Python scraper that collects book data from a website and saves it as clean CSV and Excel files.

The target is [books.toscrape.com](https://books.toscrape.com), a practice site made for learning web scraping. The books and prices are fictional demo data.

## Overview
Many small gigs ask for "collect this data from a website into a spreadsheet". This project shows the full flow: download pages, extract fields, clean them, check the result, and export.

## Features
- Scrapes title, price, star rating, stock status and link for every book
- Cleans values: `£51.77` becomes the number `51.77`, `Three` becomes `3`
- Polite scraping: identifies itself, waits 1 second between pages, stops on any error status
- Removes duplicates and runs quality checks before saving (no empty titles, positive prices, ratings from 1 to 5)
- Exports to `output/books.csv` (opens correctly in Excel) and `output/books.xlsx`
- Choose how many pages to scrape from the command line

## Sample output
```
Page 1: 20 books
Page 2: 20 books
Page 3: 20 books

Saved 60 books to output/books.csv and output/books.xlsx
Average price: 35.00 GBP
Books rated 5 stars: 14
```

| title | price_gbp | rating | in_stock | link |
|---|---|---|---|---|
| A Light in the Attic | 51.77 | 3 | True | https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html |
| Tipping the Velvet | 53.74 | 1 | True | https://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html |
| Soumission | 50.1 | 1 | True | https://books.toscrape.com/catalogue/soumission_998/index.html |

## Installation
```bash
git clone https://github.com/Mawadamohammed/web-scraping-books.git
cd web-scraping-books
pip install -r requirements.txt
```

## Usage
```bash
python scrape_books.py              # first 3 pages (60 books)
python scrape_books.py --pages 5    # first 5 pages
```

## Tech stack
Python, requests, BeautifulSoup (lxml parser), pandas, openpyxl.

## Project structure
```
web-scraping-books/
├── scrape_books.py    # the scraper
├── requirements.txt
└── README.md
```
`output/` is created when you run the script.

## Responsible scraping
Only scrape sites that allow it. Check a site's terms of use and `robots.txt` first, keep your request rate low, and never collect private or personal data. This demo uses a site built for practice.

## Limits
- Written for this site's HTML. Another site needs different selectors.
- Does not handle pages that load data with JavaScript (that needs a browser tool).
