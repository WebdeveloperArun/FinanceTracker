# Stock Portfolio Analyzer

A Python tool that analyzes your stock portfolio by fetching real-time prices and calculating key performance metrics including profit/loss, current values, and progress toward target prices.

## Features

- **Real-time Price Fetching**: Uses Yahoo Finance API to get current stock prices
- **Portfolio Analysis**: Calculates profit/loss percentages and amounts
- **Target Tracking**: Compares current prices against your target prices
- **Excel Integration**: Reads from and writes to Excel files for easy data management
- **Error Handling**: Robust handling of missing data and invalid ticker symbols

## Note
- Market data refresh every 1-2min on market hours and 15-20min after market hours

## Requirements

- Python 3.7+
- pandas
- yfinance

## Installation

1. Clone or download this repository
2. Install the required dependencies:

\`\`\`bash
pip install pandas yfinance openpyxl
\`\`\`

## Usage

### 1. Prepare Your Portfolio File

Create an Excel file named `portfolio.xlsx` with the following required columns:

| Column Name | Description | Example |
|-------------|-------------|---------|
| US Market Stock | Stock ticker symbol | AAPL |
| Target Value | Your target price for the stock | 150.00 |
| Investment value | Price you paid for the stock | 120.00 |
| Quantity (optional) | Number of shares owned | 10 |

### 2. Run the Analysis

\`\`\`bash
python main.py
\`\`\`

### 3. View Results

The script will:
- Display the analysis results in your terminal
- Create a new file `portfolio_calculated.xlsx` with all calculations

## Output Columns

The generated file includes all your original data plus:

- **Current Price**: Latest stock price from Yahoo Finance
- **Profit/Loss %**: Percentage gain/loss from your investment price
- **Gap to Target %**: How far the current price is from your target
- **Status**: Whether the stock is "Above Target", "Below Target", or has "No Price Data"
- **Current Value** (if Quantity provided): Total value of your holdings
- **P/L Amount** (if Quantity provided): Total profit/loss amount

## Example

### Input (`portfolio.xlsx`):
| US Market Stock | Target Value | Investment value | Quantity |
|-----------------|--------------|------------------|----------|
| AAPL | 150.00 | 120.00 | 5 |
| MSFT | 2800.00 | 2500.00 | 15 |
| TSLA | 2000.00 | 800.00 | 10 |

### Output (`portfolio_calculated.xlsx`):
| US Market Stock | Target Value | Investment value | Quantity | Current Price | Profit/Loss % | Gap to Target % | Status | Current Value | P/L Amount |
|-----------------|--------------|------------------|----------|---------------|---------------|-----------------|---------|---------------|------------|
| AAPL | 150.00 | 120.00 | 5 | 145.50 | 21.25 | 3.09 | Below Target | 1455.00 | 255.00 |
| MSFT | 2800.00 | 2500.00 | 15 | 2750.00 | 10.00 | 1.82 | Below Target | 13750.00 | 1250.00 |
| TSLA | 2000.00 | 800.00 | 10 | 2001.00 | 5.00 | 2.82 | Below Target | 11750.00 | 1050.00 |

## Error Handling

- **Invalid Tickers**: Stocks with no price data will show "No Price Data" status
- **Missing Columns**: Script validates required columns and provides clear error messages
- **Network Issues**: 10-second timeout prevents hanging on slow connections
- **Data Validation**: Automatically cleans and validates ticker symbols and numeric data

## Troubleshooting

- **"No price data fetched"**: Check that your ticker symbols are valid US market symbols
- **Missing column errors**: Ensure your Excel file has the required column names exactly as specified
- **Import errors**: Make sure all dependencies are installed with `pip install pandas yfinance openpyxl`

## License

This project is open source and available under the MIT License.
