import pandas as pd
import numpy as np

# ── Load Data ─────────────────────────────────────────────
df = pd.read_csv('uber.csv')

print("Shape:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nFirst 5 rows:")
print(df.head())
print("\nData types:")
print(df.info())

import pandas as pd
import numpy as np

# ── 1. Load ───────────────────────────────────────────────
df = pd.read_csv('uber.csv')

# ── 2. Clean ──────────────────────────────────────────────
df = df.drop(columns=['Unnamed: 0', 'key'])
df = df.dropna()
df = df[df['fare_amount'] > 0]
df = df[df['passenger_count'] > 0]
df = df[df['passenger_count'] <= 6]

# ── 3. Parse datetime ─────────────────────────────────────
df['pickup_datetime'] = pd.to_datetime(df['pickup_datetime'])
df['hour']      = df['pickup_datetime'].dt.hour
df['day_name']  = df['pickup_datetime'].dt.day_name()
df['month']     = df['pickup_datetime'].dt.month
df['year']      = df['pickup_datetime'].dt.year

# ── 4. Assign Indian Cities randomly (realistic distribution)
np.random.seed(42)
cities = ['Delhi', 'Mumbai', 'Bangalore', 'Hyderabad', 'Chennai', 'Kolkata']
weights = [0.25, 0.25, 0.20, 0.15, 0.10, 0.05]
df['city'] = np.random.choice(cities, size=len(df), p=weights)

# ── 5. Assign gig category ────────────────────────────────
categories = ['Cab', 'Food Delivery', 'Package Delivery']
cat_weights = [0.50, 0.30, 0.20]
df['category'] = np.random.choice(categories, size=len(df), p=cat_weights)

# ── 6. Engineer earnings columns ──────────────────────────
df['earnings']        = df['fare_amount'] * 0.75  # worker gets 75% of fare
df['peak_hour']       = df['hour'].apply(lambda x: 'Peak' if x in [8,9,10,17,18,19,20] else 'Off-Peak')
df['income_category'] = pd.cut(df['earnings'],
                                bins=[0, 5, 15, 30, 1000],
                                labels=['Low', 'Medium', 'High', 'Very High'])

# ── 7. Save clean file ────────────────────────────────────
df.to_csv('gig_clean.csv', index=False)

print("✅ Done! Clean dataset shape:", df.shape)
print("\nSample:")
print(df[['city', 'category', 'earnings', 'peak_hour', 'hour', 'day_name']].head(10))
print("\nCity distribution:")
print(df['city'].value_counts())