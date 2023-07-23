import pytest
from src.market_data import MarketData

def test_market_data():
    md = MarketData()
    res = md.fetch_prices(["AAPL"])
    assert "AAPL" in res
    assert isinstance(res["AAPL"], float)
