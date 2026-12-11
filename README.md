# Customer Purchase Behavior Analysis

> **End-to-end data analyst project: Excel → Python → SQL → Power BI**
> Turning 3,900 raw customer records into clean data, SQL answers and an interactive dashboard.

---

## Project Overview
A shop wants to know **who its customers are, what they buy, how much they spend**, and whether **subscriptions and discounts** really help.
I took a raw customer file and followed a complete analyst workflow: **explore → clean → analyze → visualize → recommend**.

## Workflow
| Step | Tool | What I did | Output |
|---|---|---|---|
| 1 | **Excel** | Explored the raw data and listed problems | To-do list of fixes |
| 2 | **Python (pandas)** | Cleaned the data, created new columns | `Customer_Shopping_Behavior_Cleaned.csv` |
| 3 | **SQL (MySQL)** | Answered 10 business questions | Insights and KPIs |
| 4 | **Power BI** | Built an interactive dashboard | `dashboard.pbix` |

## Repository Structure
```
customer-purchase-behavior-analysis/
├── data/
│   ├── customer_shopping_behavior.csv                # raw data
│   ├── Customer_Shopping_Behavior_Cleaned.csv        # cleaned data (CSV)
│   └── Customer_Shopping_Behavior_Cleaned.xlsx       # cleaned data (Excel)
├── python/
│   └── data_cleaning.py
├── sql/
│   └── analysis_queries.sql
├── powerbi/
│   ├── dashboard.jpg
│   ├── Customer_Shopping_Behavior_Dashboard.pdf
│   └── dashboard.pbix
├── report/
│   └── Customer_Shopping_Behavior_End_to_End_Project.pdf
└── README.md
```

## Dataset
- **3,900 rows**, **18 columns** (one row per customer purchase)
- Raw file: [`data/customer_shopping_behavior.csv`](data/customer_shopping_behavior.csv) · Cleaned: CSV and Excel versions (20 columns)
- Columns: customer ID, age, gender, item purchased, category, purchase amount (USD), location, size, color, season, review rating, subscription status, shipping type, discount applied, promo code used, previous purchases, payment method, frequency of purchases

## Step 1: Explore in Excel
- 3,900 rows × 18 columns
- **37 blank** values in *Review Rating*
- **0 duplicate** rows
- *Discount Applied* and *Promo Code Used* are identical in every row
- Messy column names (spaces and brackets)

## Step 2: Clean with Python
| # | Cleaning step | Result |
|---|---|---|
| 1 | Load data, check shape, info, describe | 3,900 × 18 |
| 2 | Check missing values and duplicates | 37 missing, 0 duplicates |
| 3 | Clean column names (lowercase, underscores) | `purchase_amount_usd` etc. |
| 4 | Fill missing ratings with the **median of the same category** | 37 → 0 missing |
| 5 | Standardize text (gender, category) | Consistent values |
| 6 | Validate numbers and check outliers (IQR) | No invalid values, 0 outliers |
| 7 | Create `age_group`, `purchase_frequency_days`, `purchase_amount_inr` | 3 new columns |
| 8 | Drop `promo_code_used` (identical to `discount_applied`) | 1 column removed |
| 9 | Final validation and export | **3,900 × 20**, 0 missing |

```python
import pandas as pd
df = pd.read_csv("customer_shopping_behavior.csv")

df["review_rating"] = df.groupby("category")["review_rating"].transform(
    lambda x: x.fillna(x.median())
)

df["age_group"] = pd.cut(df["age"], bins=[17, 25, 35, 45, 55, 65, 100],
                         labels=["18-25", "26-35", "36-45", "46-55", "56-65", "66+"])
df["purchase_amount_inr"] = df["purchase_amount_usd"] * 93   # 1 USD = 93 INR
```
Full code: [`python/data_cleaning.py`](python/data_cleaning.py)

## Step 3: Analyze with SQL
Cleaned data loaded into a MySQL table named `customer`. Full queries: [`sql/analysis_queries.sql`](sql/analysis_queries.sql)

