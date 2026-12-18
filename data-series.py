#!/usr/bin/python3

import pandas as pd
import pandas_datareader.data as web
from datetime import datetime

# -------------------------------
# 1. Load FINRA Margin Debt Data
# -------------------------------
# You need to download the Excel file manually from FINRA:
# https://www.finra.org/rules-guidance/key-topics/margin-accounts/margin-statistics
# Save it locally, e.g. as "finra_margin.xlsx"

finra_file = "finra_margin.xlsx"  # <-- path to the downloaded Excel file

# FINRA's Excel usually has columns: Date, Debit Balances, Credit Balances, etc.
margin_df = pd.read_excel(finra_file, skiprows=3)

# Clean up and keep only needed columns
margin_df = margin_df.rename(columns={margin_df.columns[0]: "Date",
                                      margin_df.columns[1]: "MarginDebt"})

# Ensure datetime and monthly frequency
margin_df['Date'] = pd.to_datetime(margin_df['Date'])
margin_df = margin_df[['Date', 'MarginDebt']].dropna()
margin_df = margin_df.set_index('Date').resample('M').last().reset_index()

# -------------------------------
# 2. Load S&P 500 Data from FRED
# -------------------------------
start = margin_df['Date'].min()
end = datetime.today()

sp500 = web.DataReader("SP500", "fred", start, end)

# Convert to monthly (month-end)
sp500 = sp500.resample('M').last().reset_index()
sp500 = sp500.rename(columns={"SP500": "SP500_Level", "DATE": "Date"})

# -------------------------------
# 3. Merge Margin Debt and S&P 500
# -------------------------------
merged = pd.merge(margin_df, sp500, on="Date", how="inner")

# -------------------------------
# 4. Compute Ratio and YoY Change
# -------------------------------
merged['Debt_per_SP500'] = merged['MarginDebt'] / merged['SP500_Level']
merged['YoY_Change_pct'] = merged['Debt_per_SP500'].pct_change(periods=12) * 100

# -------------------------------
# 5. Save to CSV
# -------------------------------
merged.to_csv("margin_debt_vs_sp500.csv", index=False)

print("CSV saved as margin_debt_vs_sp500.csv")
print(merged.tail())
