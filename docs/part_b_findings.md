# Part B Findings

## (a) Top cuisine
North Indian is first by total orders (97609, from 192 restaurants). Biryani is first by mean orders per restaurant (590.3534, from 116 restaurants).
Why they differ: North Indian dishes have the higher number of orders from a number of restaurants thus contributing to a larger order volume, with 192 restaurants vs only 116 restaurants. While Biryani with the higher mean orders per restaurant implies it gets more orders on an average in the restaurants.

## (b) Price tier and best cell
Restaurants are divided based on budget, Mid-tier and premium categories based on their price for two. Therefore as per findings the Mid-tier performs best among all categories with the highest mean order rate of 433.1409. The best cell is the one which has the highest mean orders across all cells with at least 10 restaurants. Here it is found Biryani in Mid-tier shows the highest mean order rates with 627.2469 which implies it is the best cuisine-and-price cell. 

## (c) Test 1: Premium vs Mid
H0: Premium category has mean monthly orders greater than or equal to Mid-tier category
H1: Premium category has mean monthly orders lower than the Mid-tier category
Alpha = 0.05, one-tailed p-value = 0.0000
Decision: Since p-value is less than 0.05, we Reject H0 which implies Premium category has lower mean monthly orders than Mid-tier category.
A Type I error here would mean: Swiggy could wrongly believe that Premium Category has mean monthly orders lower than the Mid-tier category when in reality Premium category has greater than or equal mean monthly orders to Mid-tier category.

## (d) Test 2: Pizza vs Mughlai
H0: Pizza restaurants have mean monthly orders greater than or equal to the Mughlai restaurants
H1: Pizza restaurants have mean monthly orders lower than the Mughlai restaurants
Alpha = 0.05, one-tailed p-value = 0.4979
Decision: Since p-value is higher than 0.05, we Fail to Reject H0 indicating that there is not much evidence that Pizza's mean orders are lower than Mughlai's.
Why this is not proof of anything: Failing to reject H0 does not prove that Pizza restaurants have higher or equal monthly orders to the Mughlai restaurants nor they are equal. This implies that there is not much statistical evidence to conclude that Pizza restaurants' mean orders are lower than the Mughlai restaurants. 
A Type II error here would mean: Swiggy fails to identify the difference in order rates between Pizza and Mughlai restaurants and wrongly believes that Pizza restaurants' orders are not lower in this case where in reality Pizza performs lower than Mughlai. 

## (e) Lurking variable
The lurking variable could be the location of the restaurants. A more densely populated or crowded place could bring higher quantity of orders from restaurants compared to a less crowded location, also leading to the restaurants charging more for higher demand of food orders. Hence location can show a link in higher order rates besides cuisine items and it is not a proof that price causes the difference.