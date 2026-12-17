# Grocery Price Analytics System

A Python project that aims to help users track grocery prices from receipts, estimate changes in their personal grocery basket, and compare those changes with official U.S. CPI data.

## Features

- Extract receipt text using Tesseract OCR.
- Parse basic product-and-price lines from OCR text.
- Store purchases in SQLite.
- View saved purchase history in a Streamlit interface.
- Calculate percentage price changes for products with multiple dated purchases.
- Retrieve U.S. CPI series data from the Bureau of Labor Statistics (BLS) API.

> **Project status:** This is a starter implementation. Receipt layouts vary, so OCR parsing requires review and improvement. Personal inflation calculations are meaningful only when the same products have comparable quantities and purchase dates. The CPI helper retrieves source data but does not yet automatically align CPI periods with personal purchase history.

## Tech stack

Python, Tesseract OCR, Pandas, SQLite, Streamlit, Requests, BLS API.

## Setup

1. Install Python 3.10 or newer.
2. Install the Tesseract OCR application for your operating system and ensure it is on your PATH.
3. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   ```
   ```bash
   # Windows:
   venv\Scripts\activate
   ```
   ```bash
   # macOS/Linux:
   source venv/bin/activate
   ```
   

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Run the application:

   ```bash
   streamlit run app.py
   ```

## Database

The app creates `inflation_tracker.db` automatically on first run. The database is intentionally excluded from Git.

## Limitations and next steps

- Improve receipt parsing for different store formats and OCR errors.
- Add a review/edit workflow before saving extracted items.
- Capture purchase dates, package sizes, and units.
- Normalize prices by unit before comparing products.
- Add duplicate-import protection.
- Connect CPI observations to matching monthly periods and display a comparison chart.
- Expand test coverage for receipt parsing, database operations, and CPI integration.
- Add deployment configuration.

## Data and privacy

Do not commit real receipts, personal purchase records, API keys, or local database files. The `.gitignore` file excludes common local data files.

## Disclaimer

This project is for educational and informational purposes. Its personal price-change estimates are not an official inflation measure and should not be treated as a substitute for the BLS CPI.
