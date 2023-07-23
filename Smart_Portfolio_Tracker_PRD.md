# Product Requirements Document (PRD)

**Project Title:** Smart Portfolio Tracker
**Category:** Python - Advanced Scrapers & Automation
**Target Audience:** Investors, Finance Hobbyists.

## 1. Executive Summary & Objective
A personalized daily briefing. The "Smart Portfolio Tracker" reads a user's holdings from a local `portfolio.csv` file. It then fetches real-time ticker prices (via Yahoo Finance API/`yfinance`) and scrapes the top 3 news articles for each held company. The AI synthesizes this data into a 2-paragraph daily briefing explaining *why* the portfolio moved today.

## 2. Core Features & Capabilities
- **yfinance Integration:** Pulls reliable, historical, and real-time market data without needing expensive API keys.
- **Targeted Scraping:** Uses the ticker symbols to find relevant recent news articles (e.g., searching Yahoo Finance news feeds).
- **AI Synthesis:** Connects the dots (e.g., "AAPL dropped 2% today, likely due to the scraped news article mentioning lower iPhone sales in China").

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Financial Analysis & Reporting.
- **Dependencies:** `yfinance`, `pandas`, `beautifulsoup4`, `openai`, `python-dotenv`.

### 3.1 Required Directory Structure
```text
Smart_Portfolio_Tracker/
├── Smart_Portfolio_Tracker_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── market_data.py
│   ├── news_scraper.py
│   └── briefing_ai.py
└── tests/
    ├── __init__.py
    └── test_portfolio.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "FinTech Utility" style. Emphasizes that this is not financial advice.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Init Smart Portfolio Tracker`.
  - **Commit 2:** Message: `Integrate yfinance for ticker price fetching`.
  - **Commit 3:** Message: `Add news scraping and LLM daily briefing generation`.

## 5. Security & Edge Cases
- **Rate Limiting:** `yfinance` is prone to rate limits if queried too aggressively. The script should pull prices in bulk (`yf.download('AAPL MSFT TSLA')`) rather than looping through individual tickers.
