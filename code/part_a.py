import sys
sys.path.insert(0, ".")

import os
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

TIER1 = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Kolkata", "Pune", "Ahmedabad"]
CITY_SYNONYMS = {"bangalore": "Bengaluru", "new delhi": "Delhi", "bombay": "Mumbai",
                 "calcutta": "Kolkata", "madras": "Chennai"}


def clean_city(text):
    text = text.strip().lower()
    return CITY_SYNONYMS.get(text, text.title())


def clean_cuisine(text):
    text = text.strip().lower().replace("-", " ").replace("fastfood", "fast food")
    return text.title()


def clean_chain(text):
    return 1 if text.strip().lower() in ["yes", "y"] else 0


def price_tier(price):
    if price < 300:
        return "Budget"
    if price < 600:
        return "Mid"
    if price < 1000:
        return "Premium"
    return "Luxe"


def load_and_clean():
    r = {}  # results, stored in the order the brief asks for
    raw = load_csv("data/restaurants_raw.csv")

    # Rule 1: drop exact duplicates
    df = drop_exact_duplicates(raw).copy()
    r["raw_rows"] = len(raw)
    r["duplicate_rows"] = len(raw) - len(df)
    r["rows_after_dedupe"] = len(df)

    # Rule 2: count the defects before changing anything
    r["blank_rating"] = int(df["rating"].isna().sum())
    r["impossible_rating"] = int((df["rating"] > 5).sum())
    r["impossible_price"] = int((df["price_for_two"] > 3000).sum())
    r["negative_orders"] = int((df["monthly_orders"] < 0).sum())
    r["distinct_city_spellings_before"] = count_distinct(df["city"])
    r["distinct_cuisine_spellings_before"] = count_distinct(df["cuisine"])

    # Rule 3: standardise the text
    other_chain = int((~df["is_chain"].isin(["Yes", "No"])).sum())  # for the data dictionary
    df["city"] = df["city"].map(clean_city)
    df["cuisine"] = df["cuisine"].map(clean_cuisine)
    df["is_chain"] = df["is_chain"].map(clean_chain)
    r["distinct_city_after"] = count_distinct(df["city"])
    r["distinct_cuisine_after"] = count_distinct(df["cuisine"])

    # Rule 4: replace impossible values with the median of the valid values
    median_rating = float(df.loc[df["rating"] <= 5, "rating"].median())
    median_price = float(df.loc[df["price_for_two"] <= 3000, "price_for_two"].median())
    median_orders = float(df.loc[df["monthly_orders"] >= 0, "monthly_orders"].median())
    df["price_for_two"] = df["price_for_two"].astype(float)
    df["monthly_orders"] = df["monthly_orders"].astype(float)
    df.loc[df["rating"] > 5, "rating"] = median_rating
    df.loc[df["price_for_two"] > 3000, "price_for_two"] = median_price
    df.loc[df["monthly_orders"] < 0, "monthly_orders"] = median_orders

    # Rule 5: fill blank ratings with the mean of the non-blank ratings
    mean_rating = float(df["rating"].mean())
    df["rating"] = df["rating"].fillna(mean_rating)

    # Rule 6: keep only the Tier-1 cities
    rows_all_cities = len(df)
    df = df[df["city"].isin(TIER1)].copy()

    # Rule 7: add the price tier
    df["price_tier"] = df["price_for_two"].map(price_tier)

    r["median_valid_rating"] = median_rating
    r["median_valid_price"] = median_price
    r["median_valid_orders"] = median_orders
    r["mean_rating_observed"] = mean_rating
    r["tier1_rows"] = len(df)
    r["tier2_rows_excluded"] = rows_all_cities - len(df)
    r["chain_restaurants"] = int(df["is_chain"].sum())
    for tier in ["Budget", "Mid", "Premium", "Luxe"]:
        r["tier_" + tier] = int((df["price_tier"] == tier).sum())
    r["total_monthly_orders"] = int(df["monthly_orders"].sum())
    r["mean_monthly_orders"] = float(df["monthly_orders"].mean())
    r["mean_rating_clean"] = float(df["rating"].mean())
    return raw, df, r, other_chain


if __name__ == "__main__":
    raw, df, results, other_chain = load_and_clean()
    os.makedirs("outputs", exist_ok=True)

    with open("outputs/fingerprint.txt", "w") as f:
        f.write(f"restaurants_raw.csv rows = {len(raw)}\n")
        f.write(f"sum of monthly_orders = {int(raw['monthly_orders'].sum())}\n")
        f.write(f"sum of price_for_two = {int(raw['price_for_two'].sum())}\n")

    with open("outputs/part_a_results.txt", "w") as f:
        for key, value in results.items():
            line = f"{key} = {fmt(value)}"
            print(line)
            f.write(line + "\n")

    print("(for data dictionary) is_chain values not exactly Yes/No =", other_chain)