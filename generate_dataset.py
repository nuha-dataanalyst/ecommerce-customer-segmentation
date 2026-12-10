import pandas as pd
import numpy as np
import os

np.random.seed(42)

n_customers = 1000

customer_ids = [f'CUST-{str(i).zfill(4)}' for i in range(1, n_customers+1)]

countries = ['Sri Lanka', 'India', 'UAE', 'UK', 'Australia']
country_weights = [0.5, 0.2, 0.15, 0.1, 0.05]

categories = ['Electronics', 'Fashion', 'Home & Living', 'Sports', 'Beauty']
cat_weights = [0.3, 0.25, 0.2, 0.15, 0.1]

genders = ['Male', 'Female']
devices = ['Mobile', 'Desktop', 'Tablet']
device_weights = [0.6, 0.3, 0.1]

records = []

for cust_id in customer_ids:
    country = np.random.choice(countries, p=country_weights)
    gender = np.random.choice(genders)
    age = np.random.randint(18, 65)
    device = np.random.choice(devices, p=device_weights)

    # Spending behaviour based on age and country
    if country in ['UK', 'Australia']:
        base_spend = np.random.uniform(500, 2000)
    elif country == 'UAE':
        base_spend = np.random.uniform(300, 1500)
    else:
        base_spend = np.random.uniform(50, 800)

    num_orders = np.random.randint(1, 20)
    total_spend = round(base_spend * np.random.uniform(0.8, 1.2), 2)
    avg_order_value = round(total_spend / num_orders, 2)
    days_since_last_purchase = np.random.randint(1, 365)
    satisfaction_score = round(np.random.uniform(1, 5), 1)
    returns = np.random.randint(0, 5)
    category = np.random.choice(categories, p=cat_weights)
    discount_used = np.random.choice([True, False], p=[0.4, 0.6])
    loyalty_years = round(np.random.uniform(0, 5), 1)

    # RFM Segmentation
    if days_since_last_purchase <= 30 and num_orders >= 10 and total_spend >= 500:
        segment = 'Champion'
    elif days_since_last_purchase <= 60 and num_orders >= 5:
        segment = 'Loyal'
    elif days_since_last_purchase <= 90 and total_spend >= 300:
        segment = 'Potential Loyalist'
    elif days_since_last_purchase > 180 and num_orders <= 3:
        segment = 'At Risk'
    elif days_since_last_purchase > 270:
        segment = 'Lost'
    else:
        segment = 'Regular'

    records.append({
        'Customer_ID': cust_id,
        'Age': age,
        'Gender': gender,
        'Country': country,
        'Device': device,
        'Preferred_Category': category,
        'Total_Orders': num_orders,
        'Total_Spend_USD': total_spend,
        'Avg_Order_Value_USD': avg_order_value,
        'Days_Since_Last_Purchase': days_since_last_purchase,
        'Satisfaction_Score': satisfaction_score,
        'Total_Returns': returns,
        'Discount_Used': discount_used,
        'Loyalty_Years': loyalty_years,
        'Customer_Segment': segment,
    })

df = pd.DataFrame(records)
os.makedirs('data', exist_ok=True)
df.to_csv('data/ecommerce_customers.csv', index=False)
print(f"Dataset created: {len(df)} rows")
print(df.head(10))
print(f"\nSegment distribution:\n{df['Customer_Segment'].value_counts()}")