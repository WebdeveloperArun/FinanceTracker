import pandas as pd
import yfinance as yf

class PortfolioAnalyzer:

    def __init__(self, file: str):
        self.file = file
        self.df = pd.read_excel(file)
        self.prices = {}

    def get_prices(self, tickers):
        tickers = [t for t in tickers if t]
        if not tickers:
            return {}

        data = yf.download(tickers, period="1d", interval="1m", auto_adjust=False, progress=False, prepost=True, timeout=10)
        
        prices = {}

        if data.empty:
            print("No price data fetched. Check ticker symbols.")
            return {}

        if isinstance(data.columns, pd.MultiIndex):
            for t in tickers:
                try:
                    prices[t] = round(data["Close", t].dropna().iloc[-1], 2)
                except Exception as e:
                    print(f"⚠ Error fetching price for {t}: {e}")
                    prices[t] = None
        else:
            prices[tickers[0]] = round(data["Close"].iloc[-1], 2)

        
        return prices

    def analyze(self):

        df = self.df

        required = ["US Market Stock", "Target Value", "Investment value"]
        for col in required:
            if col not in df.columns:
                raise ValueError(f"Missing column: {col}")

        df["US Market Stock"] = df["US Market Stock"].astype(str).str.strip().str.upper()
        df["Target Value"] = pd.to_numeric(df["Target Value"], errors="coerce")
        df["Investment value"] = pd.to_numeric(df["Investment value"], errors="coerce")
        if "Quantity" in df.columns:
            df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")

        tickers = (
            df["US Market Stock"]
            .astype(str)
            .str.strip()
            .str.upper()
            .replace({"": None, "NAN": None, "NONE": None})
            .dropna()
            .unique()
            .tolist()
        )
        
        self.prices = self.get_prices(tickers)

        df["Current Price"] = df["US Market Stock"].map(self.prices)
        df["Profit/Loss %"] = ((df["Current Price"] - df["Investment value"]) / df["Investment value"]) * 100

        if "Quantity" in df.columns:
            df["Current Value"] = df["Current Price"] * df["Quantity"]
            df["P/L Amount"] = (df["Current Price"] - df["Investment value"]) * df["Quantity"]

        df["Gap to Target %"] = ((df["Target Value"] - df["Current Price"]) / df["Current Price"]) * 100
        df["Status"] = df.apply(
            lambda r: (
                "No Price Data"
                if pd.isna(r["Current Price"])
                else "Above Target" if r["Current Price"] >= r["Target Value"] else "Below Target"
            ),
        axis=1
    ) 

        numeric_cols = ["Current Price", "Target Value", "Profit/Loss %", "Gap to Target %", "P/L Amount", "Current Value"]
        for col in numeric_cols:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors="coerce").round(2)


        output_file = self.file.replace(".xlsx", "_calculated.xlsx")
        df.to_excel(output_file, index=False)

        pd.set_option("display.max_columns", None)
        pd.set_option("display.width", None)
        print(f"✅ Done! Saved to {output_file}")

        return df

if __name__ == "__main__":
    analyzer = PortfolioAnalyzer("portfolio.xlsx")
    result = analyzer.analyze()
    print(result)