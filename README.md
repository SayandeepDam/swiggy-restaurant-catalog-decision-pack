# Swiggy Restaurant Catalog Decision Pack
This project cleans and analyses one month of synthetic restaurant data, provides statistical procedures to verify manager claims and recommends which three cuisines Swiggy should give more catalogue investment.

## Repository structure
- `README.md`: project overview, run order, cleaning rules and AI help note
- `generate_data.py`: creates the synthetic dataset (provided in the project brief)
- `helpers.py`: shared functions (provided in the project brief)
- `code/`: Python scripts for Parts A, B and C
- `outputs/`: results and tables created by the scripts
- `docs/`: KPI tree, data dictionary, findings, chart specification and memo
- `agent/`: assistant specification, facts file, chatbot runs and verification log
- `requirements.txt`: library versions used

## Run order (from the repository root)
```
python generate_data.py
python code/part_a.py
python code/part_b.py
python code/part_c.py
```

## Data fingerprint
```
restaurants_raw.csv rows = 1665
sum of monthly_orders = 538485
sum of price_for_two = 800700
```

## Why each cleaning rule is reasonable
1. Duplicates: Duplicate listings can cause incorrect entries and duplicate orders that can produce incorrect numbers.
2. Counting defects first: Identifying defects and having a count of the errors before data cleaning so that they can be corrected and help us with better analysis of the data
3. Standardising text: Standardisation of texts removes duplicacy and ensures words with the same meaning or identity produce the exact results.This is to make sure that 'Delhi' and 'DELHI' belongs to the same category.
4. Replacing impossible values with the median: Median is chosen as the method here as it is less affected by extremely high or low values compared to mean.
5. Filling blank ratings with the mean: Mean method helps to provide a reasonable and acceptable value for the restaurants with missing rating values and consequently keep useful information about the businesses for data analytics.
6. Keeping only Tier-1 cities: Because the project analysis focuses primarily on the business performances and orders of restaurants of these cities only.
7. Adding price tiers: To categorise restaurants based on their pricing to compare how their orders perform as per customer affordability.

The medians and the mean rating were computed before they were used to replace any values.

## AI help
Claude (AI assistant) wrote code/part_a.py, part_b.py and part_c.py. For the written files, it gave templates with some facts and tables filled in, explained concepts, pointed out errors and suggested wording which I used. Claude also wrote the repository structure list.ChatGPT was used for the two assistant runs in agent/.