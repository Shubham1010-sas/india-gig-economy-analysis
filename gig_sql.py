import pandas as pd
import sqlite3

# ── 1. Load clean data into SQLite database ───────────────
df = pd.read_csv('gig_clean.csv')
conn = sqlite3.connect('gig_database.db')
df.to_sql('gig_workers', conn, if_exists='replace', index=False)
print("✅ Database created successfully")

# ── 2. Query 1 — Avg earnings by city ────────────────────
q1 = pd.read_sql_query("""
    SELECT city,
           ROUND(AVG(earnings), 2) AS avg_earnings,
           COUNT(*)                AS total_trips,
           ROUND(SUM(earnings), 2) AS total_earnings
    FROM gig_workers
    GROUP BY city
    ORDER BY avg_earnings DESC
""", conn)
print("\n📊 Avg Earnings by City:")
print(q1)

# ── 3. Query 2 — Peak vs Off-Peak earnings ────────────────
q2 = pd.read_sql_query("""
    SELECT peak_hour,
           ROUND(AVG(earnings), 2) AS avg_earnings,
           COUNT(*)                AS total_trips
    FROM gig_workers
    GROUP BY peak_hour
""", conn)
print("\n📊 Peak vs Off-Peak:")
print(q2)

# ── 4. Query 3 — Earnings by category ────────────────────
q3 = pd.read_sql_query("""
    SELECT category,
           ROUND(AVG(earnings), 2) AS avg_earnings,
           COUNT(*)                AS total_trips,
           ROUND(SUM(earnings), 2) AS total_earnings
    FROM gig_workers
    GROUP BY category
    ORDER BY avg_earnings DESC
""", conn)
print("\n📊 Earnings by Category:")
print(q3)

# ── 5. Query 4 — Top earning hours ───────────────────────
q4 = pd.read_sql_query("""
    SELECT hour,
           ROUND(AVG(earnings), 2) AS avg_earnings,
           COUNT(*)                AS total_trips
    FROM gig_workers
    GROUP BY hour
    ORDER BY avg_earnings DESC
    LIMIT 5
""", conn)
print("\n📊 Top 5 Earning Hours:")
print(q4)

# ── 6. Query 5 — Day wise earnings ───────────────────────
q5 = pd.read_sql_query("""
    SELECT day_name,
           ROUND(AVG(earnings), 2) AS avg_earnings,
           COUNT(*)                AS total_trips
    FROM gig_workers
    GROUP BY day_name
    ORDER BY avg_earnings DESC
""", conn)
print("\n📊 Earnings by Day:")
print(q5)

# ── 7. Export all results to Excel ───────────────────────
with pd.ExcelWriter('gig_sql_results.xlsx') as writer:
    q1.to_excel(writer, sheet_name='City Earnings',    index=False)
    q2.to_excel(writer, sheet_name='Peak vs OffPeak',  index=False)
    q3.to_excel(writer, sheet_name='Category Earnings', index=False)
    q4.to_excel(writer, sheet_name='Top Hours',        index=False)
    q5.to_excel(writer, sheet_name='Day Wise',         index=False)

print("\n✅ Excel file saved as gig_sql_results.xlsx")
conn.close()