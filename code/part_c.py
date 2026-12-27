import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import fmt
from part_a import load_and_clean
from part_b import build_tables

# (weight on mean orders, weight on mean rating, weight on restaurant count)
WEIGHTS = {
    "base": (0.50, 0.30, -0.20),
    "demand": (0.70, 0.20, -0.10),
    "quality": (0.30, 0.50, -0.20),
    "headroom": (0.40, 0.20, -0.40),
}


def z_score(column):
    # how many standard deviations a value is above or below the average
    return (column - column.mean()) / column.std()


def score(z, weights):
    w_orders, w_rating, w_restaurants = weights
    return (w_orders * z["z_mean_orders"]
            + w_rating * z["z_mean_rating"]
            + w_restaurants * z["z_restaurants"])


if __name__ == "__main__":
    raw, df, a_results, other_chain = load_and_clean()
    cuisine_table, tier_table, cell_table = build_tables(df)

    z = pd.DataFrame({
        "z_mean_orders": z_score(cuisine_table["mean_orders"]),
        "z_mean_rating": z_score(cuisine_table["mean_rating"]),
        "z_restaurants": z_score(cuisine_table["restaurants"]),
    })
    z["score"] = score(z, WEIGHTS["base"])
    z = z.sort_values(by="score", ascending=False)

    # top three cuisines under each set of weights
    top3 = {}
    for name, weights in WEIGHTS.items():
        ranked = score(z, weights).sort_values(ascending=False)
        top3[name] = list(ranked.index[:3])

    stable = [c for c in top3["base"]
              if all(c in top3[n] for n in ["demand", "quality", "headroom"])]

    r = {}
    for i in range(3):
        r[f"pick_{i + 1}"] = z.index[i]
    for i in range(3):
        r[f"pick_{i + 1}_score"] = float(z["score"].iloc[i])
    for name in ["demand", "quality", "headroom"]:
        r["top3_" + name] = "; ".join(top3[name])
    r["stable_in_all_four"] = "; ".join(stable) if stable else "none"
    r["count_stable_in_all_four"] = len(stable)

    os.makedirs("outputs", exist_ok=True)
    z.to_csv("outputs/part_c_scores.csv", index_label="cuisine", float_format="%.4f")

    with open("outputs/part_c_results.txt", "w") as f:
        for key, value in r.items():
            line = f"{key} = {fmt(value)}"
            print(line)
            f.write(line + "\n")