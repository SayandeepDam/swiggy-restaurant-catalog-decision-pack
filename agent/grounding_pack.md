# Grounding Pack

## Facts (synthetic data, one month)
| Fact | Value | Source file |
|---|---|---|
| Tier-1 restaurants after cleaning | 1257 | outputs/part_a_results.txt |
| Total monthly orders | 480255 | outputs/part_a_results.txt |
| Mean rating after cleaning | 4.0872 | outputs/part_a_results.txt |
| Mid-tier mean orders | 433.1409 | outputs/part_b_results.txt |
| Best cell: Biryani, Mid tier, mean orders | 627.2469 | outputs/part_b_results.txt |
| Premium vs Mid test, p-value (Premium lower) | 0.0000 | outputs/part_b_results.txt |
| Pizza vs Mughlai test, p-value (not significant) | 0.4979 | outputs/part_b_results.txt |
| First pick: Biryani, score | 0.8050 | outputs/part_c_results.txt |
| Second pick: South Indian, score | 0.3730 | outputs/part_c_results.txt |
| Third pick: Mughlai, score | 0.2326 | outputs/part_c_results.txt |
| Fourth: Desserts, score | 0.2063 | outputs/part_c_scores.csv |
| Only pick stable under all weight sets | Biryani | outputs/part_c_results.txt |

## Decision guidelines
1. Rank cuisines based on the score, which combines orders, rating and number of restaurants, not just by total orders or rating alone because that can be misleading.
2. Treat a difference as real only when the p-value is lower than alpha which is 0.05. 
3. Never recommend an investment based on number of restaurant listings alone.
4. For a pick that is not stable, invest in small amounts, check the results and only on improvement in order rates should further investments be made.