#!/usr/bin/env python3


import os
import requests
import pandas as pd

# FRED assigned data
FRED_API_KEY = os.getenv('FINRA_API_KEY')
SERIES_ID = "BOGM400116665"  # Example ID for security credit / broker margin debt

url = f"https://stlouisfed.org"

params = {
    "series_id": SERIES_ID,
    "api_key": FRED_API_KEY,
    "file_type": "json"
}

response = requests.get(url, params=params)

if response.status_code == 200:
    data = response.json()
    df = pd.DataFrame(data['observations'])
    df = df[['date', 'value']]
    print(df.tail())
