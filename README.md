# Smart Portfolio Tracker: Daily Briefing Sketch

A Python sketch: read local holdings, fetch bulk prices, collect headlines, and draft a two paragraph daily briefing.

Write-up with honest limits: https://muhammadrauf.com/smart-portfolio-tracker-daily-briefing/

## Honest scope first

This is a layout and prompt sketch, not a trustworthy tracker yet. Real news, labelled prices, and failure refusal need building before any briefing is relied on. This tool is educational only and is not financial advice.

- The news module never scrapes. It imports a web library and parser, sets a browser user agent, prints that it is scraping, and returns three invented headlines each for AAPL, MSFT, and TSLA, with a repeated generic sentence for other tickers. Nothing labels them as sample data, and there is no source, date, or link.
- Prices are the last close from a bulk download, printed as real time with no timestamp, exchange, currency, previous close, or day change.
- Any price error returns exactly 100.0 dollars for every ticker, unlabelled in the briefing. One bad symbol replaces every price.
- If portfolio.csv is missing, sample holdings (AAPL 10, MSFT 5, TSLA 20) are created and saved, then reused as if they were user holdings.
- The portfolio file is not validated: columns, numeric shares, negatives, duplicates, cost basis, cash, dividends, splits, fees, tax lots, and currency are all unhandled.
- The model client is constructed before the key check, so construction can raise before the labelled mock briefing runs. The prompt casts the model as an expert financial advisor despite the README disclaimer, asks why the portfolio moved without giving day change, and holdings are sent to a third party with no privacy note.
- Hardcoded old model, no timeout, retry, cost cap, or reply checks. A model error is printed as the briefing.
- The web library used by the news module and the test runner are missing from requirements, dependencies are unpinned, and the single test calls live market data and would pass on the fictional 100 dollar fallback.
- The requirements document contains a backdating commit strategy. It was not followed: dates in the release and changelog are labelled honestly.

## What is in the code

- Market data: bulk download, last close per ticker, fictional fallback on error.
- News scraper: currently returns invented headlines, no request is made.
- Briefing: command line entry point, holdings plus headlines into one model prompt.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Smart-Portfolio-Tracker.git
cd Smart-Portfolio-Tracker
pip install -r requirements.txt
python -m src.briefing_ai
```

Create portfolio.csv with Ticker and Shares columns yourself. Do not rely on the auto created sample holdings.

## Configuration

Environment variable names referenced by the code:

- `OPENAI_API_KEY`

Use placeholders only in documentation, never a real secret or key. Holdings in the prompt leave your machine when a key is set.

## Testing

The test calls live market data for one ticker and checks a float returns, which the fictional fallback also satisfies. Before real use, add recorded data tests for price failure, empty data, bad tickers, portfolio validation, headline provenance, and briefing refusal. Pytest and the web library must be added to requirements first.

Market data, dependencies, and the model were not run in the 27 December 2026 check. This README is based on a static trace of the committed source.

## Build order

1. Real news with publisher, date, link, deduplication, and briefing window. Label sample mode in the output.
2. Labelled prices with timestamp, currency, previous close, and day change. Missing price means marked missing or no report, never a round number.
3. Portfolio validation, no silent sample holdings, cost basis, cash, dividends, currency.
4. Reporter prompt with citations, fact separated from explanation, no advisor role, no invented numbers.
5. Model guards, privacy note, loud failure with failure exit codes.
6. Pinned dependencies, complete requirements, recorded data tests.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Sample data must always be labelled as sample, and price failure must never invent a value.

## License

MIT, see [LICENSE](LICENSE).