| # | Business question | Answer |
|---|---|---|
| 1 | Revenue: male vs female? | Male ₹14.68M (68%), Female ₹6.99M (32%) |
| 2 | Discount used but spent above average? | 839 customers |
| 3 | Top 5 products by average rating | Gloves 3.86, Sandals 3.84, Boots 3.82, Hat 3.80, Handbag 3.78 |
| 4 | Express vs Standard shipping spend | ₹5,624 vs ₹5,437 |
| 5 | Do subscribers spend more? | **No**: ₹5,533 vs ₹5,567 |
| 6 | Products with the highest discount share | Hat 50%, Sneakers 49.7%, Coat 49.1% |
| 7 | Customer segments (New / Returning / Loyal) | 83 / 701 / 3,116 |
| 8 | Top 3 products per category | Jewelry, Blouse, Sandals, Jacket lead their categories |
| 9 | Do repeat buyers subscribe? | 958 of 3,476 (28%) |
| 10 | Revenue by age group | 46-55 highest (₹4.24M), 66+ lowest (₹1.94M) |

```sql
-- Q8: Top 3 most purchased products in each category (CTE + window function)
WITH item_counts AS (
    SELECT category, item_purchased,
           COUNT(customer_id) AS total_orders,
           ROW_NUMBER() OVER (PARTITION BY category
                              ORDER BY COUNT(customer_id) DESC) AS item_rank
    FROM customer
    GROUP BY category, item_purchased
)
SELECT item_rank, category, item_purchased, total_orders
FROM item_counts
WHERE item_rank <= 3;
```

## Step 4: Power BI Dashboard
![Dashboard](powerbi/dashboard.jpg)

[View the dashboard as PDF](powerbi/Customer_Shopping_Behavior_Dashboard.pdf) · [Read the full project report (PDF)](report/Customer_Shopping_Behavior_End_to_End_Project.pdf)

- **KPI cards:** 3,900 customers · ₹5,558 average purchase · 3.75 average rating
- **Charts:** subscription donut, revenue and sales by category, payment method, season, revenue and sales by age group
- **Slicers:** subscription status, gender, category, shipping type

## Key Insights
1. **Men drive revenue:** male customers give 68% of revenue (₹14.7M), female 32% (₹7.0M).
2. **Clothing leads:** 45% of revenue and 45% of sales; Outerwear is the smallest at 8%.
3. **Subscribers don't spend more:** ₹5,533 (subscribed) vs ₹5,567 (not subscribed).
4. **Few people subscribe:** only 27%, and the rate is the same (28%) among repeat buyers.
5. **Customers are loyal:** 80% are Loyal (more than 10 previous purchases); only 83 are New.
6. **Ages 26-65 are the core:** each group gives about 19% of revenue; 66+ gives only 9%.
7. **Discounts are common:** 43% of purchases use a discount; Hats are discounted 50% of the time.

## Recommendations
1. **Attract more women:** run targeted campaigns for female shoppers.
2. **Grow Footwear and Outerwear:** promote them while keeping Clothing stock strong.
3. **Make subscribing worth it:** add real benefits such as free shipping, early access or special prices.
4. **Target repeat buyers first:** the 3,476 repeat buyers are the easiest group to convert to subscribers.
5. **Find new customers:** keep loyalty rewards, but invest in acquiring new buyers.
6. **Focus marketing on ages 26-65:** test special offers for the 66+ group.
7. **Review discounts:** check whether Hat, Sneakers and Coat really need discounts to sell.

## How to Reproduce
1. Clone the repository: `git clone https://github.com/<your-username>/customer-purchase-behavior-analysis.git`
2. Install pandas: `pip install pandas`
3. Run `python/data_cleaning.py` on `data/customer_shopping_behavior.csv` to create the cleaned file.
4. Import the cleaned CSV into MySQL as a table named `customer`, then run `sql/analysis_queries.sql`.
5. Open `powerbi/dashboard.pbix` in Power BI Desktop.

## Skills Demonstrated
Data exploration · Data cleaning · Handling missing values · Feature engineering · SQL aggregations, subqueries, CASE WHEN, CTEs, window functions · Customer segmentation · KPI design · Dashboard storytelling

## Author
**BATTINI DEEKSHITH** · [LinkedIn](https://www.linkedin.com/in/battini-deekshith-575363320)

If you found this project useful, please star the repository!
