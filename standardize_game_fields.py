import pandas as pd
import json
from pathlib import Path


def standardize_steam(steam_df):
    steam_df["steamAppID"] = steam_df["steamAppID"].astype("string").str.strip()
    steam_df["name"] = steam_df["name"].str.strip()
    steam_df["release_date"] = pd.to_datetime(steam_df["release_date"],format='mixed', errors='coerce')

    return steam_df

def standardize_cheapshark(cheapshark_df):
    cheapshark_df = cheapshark_df.rename(columns ={
        "title": "name",
        "normalPrice": "price",
        "releaseDate": "release_date"
    })

    cheapshark_df["steamAppID"] = cheapshark_df["steamAppID"].astype("string").str.strip()
    cheapshark_df["name"] = cheapshark_df["name"].str.strip()
    cheapshark_df["release_date"] = cheapshark_df["release_date"].replace(0, None)
    cheapshark_df["release_date"] = pd.to_datetime(cheapshark_df["release_date"], unit='s', errors='coerce')

    return cheapshark_df

if __name__ == "__main__":

    steam_path = Path("01_bronze/games_sample10.json")
    cheapshark_path = Path("01_bronze/deals_raw_1.csv")

    with open(steam_path, encoding="utf-8") as f:
        data = json.load(f)

    steam_df = pd.DataFrame.from_dict(data, orient='index')
    steam_df.index.name = "steamAppID"
    steam_df = steam_df.reset_index()

    cheapshark_df = pd.read_csv(cheapshark_path, dtype={"steamAppID": "string"})

    steam_df = standardize_steam(steam_df)
    cheapshark_df = standardize_cheapshark(cheapshark_df)