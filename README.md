# Python Web Scraper → CSV (Configurable)

A configurable web scraper using Requests + BeautifulSoup that extracts structured data and exports to CSV.

## Features
- CSS-selector based extraction
- Pagination support
- Polite delay between requests
- CSV export

## Quick Start (Windows)
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python run_scraper.py --config configs/quotes_toscrape.yaml