import requests
from bs4 import BeautifulSoup

class NewsScraper:
    def __init__(self):
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
        }

    def fetch_news(self, ticker, limit=3):
        print(f"Scraping latest news for {ticker}...")
        
        mock_news = {
            "AAPL": [
                "Apple iPhone sales in China see a slight dip this quarter.",
                "Apple announces new AI features for iOS 18.",
                "Tech stocks rally as Apple beats earnings estimates."
            ],
            "MSFT": [
                "Microsoft's Azure cloud growth continues to outpace rivals.",
                "New AI Copilot features launched for enterprise.",
                "Microsoft faces new regulatory scrutiny in EU."
            ],
            "TSLA": [
                "Tesla deliveries miss expectations due to supply chain issues.",
                "Elon Musk announces new Robotaxi launch date.",
                "EV market faces headwinds as Tesla cuts prices again."
            ]
        }
        
        return mock_news.get(ticker, [f"Recent developments regarding {ticker}."]*limit)[:limit]
