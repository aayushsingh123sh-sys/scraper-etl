# E-Commerce Price Tracker 🕵️‍♂️

## Project Overview
This is an automated ETL pipeline that scrapes product data from e-commerce websites to track price changes over time.

## How it Works
1. **Extract:** Python (`Requests` + `BeautifulSoup`) visits product pages.
2. **Transform:** Cleans currency symbols and timestamps the data.
3. **Load:** Appends the data to a SQLite database (`prices.db`).
4. **Scale:** Iterates through a list of target URLs automatically.

## Tech Stack
* **Python**
* **BeautifulSoup4** (Web Scraping)
* **Pandas** (Data Transformation)
* **SQLAlchemy** (Database Management)