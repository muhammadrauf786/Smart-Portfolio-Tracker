import yfinance as yf
import pandas as pd

class MarketData:
    def __init__(self):
        pass

    def fetch_prices(self, tickers):
        print(f"Fetching real-time market data for: {', '.join(tickers)}")
        try:
            data = yf.download(tickers, period="1d", group_by="ticker", auto_adjust=True, prepost=True)
            results = {}
            for ticker in tickers:
                if len(tickers) == 1:
                    price = data['Close'].iloc[-1]
                else:
                    price = data[ticker]['Close'].iloc[-1]
                results[ticker] = float(price)
            return results
        except Exception as e:
            print(f"Error fetching market data: {e}")
            return {t: 100.0 for t in tickers}
