import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

class FinancialAI_Agent:
    def __init__(self, symbol):
        self.symbol = symbol
        self.data = self.fetch_data()

    def fetch_data(self):
        print(f"Fetching data for {self.symbol}...")
        return yf.download(self.symbol, period="6mo", interval="1d")

    def compute_indicators(self):
        self.data["SMA_20"] = self.data["Close"].rolling(window=20).mean()
        self.data["SMA_50"] = self.data["Close"].rolling(window=50).mean()
        self.data["Volatility"] = self.data["Close"].rolling(window=20).std()

    def make_decision(self):
        latest = self.data.iloc[-1]
        # Ensure scalar values
        close_value = latest["Close"]
        sma_20 = latest["SMA_20"]
        sma_50 = latest["SMA_50"]
        volatility = latest["Volatility"]

        # Convert to float if they are Series
        if isinstance(close_value, (pd.Series, np.ndarray)):
            close_value = close_value.item()
        if isinstance(sma_20, (pd.Series, np.ndarray)):
            sma_20 = sma_20.item()
        if isinstance(sma_50, (pd.Series, np.ndarray)):
            sma_50 = sma_50.item()
        if isinstance(volatility, (pd.Series, np.ndarray)):
            volatility = volatility.item()

        print(f"\n--- Analysis for {self.symbol} ---")
        print(f"Latest Close: {close_value:.2f}")
        print(f"SMA 20: {sma_20:.2f}, SMA 50: {sma_50:.2f}")
        print(f"Volatility (20d): {volatility:.2f}")
        
        if sma_20 > sma_50 and volatility < 5:
            return "Buy"
        elif sma_20 < sma_50:
            return "Sell"
        else:
            return "Hold"
        
    def plot_data(self):
        self.data[["Close", "SMA_20", "SMA_50"]].plot(figsize=(10,5), title=f"{self.symbol} Price & SMA")
        plt.show()

agent = FinancialAI_Agent("AAPL")
agent.compute_indicators()
decision = agent.make_decision()
print(f"\n  Agent Decision: {decision}")
agent.plot_data()