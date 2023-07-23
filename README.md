# Smart Portfolio Tracker

A FinTech Utility that creates a personalized daily briefing. It reads your local portfolio, fetches real-time prices using `yfinance`, scrapes relevant news, and uses AI to synthesize a 2-paragraph summary explaining *why* your holdings moved today.

## Features
- **yfinance Integration:** Efficiently pulls bulk real-time and historical ticker data.
- **Targeted News Scraping:** Gathers the top 3 latest headlines for each company in your portfolio.
- **AI Synthesis:** Connects the dots between news events (e.g., product launches, earnings) and portfolio valuation.

## Setup & Installation
1. Ensure Python 3.9+ is installed.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `portfolio.csv` file with columns `Ticker` and `Shares` (or the script will generate a mock one).
4. Set your environment variables in `.env`:
   ```text
   OPENAI_API_KEY=sk-...
   ```

## Usage
Run the pipeline via CLI:
```bash
python -m src.briefing_ai
```

> **LEGAL DISCLAIMER (READ CAREFULLY):** This tool is purely for educational purposes. It does not constitute financial advice. Market data may be delayed and AI models can hallucinate or misinterpret news. Do not make investment decisions based on this script.
