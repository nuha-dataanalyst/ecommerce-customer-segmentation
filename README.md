# 🛒 E-commerce Customer Segmentation Analysis

## 📌 Project Overview

An e-commerce platform serving customers across **Sri Lanka, India, UAE, UK and Australia** needs to know who its customers really are, so it can decide who to reward, who to nurture, and who to win back.

This project segments **1,000 customers** using **RFM logic** (Recency, Frequency, Monetary value) into six groups: **Champion, Loyal, Potential Loyalist, Regular, At Risk and Lost**. The analysis combines Python for exploration, SQL for segment-level queries, and an interactive **Tableau Public dashboard** for presenting the results.

> **Note:** The dataset is synthetic, generated with Python for portfolio purposes. It mirrors the structure of real e-commerce customer data, but the figures are illustrative and not from a real company.

🔗 **[View the Interactive Tableau Dashboard](https://public.tableau.com/app/profile/nuha.nazil/viz/E-commerceCustomerSegmentation_17922601777800/E-commerceCustomerSegmentation)**

## ❓ Business Questions Answered

1. How are the 1,000 customers distributed across the six RFM segments?
2. Which segments spend the most, order the most, and are the most satisfied?
3. Which countries contribute the most customers, and how do segments vary by country?
4. Which devices do each segment prefer: mobile, desktop or tablet?
5. Which product categories appeal most to each segment?
6. What do At Risk and Lost customers look like, and how do they differ from each other?
7. What separates a Champion from a Lost customer?
8. Which segments respond most to discounts?

## 🔍 Key Findings

- **Regular customers are almost half the base (48.3%).** Only **2.2% (22 customers) are Champions**, and **28.6% (286 customers) are At Risk or Lost**.
- **Champions spend the most per customer: $955.68 on average**, about 50% more than Lost customers ($638.21) and 87% more than Loyal customers ($511.08), who have the lowest average spend.
- **Recency is what separates Champions from Lost customers, not basket size.** Champions last purchased **16 days ago** on average versus **318 days** for Lost customers, while their average order values are almost identical ($69.53 vs $71.60). Champions also return fewer items (1.32 vs 1.94).
- **At Risk and Lost are two different problems.** At Risk customers have placed only **2.0 orders** on average (low engagement), while Lost customers averaged **11.7 orders** before going quiet (once-active buyers who stopped).
- **Sri Lanka is the core market with 532 customers (53.2%)**, followed by India (195), UAE (142), UK (86) and Australia (45).
- **Mobile is the dominant device (61% of customers).** Champions are the exception, with the lowest mobile share (45.5%) and the highest desktop share relative to other segments.
- **Electronics is the top category for Regular, Lost and Potential Loyalist customers, while Fashion leads for Champions, Loyal and At Risk customers.**
- **Loyal customers are the most discount-responsive (51.4% used a discount)**, compared with 38.1% of Regular customers.


## 🛠️ Tools & Technologies

| Tool | Purpose |
|------|---------|
| **Tableau Public** | Interactive dashboard (KPIs, segment charts, filters) |
| **Python** | Dataset generation, exploratory analysis and charts |
| **SQL (SQLite)** | Segment-level queries, run through Python |
| **Pandas, NumPy** | Data manipulation |
| **Matplotlib, Seaborn** | Static visualizations |

## 📁 Project Structure

```
project4-ecommerce-segmentation/
├── data/
│   └── ecommerce_customers.csv
├── charts/
│   ├── chart1_segment_distribution.png
│   ├── chart2_spend_by_segment.png
│   ├── chart3_country_distribution.png
│   ├── chart4_age_distribution.png
│   ├── chart5_category_segment_heatmap.png
│   ├── chart6_device_usage.png
│   └── dashboard_tableau.png
├── sql_results/
│   ├── 1_segment_distribution.csv
│   ├── 2_segment_averages.csv
│   ├── 3_country_by_segment.csv
│   ├── 4_device_by_segment.csv
│   ├── 5_top_categories_by_segment.csv
│   ├── 6_at_risk_lost_profiles.csv
│   ├── 7_champion_vs_lost.csv
│   └── 8_discount_by_segment.csv
├── generate_dataset.py
├── analysis.py
├── analysis_sql.py
└── README.md
```

## 📊 Visualizations

### Tableau Dashboard

![Tableau Dashboard](charts/dashboard_tableau.png)

🔗 [Open the interactive version on Tableau Public](https://public.tableau.com/app/profile/nuha.nazil/viz/E-commerceCustomerSegmentation_17922601777800/E-commerceCustomerSegmentation)

### Python Charts

**Segment Distribution**

![Segment Distribution](charts/chart1_segment_distribution.png)

**Average Spend by Segment**

![Spend by Segment](charts/chart2_spend_by_segment.png)

**Customers by Country**

![Country Distribution](charts/chart3_country_distribution.png)

**Age Distribution**

![Age Distribution](charts/chart4_age_distribution.png)

**Preferred Category by Segment**

![Category Heatmap](charts/chart5_category_segment_heatmap.png)

**Device Usage**

![Device Usage](charts/chart6_device_usage.png)

## 🗄️ SQL Highlights

### Query 1: Average spend, orders and satisfaction by segment

```sql
SELECT Customer_Segment,
       ROUND(AVG(Total_Spend_USD), 2) AS Avg_Spend_USD,
       ROUND(AVG(Total_Orders), 1) AS Avg_Orders,
       ROUND(AVG(Satisfaction_Score), 2) AS Avg_Satisfaction
FROM customers
GROUP BY Customer_Segment
ORDER BY Avg_Spend_USD DESC;
```

| Customer Segment | Avg Spend (USD) | Avg Orders | Avg Satisfaction |
|------------------|-----------------|------------|------------------|
| Champion | 955.68 | 14.4 | 3.18 |
| Potential Loyalist | 832.78 | 8.3 | 3.07 |
| Lost | 638.21 | 11.7 | 3.04 |
| At Risk | 634.79 | 2.0 | 2.80 |
| Regular | 541.64 | 11.0 | 3.01 |
| Loyal | 511.08 | 11.5 | 3.00 |

### Query 2: Champion vs Lost comparison

```sql
SELECT Customer_Segment,
       COUNT(*) AS Customers,
       ROUND(AVG(Total_Spend_USD), 2) AS Avg_Spend_USD,
       ROUND(AVG(Avg_Order_Value_USD), 2) AS Avg_Order_Value_USD,
       ROUND(AVG(Days_Since_Last_Purchase), 0) AS Avg_Days_Since_Purchase,
       ROUND(AVG(Total_Returns), 2) AS Avg_Returns
FROM customers
WHERE Customer_Segment IN ('Champion', 'Lost')
GROUP BY Customer_Segment;
```

| Customer Segment | Customers | Avg Spend (USD) | Avg Order Value (USD) | Avg Days Since Purchase | Avg Returns |
|------------------|-----------|-----------------|-----------------------|-------------------------|-------------|
| Champion | 22 | 955.68 | 69.53 | 16 | 1.32 |
| Lost | 203 | 638.21 | 71.60 | 318 | 1.94 |

**Insight:** Champions and Lost customers place similar-sized orders. The real difference is **recency**: Champions bought 16 days ago on average, Lost customers 318 days ago.

All 8 queries are in `analysis_sql.py`, with results saved in the `sql_results/` folder.

## 💡 Business Recommendations

### 🏆 Champion (22 customers)
- **Protect and reward them.** They spend the most ($955.68 on average) and bought only 16 days ago, so offer early access to new arrivals and a simple VIP perk rather than heavy discounts (only 40.9% use them).
- **Feature Fashion and Electronics**, their top two categories, in personalised recommendations.

### 💙 Loyal (109 customers)
- **Grow their basket size.** They order often (11.5 orders) but have the lowest average spend ($511.08), so bundles and "complete the look" offers in Fashion, their top category, can lift spend per order.
- **Use targeted discounts.** At 51.4%, they are the most discount-responsive segment, so tiered offers (for example, a reward at a higher spend threshold) fit them well.

### 🌱 Potential Loyalist (100 customers)
- **Convert them into Loyal customers.** They already spend well ($832.78) but have only 8.3 orders on average, so a second- and third-purchase incentive would help build the habit.
- **Lead with Electronics and Home & Living**, their top two categories.

### 🛍️ Regular (483 customers)
- **This is the biggest opportunity.** At 48.3% of the base, even a small move into Potential Loyalist has a large impact. Use a loyalty points programme and category cross-sell, since Electronics, Fashion and Home & Living are all strong here.
- **Optimise for mobile.** 63.1% of Regular customers shop on mobile.
- **Avoid blanket discounting.** They are the least discount-responsive segment (38.1%).

### ⚠️ At Risk (83 customers)
- **Re-engage them early.** They have placed only 2.0 orders on average and have the lowest satisfaction score (2.80). A short feedback survey followed by a personalised Fashion offer could address both.
- **Act before they drift further.** Their average gap since the last purchase is 274 days, close to the Lost segment's 318.

### 💤 Lost (203 customers)
- **Run a win-back campaign** (email or SMS with a "we miss you" offer), led by Electronics, their top category. These customers once ordered often (11.7 orders on average), so they know the platform.
- **Prioritise by past value.** Target the Lost customers with the highest historical spend first, and set a cap on the offer so the campaign stays cost-effective.

> **Note:** These recommendations are based on a synthetic dataset and are meant to demonstrate analytical thinking. In a real business, each campaign would be tested (A/B testing) before a full rollout.


## 👩‍💻 Author

**Fathima Nuha Mohamed Nazil**
Aspiring Data Analyst | Sri Lanka

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/YOUR-LINKEDIN-USERNAME)
[![GitHub](https://img.shields.io/badge/GitHub-nuha--dataanalyst-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/nuha-dataanalyst)