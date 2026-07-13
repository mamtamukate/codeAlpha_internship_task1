# 🕸️ Web Scraping — Quotes Dataset

A Python web scraper built as part of the **CodeAlpha Internship** that extracts quotes, authors, and tags from [quotes.toscrape.com](https://quotes.toscrape.com) — a site designed for practicing web scraping — and saves the results into a clean CSV dataset.

## 📋 Overview

This script:
- Crawls every page of the site by following the "Next" pagination link
- Extracts the quote text, author name, and associated tags from each quote block
- Adds a polite delay between requests to avoid overloading the server
- Saves all collected data into a structured `quotes_dataset.csv` file

## 🛠️ Built With

- [Requests](https://docs.python-requests.org/) — for fetching web pages
- [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/) — for parsing HTML
- `csv` — for writing the dataset (Python standard library)

## 📦 Installation

Clone the repository and install the required dependencies:

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
pip install requests beautifulsoup4
```

## ▶️ Usage

Run the script directly:

```bash
python "task 1 (web scarping).py"
```

The script will print progress as it scrapes each page, and once finished, it will save the collected data to `quotes_dataset.csv` in the same directory.

## 📊 Output

The generated CSV file contains the following columns:

| Column   | Description                                  |
|----------|-----------------------------------------------|
| `quote`  | The full text of the quote                    |
| `author` | The name of the person who said/wrote it      |
| `tags`   | Comma-separated tags associated with the quote|

## 📁 Project Structure

```
.
├── task 1 (web scarping).py   # Main scraper script
├── quotes_dataset.csv         # Generated dataset (after running)
└── README.md
```

## ⚠️ Notes

- The scraper targets `quotes.toscrape.com`, a website explicitly built for scraping practice — always check a site's `robots.txt` and terms of service before scraping real-world sites.
- A 1-second delay is added between page requests to be respectful of the server.

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🙋 Author

Created as part of the **CodeAlpha Internship** program.
