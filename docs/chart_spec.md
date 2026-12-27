# Chart Specification

## Chart 1: Cuisine investment score
Question: Which cuisines have the highest vs lowest investment score. 
Type and why: Horizontal bar chart comparing cuisine types vs cuisine scores
Axes and units: Cuisine scores on x-axis vs cuisine types on y-axis. Both are unitless.
Zero baseline and why: Yes because scores show both positive and negative values hence the bar length shows the scores more accurately and negative values extend to the left of axis which prevents misleading and exaggerated differences.
Colour: Blue for the top three picks and grey for the other nine. The palette should be colour-blind friendly with labels for easy readability and no rainbow.

| Cuisine | Score |
|---|---|
| Biryani | 0.8050 |
| South Indian | 0.3730 |
| Mughlai | 0.2326 |
| Desserts | 0.2063 |
| Bakery | 0.1634 |
| North Indian | 0.0914 |
| Pizza | -0.1612 |
| Healthy Bowls | -0.2448 |
| Fast Food | -0.2628 |
| Street Food | -0.2928 |
| Chinese | -0.3842 |
| Continental | -0.5259 |

## Chart 2: Mean orders by price tier
Question: which price tier generates the highest mean orders across restaurants.
Type and why: A vertical bar chart comparing price tier vs mean monthly orders.
Axes and units: Price tier on the x-axis and mean monthly orders per restaurant on the y-axis.
Zero baseline and why: Yes to show differences in average orders accross different price tiers, so bar lengths are true to the values and differences aren't exaggerated.
Colour: Use a green colour gradient chart with darker saturation representing higher mean order rates and lighter saturation indicates lower mean order rates. The palette must be colour-blind friendly with no rainbow.

| Price tier | Mean orders |
|---|---|
| Mid | 433.1409 |
| Budget | 361.4941 |
| Premium | 325.3695 |
| Luxe | 172.4222 |

## Chart 3: Restaurants vs mean orders
Question: Is there a relationship between number of restaurants listing a cuisine and the average monthly orders.
Type and why: Scatterplot to show relationship between restaurant numbers and mean monthly order rates.
Axes and units: Mean monthly orders on y-axis and number of restaurants on x-axis.
Zero baseline and why: It isn't necessary in this regard since we only intend to establish relationship between the two variables not compare them across bar lengths.
Colour: Use a single colour grey for all points. Selected cuisines can be highlighted using a different colour such as blue. The palette must be made colour-blind friendly with no rainbow.

| Cuisine | Restaurants | Mean orders |
|---|---|---|
| North Indian | 192 | 508.3802 |
| Fast Food | 155 | 465.7677 |
| Biryani | 116 | 590.3534 |
| South Indian | 122 | 442.5410 |
| Chinese | 141 | 380.2979 |
| Pizza | 97 | 332.1134 |
| Mughlai | 75 | 332.2267 |
| Desserts | 96 | 219.3750 |
| Street Food | 72 | 282.4583 |
| Bakery | 70 | 242.1571 |
| Continental | 65 | 160.9846 |
| Healthy Bowls | 56 | 150.2679 |

## Dashboard
A tiled dashboard layout is recommended since it shows all three charts aligned and side by side without any overlapping.
Filter chart: Chart 1 will act as a filter. Clicking a cuisine in it will highlight the selected cuisine in Chart 3 and update Chart 2 to show its mean orders across price tiers.
Reader filter: The reader will also get a price-tier filter to compare restaurant performance across Budget, Mid, Premium, and Luxe categories.