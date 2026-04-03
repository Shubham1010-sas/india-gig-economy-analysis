import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('gig_clean.csv')
sns.set_theme(style='whitegrid')
plt.rcParams['figure.dpi'] = 150

# ── Chart 1 — Avg Earnings by City ───────────────────────
city_df = df.groupby('city')['earnings'].mean().sort_values(ascending=False).reset_index()

plt.figure(figsize=(8, 5))
sns.barplot(data=city_df, x='city', y='earnings', palette='Blues_d')
plt.title('Average Gig Worker Earnings by City (India)', fontsize=13, fontweight='bold')
plt.xlabel('City')
plt.ylabel('Avg Earnings (₹)')
plt.tight_layout()
plt.savefig('chart1_city_earnings.png')
plt.close()
print("✅ Chart 1 saved")

# ── Chart 2 — Peak vs Off-Peak ────────────────────────────
peak_df = df.groupby('peak_hour')['earnings'].mean().reset_index()

plt.figure(figsize=(6, 4))
sns.barplot(data=peak_df, x='peak_hour', y='earnings', palette='Oranges_d')
plt.title('Peak vs Off-Peak Avg Earnings', fontsize=13, fontweight='bold')
plt.xlabel('Hour Type')
plt.ylabel('Avg Earnings (₹)')
plt.tight_layout()
plt.savefig('chart2_peak_earnings.png')
plt.close()
print("✅ Chart 2 saved")

# ── Chart 3 — Hourly Heatmap ──────────────────────────────
hour_day = df.groupby(['day_name', 'hour'])['earnings'].mean().unstack()
day_order = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
hour_day = hour_day.reindex(day_order)

plt.figure(figsize=(14, 5))
sns.heatmap(hour_day, cmap='YlOrRd', linewidths=0.3)
plt.title('Earnings Heatmap — Day vs Hour', fontsize=13, fontweight='bold')
plt.xlabel('Hour of Day')
plt.ylabel('Day')
plt.tight_layout()
plt.savefig('chart3_heatmap.png')
plt.close()
print("✅ Chart 3 saved")

# ── Chart 4 — Earnings Distribution by Category ───────────
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x='category', y='earnings', palette='Set2')
plt.title('Earnings Distribution by Gig Category', fontsize=13, fontweight='bold')
plt.xlabel('Category')
plt.ylabel('Earnings (₹)')
plt.ylim(0, 60)
plt.tight_layout()
plt.savefig('chart4_category_boxplot.png')
plt.close()
print("✅ Chart 4 saved")

print("\n✅ All 4 charts saved in your project folder!")