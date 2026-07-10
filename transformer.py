from datetime import datetime, timezone

import pandas as pd


RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5,
}


def transform_books(books: list[dict]) -> pd.DataFrame:
    dataframe = pd.DataFrame(books)

    if dataframe.empty:
        return dataframe

    dataframe["title"] = dataframe["title"].fillna("Unknown").str.strip()

    dataframe["price"] = (
        dataframe["price"]
        .fillna("0")
        .str.replace("£", "", regex=False)
        .str.replace("Â", "", regex=False)
        .astype(float)
    )

    dataframe["availability"] = (
        dataframe["availability"]
        .fillna("Unknown")
        .str.strip()
    )

    dataframe["rating"] = (
        dataframe["rating"]
        .map(RATING_MAP)
        .fillna(0)
        .astype(int)
    )

    dataframe["scraped_at"] = datetime.now(timezone.utc)

    return dataframe