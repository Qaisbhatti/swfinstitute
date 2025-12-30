# SWF Institute

Sovereign Wealth Fund Institute data.

## What this is

Python scraper that collects structured data from **SWF Institute**. Pages are fetched, parsed, and written to a JSON/CSV dataset.

## Script

- `sample_produce.py` — entry point.

Run:

```bash
python sample_produce.py
```

You may need to `pip install` the libraries the script imports (requests / httpx / playwright / selenium / pandas / beautifulsoup4 — see the top of the script).

## Data

- `swfinstitute_data.json` — scraped output (~0.8 MB).

## Status

Personal scraping project. Code is provided as-is.

## Notes

- This project was written for educational purposes.
- Respect the target site's `robots.txt` and terms of service before re-running.
