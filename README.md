## crypto-news-scraper

A Python-based scraper that collects the latest cryptocurrency news headlines from CoinDesk using browser automation.

This project was built as a learning exercise to understand browser-based scraping, page traversal, and exporting structured data to CSV files.

---------------------------------------------------------------------------------------------------------------

## What this project does

The program navigates CoinDesk similarly to how a real user would browse the site.

It allows the user to:
- Load the CoinDesk homepage
- Navigate to the latest crypto news section
- Extract recent news headlines and metadata
- Save the collected data to a CSV file

All scraping is done using a real browser session via Playwright.

---------------------------------------------------------------------------------------------------------------

## How it works (high level)

1. A browser session is started using Playwright.
2. The CoinDesk homepage is loaded.
3. The latest crypto news section is accessed.
4. Individual news items are extracted.
5. Headline text, descriptions, timestamps, and links are collected.
6. The extracted data is written to a CSV file.
7. The browser session is closed.

---------------------------------------------------------------------------------------------------------------

## Project structure
```
crypto-news-scraper/
├── src/
│ ├── browser.py      # Browser lifecycle and page navigation
│ ├── headline.py     # Locates and navigates to the latest news section
│ ├── news_scraper.py # Extracts news content from CoinDesk pages
│ ├── csvwriter.py    # Writes extracted data to CSV
│
├── main.py           # Entry point and scraping flow controller
├── requirements.txt
├── .gitignore
├── README.md
```
---------------------------------------------------------------------------------------------------------------

## File explanations

## `main.py`
This is the main entry point of the program.

It is responsible for:
- Starting and stopping the browser
- Navigating between pages
- Coordinating scraping steps
- Passing extracted data to the CSV writer

---------------------------------------------------------------------------------------------------------------

## `src/browser.py`
Handles browser automation.

This file:
- Starts the Playwright browser
- Creates and manages browser contexts
- Opens new pages
- Closes browser resources cleanly

---------------------------------------------------------------------------------------------------------------

## `src/headline.py`
Handles locating the latest crypto news section.

This file:
- Finds the link to CoinDesk’s latest crypto news
- Returns the URL needed for further scraping

---------------------------------------------------------------------------------------------------------------

## `src/news_scraper.py`
Extracts news content from the latest crypto news page.

This includes:
- News titles
- Headlines
- Descriptions
- Time metadata
- Article links

The extracted information is structured into lists for CSV writing.

---------------------------------------------------------------------------------------------------------------

## `src/csvwriter.py`
Handles writing scraped data to a CSV file.

This file:
- Ensures the output directory exists
- Defines CSV headers
- Writes each news entry as a row
- Includes safety checks to prevent index errors

---------------------------------------------------------------------------------------------------------------

## Installation / Process

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/crypto-news-scraper.git
cd crypto-news-scraper
```
2. Install dependencies:
```
pip install playwright
playwright install
```
3. Run the program:
```
python main.py
```

---------------------------------------------------------------------------------------------------------------

## Output: 

• Extracted crypto news is saved to a CSV file.
• Each run overwrites the previous output file unless modified.
• The CSV contains labeled columns for each extracted field.

---------------------------------------------------------------------------------------------------------------

## Notes and limitations:

• This project uses synchronous browser automation.
• It is not optimized for high-frequency scraping.
• CoinDesk page structure may change over time, which could require selector updates.
• This project is intended for educational purposes only.

---------------------------------------------------------------------------------------------------------------

License:

This project is provided for educational use.
