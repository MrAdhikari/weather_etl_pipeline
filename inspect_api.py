
import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("VISUALCROSSING_API_KEY")

url = (
    "https://weather.visualcrossing.com/"
    "VisualCrossingWebServices/rest/services/timeline/"
    "Kathmandu/2026-12-01/2026-12-08"
)

params = {
    "unitGroup": "metric",
    "include": "days",
    "key": API_KEY,
    "contentType": "json"
}

response = requests.get(url, params=params, timeout=30)

response.raise_for_status()

data = response.json()

# Inspect the top-level attributes
print("\nTOP-LEVEL ATTRIBUTES:")
print(list(data.keys()))

# Inspect the attributes of an individual daily record
print("\nDAILY WEATHER ATTRIBUTES:")
print(list(data["days"][0].keys()))

# Display the actual daily record
print("\nSAMPLE DAILY RECORD:")
print(json.dumps(data["days"][0], indent=4))
