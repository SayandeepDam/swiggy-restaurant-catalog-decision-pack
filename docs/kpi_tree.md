# KPI Tree

## North Star
Monthly orders across Tier-1 listings(total_monthly_orders) = 480255
Owner: Operations Manager

tier1_rows × mean_monthly_orders = 1257 × 382.0644 = 480254.9508
(differs from 480255 only because of rounding)


## Influencing metrics
| Metric and formula | Value | How it moves the North Star | Owner |
|---|---|---|---|
| Listed restaurants (tier1_rows) | 1257 | Increasing the number of listed restaurants increases the monthly orders as customers order more food from more number of restaurants  | Onboarding team |
| Average orders per restaurant (mean_monthly_orders) | 382.0644 | Increasing average orders per restaurant increases the monthly orders for each restaurant and indicates increased customer engagement for the restaurants | Marketing team |
| Mid-tier restaurants (tier_Mid) | 582 | More mid-tier food ranges will attract more customers looking for affordable cuisines hence improving orders | Category Manager |

## Guardrails
| Metric and formula | Value | Pushing the North Star can harm target | Owner |
|---|---|---|---|
| mean_rating_clean | 4.0872 | Adding more restaurants rapidly may increase number of orders but can also reduce food quality with poor quality check on foods | Quality check team |
| Chain share = chain_restaurants / tier1_rows = 245 / 1257 | 0.1949 | Big brands and popular restaurants may increase the quantity of food orders but with only most popular foods through most popular restaurants on sales, the variety of food choices may decrease, along with the possibility of overshadowing newer restaurants and less opportunities for small businesses to grow | Onboarding team |
| Blank-rating share = blank_rating / rows_after_dedupe = 109 / 1620 | 0.0673 | With rapid addition of popular and newer restaurants but without enough customer ratings this can lead to confusion for new customers with trusting the food quality from those restaurants before ordering | Product team |

## Type of analysis
The KPI tree shows the current performance of the business by reflecting on a whole month of order data, enlisting of restaurants, sorting cities as tier-1 or tier-2 and adding mid-tier to premium-tier food varieties to improve customer reliability and satisfaction, and bring more customer engagement. Hence it follows a 'descriptive analysis'. 
Part C recommends three cuisines out of 12 existing ones hence bringing future investment. This indicates a 'Prescriptive analysis'.