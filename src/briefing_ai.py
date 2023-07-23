import os
import argparse
import pandas as pd
from openai import OpenAI
from dotenv import load_dotenv
from src.market_data import MarketData
from src.news_scraper import NewsScraper

load_dotenv()

class BriefingAI:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def generate_briefing(self, portfolio_data, market_data, news_data):
        if not self.client.api_key:
            return "Mock Briefing: Your portfolio is doing fine. No API key found to generate real insights."
            
        context = "Portfolio Holdings:\n"
        for _, row in portfolio_data.iterrows():
            ticker = row['Ticker']
            shares = row['Shares']
            price = market_data.get(ticker, 0.0)
            val = shares * price
            context += f"- {ticker}: {shares} shares @ ${price:.2f} (Total: ${val:.2f})\n"
            
        context += "\nRecent News:\n"
        for ticker, headlines in news_data.items():
            context += f"{ticker}:\n"
            for h in headlines:
                context += f" - {h}\n"
                
        prompt = f"""
        You are an expert financial advisor. Review the following portfolio holdings and recent news.
        Write a concise, 2-paragraph daily briefing for the investor.
        Explain *why* their portfolio might be moving today based on the news, connecting specific headlines to the holdings.
        
        Context:
        {context}
        
        Briefing:
        """
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.4
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            return f"Error generating briefing: {e}"

def generate_mock_portfolio():
    df = pd.DataFrame({
        "Ticker": ["AAPL", "MSFT", "TSLA"],
        "Shares": [10, 5, 20]
    })
    df.to_csv("portfolio.csv", index=False)
    return df

def main():
    if not os.path.exists("portfolio.csv"):
        print("portfolio.csv not found. Creating a mock portfolio...")
        portfolio = generate_mock_portfolio()
    else:
        portfolio = pd.read_csv("portfolio.csv")
        
    tickers = portfolio['Ticker'].tolist()
    
    market = MarketData()
    prices = market.fetch_prices(tickers)
    
    scraper = NewsScraper()
    news = {}
    for t in tickers:
        news[t] = scraper.fetch_news(t)
        
    print("\nGenerating AI Daily Briefing...")
    ai = BriefingAI()
    briefing = ai.generate_briefing(portfolio, prices, news)
    
    print("\n================== DAILY PORTFOLIO BRIEFING ==================")
    print(briefing)
    print("==============================================================")

if __name__ == "__main__":
    main()
