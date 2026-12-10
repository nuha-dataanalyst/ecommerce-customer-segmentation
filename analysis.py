import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import os

df = pd.read_csv('data/ecommerce_customers.csv')
os.makedirs('charts', exist_ok=True)

sns.set_theme(style='whitegrid')
COLORS = ['#E23744', '#1B3A5C', '#F4A261', '#2EC4B6', '#A8DADC', '#6B4226']

# ── CHART 1: Customer Segment Distribution ─────────────────────
seg_counts = df['Customer_Segment'].value_counts()

plt.figure(figsize=(10, 6))
bars = plt.bar(seg_counts.index, seg_counts.values, color=COLORS)
plt.title('Customer Segment Distribution', fontsize=15, fontweight='bold')
plt.xlabel('Segment', fontsize=12)
plt.ylabel('Number of Customers', fontsize=12)
for bar, val in zip(bars, seg_counts.values):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 3,
             str(val), ha='center', fontsize=10, fontweight='bold')
plt.tight_layout()
plt.savefig('charts/chart1_segment_distribution.png', dpi=150)
plt.close()
print("Chart 1 saved.")

# ── CHART 2: Avg Spend by Segment ──────────────────────────────
seg_spend = df.groupby('Customer_Segment')['Total_Spend_USD'].mean().sort_values(ascending=False)

plt.figure(figsize=(10, 6))
bars = plt.bar(seg_spend.index, seg_spend.values, color=COLORS)
plt.title('Average Total Spend by Customer Segment', fontsize=15, fontweight='bold')
plt.xlabel('Segment', fontsize=12)
plt.ylabel('Avg Total Spend (USD)', fontsize=12)
for bar, val in zip(bars, seg_spend.values):
    plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2,
             f'${val:.0f}', ha='center', fontsize=10, fontweight='bold')
plt.tight_layout()
plt.savefig('charts/chart2_spend_by_segment.png', dpi=150)
plt.close()
print("Chart 2 saved.")

# ── CHART 3: Customer Distribution by Country ──────────────────
country_counts = df['Country'].value_counts()

plt.figure(figsize=(8, 8))
plt.pie(country_counts.values, labels=country_counts.index,
        autopct='%1.1f%%', colors=COLORS, startangle=140,
        wedgeprops={'edgecolor': 'white', 'linewidth': 2})
plt.title('Customer Distribution by Country', fontsize=15, fontweight='bold')
plt.tight_layout()
plt.savefig('charts/chart3_country_distribution.png', dpi=150)
plt.close()
print("Chart 3 saved.")

# ── CHART 4: Age Distribution by Segment ───────────────────────
plt.figure(figsize=(12, 6))
segments = df['Customer_Segment'].unique()
for i, seg in enumerate(segments):
    data = df[df['Customer_Segment'] == seg]['Age']
    plt.hist(data, bins=15, alpha=0.6, label=seg, color=COLORS[i])
plt.title('Age Distribution by Customer Segment', fontsize=15, fontweight='bold')
plt.xlabel('Age', fontsize=12)
plt.ylabel('Count', fontsize=12)
plt.legend(title='Segment')
plt.tight_layout()
plt.savefig('charts/chart4_age_distribution.png', dpi=150)
plt.close()
print("Chart 4 saved.")

# ── CHART 5: Preferred Category by Segment Heatmap ────────────
pivot = df.groupby(['Customer_Segment', 'Preferred_Category']).size().unstack(fill_value=0)

plt.figure(figsize=(12, 6))
sns.heatmap(pivot, annot=True, fmt='d', cmap='RdYlGn',
            linewidths=0.5, cbar_kws={'label': 'Customer Count'})
plt.title('Preferred Category by Customer Segment', fontsize=15, fontweight='bold')
plt.tight_layout()
plt.savefig('charts/chart5_category_segment_heatmap.png', dpi=150)
plt.close()
print("Chart 5 saved.")

# ── CHART 6: Device Usage by Segment ───────────────────────────
device_seg = df.groupby(['Customer_Segment', 'Device']).size().unstack(fill_value=0)

device_seg.plot(kind='bar', figsize=(12, 6), color=COLORS[:3])
plt.title('Device Usage by Customer Segment', fontsize=15, fontweight='bold')
plt.xlabel('Segment', fontsize=12)
plt.ylabel('Number of Customers', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.legend(title='Device')
plt.tight_layout()
plt.savefig('charts/chart6_device_usage.png', dpi=150)
plt.close()
print("Chart 6 saved.")

print("\n✅ All 6 charts saved to charts folder.")