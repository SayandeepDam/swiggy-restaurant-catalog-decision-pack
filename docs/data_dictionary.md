# Data Dictionary

| Table | Column | Meaning | Unit or allowed values | Owning team | Data-quality risk |
|---|---|---|---|---|---|
| restaurants_raw | restaurant_id | Listing number | Whole number | Onboarding team | Two or more restaurants with the same id can lead to incorrect listings and unreliable restaurant counts |
| restaurants_raw | restaurant_name | Restaurant's name | Text | Onboarding team | Different restaurants with similar names can lead to duplicate listings and miss of authenticity and reliability |
| restaurants_raw | city | City of the listing | City name (8 Tier-1, 4 Tier-2) | Onboarding team | Inconsistent spellings: 24 raw spellings for 12 cities |
| restaurants_raw | cuisine | Main cuisine | 12 cuisine names | Category Management team | Inconsistent spellings: 21 raw spellings for 12 cuisines |
| restaurants_raw | price_for_two | Typical price for two people | INR | Category Management team | Impossible values above INR 3000: 13 |
| restaurants_raw | rating | Average customer rating | 0 to 5 | Product Management team | Blank values: 109; impossible values above 5: 14 |
| restaurants_raw | rating_count | Number of ratings behind the rating | Whole number | Product Management team | Insufficient rating count may confuse customers on reliability and authenticity of the restaurant and food quality hence may lead to deteriorating order numbers |
| restaurants_raw | monthly_orders | Orders in one month | Orders per month | Data Analytics team | Negative values: 13 |
| restaurants_raw | is_chain | Whether it belongs to a chain | Yes or No | Onboarding team | Other spellings (not exactly Yes or No): 89 |