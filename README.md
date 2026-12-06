# Project 04 – Web Scraping with Python

## Project Description
This project is a Python-based web scraper that collects quotes, authors, and tags from a practice website using the Requests and BeautifulSoup libraries.

## Website Used
https://quotes.toscrape.com/

This website is specifically designed for practising web scraping.

## Technologies Used
- Python
- Requests
- BeautifulSoup
- JSON
- HTML parsing
- VS Code

## Features
1. Fetches webpage content using HTTP requests.
2. Parses HTML using BeautifulSoup.
3. Extracts quotes, authors, and tags.
4. Scrapes multiple pages.
5. Uses a one-second delay between page requests.
6. Handles HTTP request errors.
7. Saves extracted information in JSON format.
8. Creates a readable text file.
9. Displays a summary of the collected data.

## Project Files
- `scraper.py` – Main Python scraping program.
- `quotes.json` – Extracted quote records in JSON format.
- `quotes.txt` – Quotes in readable text format.
- `README.md` – Project documentation.

## How to Run

Install the required libraries:

```bash
pip install requests beautifulsoup4
```

Run the program:

```bash
python scraper.py
```

## Scraping Results
- Total quotes extracted: 100
- Total pages scraped: 10
- Most quoted author: Albert Einstein
- Most common tag: love

## Source Permission and Polite Scraping
I selected Quotes to Scrape because it is a practice website built for learning web scraping.

I used the website for its intended educational purpose. The scraper:
- Uses a descriptive User-Agent.
- Sets a request timeout.
- Waits one second between page requests.
- Does not collect personal information or access login