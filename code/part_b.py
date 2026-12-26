import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import welch_test, fmt
from part_a import load_and_clean


def build_tables(df):
    # One row per cuisine
    by_cuisine = df.groupby("cuisine")
    cuisine_table = pd.DataFrame({
        "restaurants": by_cuisine["monthly_orders"].count(),
        "total_orders": by_cuisine["monthly_orders"].sum().astype(int),
        "mean_orders": by_cuisine["monthly_orders"].mean(),
        "mean_rating": by_cuisine["rating"].mean(),
    }).sort_values(by="total_orders", ascending=False)

    # One row per price tier
    by_tier = df.groupby("price_tier")
    tier_table = pd.DataFrame({
        "restaurants": by_tier["monthly_orders"].count(),
        "total_orders": by_tier["monthly_orders"].sum().astype(int),
        "mean_orders": by_tier["monthly_orders"].mean(),
    }).sort_values(by="mean_orders", ascending=False)

    # One row per cuisine-and-price cell, only cells with 10 or more restaurants
    df = df.copy()
    df["cell"] = df["cuisine"] + " | " + df["price_tier"]
    by_cell = df.groupby("cell")
    cell_table = pd.DataFrame({
        "restaurants": by_cell["monthly_orders"].count(),
        "mean_orders": by_cell["monthly_orders"].mean(),
    })
    cell_table = cell_table[cell_table["restaurants"] >= 10]
    cell_table = cell_table.sort_values(by="mean_orders", ascending=False)

    return cuisine_table, tier_table, cell_table


if __name__ == "__main__":
    raw, df, a_results, other_chain = load_and_clean()
    cuisine_table, tier_table, cell_table = build_tables(df)
    by_mean = cuisine_table.sort_values(by="mean_orders", ascending=False)

    r = {}
    r["top_cuisine_by_total_orders"] = cuisine_table.index[0]
    r["top_cuisine_total_orders"] = int(cuisine_table["total_orders"].iloc[0])
    r["top_cuisine_by_mean_orders"] = by_mean.index[0]
    r["top_cuisine_mean_orders"] = float(by_mean["mean_orders"].iloc[0])
    r["top_price_tier_by_mean_orders"] = tier_table.index[0]
    for tier in ["Budget", "Mid", "Premium", "Luxe"]:
        r["mean_orders_" + tier] = float(tier_table.loc[tier, "mean_orders"])
    r["cells_with_10_or_more"] = len(cell_table)
    r["best_cell"] = cell_table.index[0]
    r["best_cell_mean_orders"] = float(cell_table["mean_orders"].iloc[0])

    # Two claims, each tested with Welch's t-test (H1: mean of a < mean of b)
    tests = {
        "test1": (df[df["price_tier"] == "Premium"]["monthly_orders"],
                  df[df["price_tier"] == "Mid"]["monthly_orders"]),
        "test2": (df[df["cuisine"] == "Pizza"]["monthly_orders"],
                  df[df["cuisine"] == "Mughlai"]["monthly_orders"]),
    }
    for name, (a, b) in tests.items():
        mean_a, mean_b, t, dof, p = welch_test(a, b)
        r[name + "_mean_a"] = float(mean_a)
        r[name + "_mean_b"] = float(mean_b)
        r[name + "_t"] = float(t)
        r[name + "_df"] = float(dof)
        r[name + "_p_one_tail"] = float(p)
        r[name + "_reject_h0"] = "yes" if p < 0.05 else "no"

    os.makedirs("outputs", exist_ok=True)
    cuisine_table.to_csv("outputs/part_b_cuisine_table.csv", index_label="cuisine", float_format="%.4f")
    tier_table.to_csv("outputs/part_b_tier_table.csv", index_label="price_tier", float_format="%.4f")
    cell_table.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")

    with open("outputs/part_b_results.txt", "w") as f:
        for key, value in r.items():
            line = f"{key} = {fmt(value)}"
            print(line)
            f.write(line + "\n")