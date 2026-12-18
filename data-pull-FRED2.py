#!/usr/bin/env python3


import requests
import json
import pandas as pd

url = "https://www.finra.org/rules-guidance/key-topics/margin-accounts/margin-statistics"
headers = {
    'User-Agent': 'Mozilla/5.0'
}

# Retrieve response containing data
response = requests.get(url, headers=headers)

if response.status_code == 200:
    # Look for the internal data embedded in the page's response text
    # This acts like a native API return
    try:
        tables = pd.read_html(response.text)
        # Combine multiple historical tables if split by years
        complete_df = pd.concat(tables, ignore_index=True)

        # Format column names for easier data analysis
        complete_df.columns = [c.replace('\n', ' ').strip() for c in complete_df.columns]

        print(complete_df.to_string(index=False))
    except Exception as e:
        print(f"Error structuring data: {e}")

# --

exit(0)
