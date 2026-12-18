
import requests
import pandas as pd
from pathlib import Path

# Output directory
OUTPUT_DIR = Path("data/raw/live_nav")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Mutual fund scheme codes
schemes = {
    "HDFC_Top_100_Direct": "125497",
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841"
}

# Fetch NAV data
for scheme_name, scheme_code in schemes.items():

    print(f"\nFetching {scheme_name}...")

    url = f"https://api.mfapi.in/mf/{scheme_code}"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        result = response.json()

        # Extract NAV history
        nav_data = result.get("data", [])

        if not nav_data:
            print(f"No NAV data found for {scheme_name}")
            continue

        df = pd.DataFrame(nav_data)

        # Add scheme information
        df["scheme_code"] = scheme_code
        df["scheme_name"] = scheme_name

        # Save as CSV
        output_file = OUTPUT_DIR / f"{scheme_name}.csv"
        df.to_csv(output_file, index=False)

        print(f"Saved: {output_file}")
        print(f"Records: {len(df)}")
        print(df.head())

    except requests.exceptions.RequestException as e:
        print(f"API request failed: {e}")

    except (ValueError, AttributeError) as e:
        print(f"Data processing failed: {e}")

print("\nNAV DATA FETCH COMPLETED")
