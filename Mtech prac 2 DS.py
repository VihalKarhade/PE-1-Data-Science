import requests
import pandas as pd

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    records = response.json()
    df = pd.json_normalize(records)

    print("Rows:", len(df))

    print("Columns:")
    print(df.columns.tolist())

    print("\nSample:")
    print(df[["id", "name", "email", "address.city"]].head())

    df.to_csv("api_users.csv", index=False)
    print("\nSaved as api_users.csv")

except requests.RequestException as e:
    print("API request failed:", e)
