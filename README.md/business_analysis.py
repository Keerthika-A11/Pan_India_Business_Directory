"""
Pan-India Business Directory - Python Analysis Module
Connects to MySQL (business_db) and generates 3 summary charts.
"""

import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# STEP 1: Connect to MySQL (change password below)
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_PASSWORD_HERE",
    database="business_db"
)

# STEP 2: Load all data into a pandas DataFrame
df = pd.read_sql("SELECT * FROM businesses", conn)
conn.close()

print("Total records loaded:", len(df))
print(df.head())

# STEP 3: Chart 1 - Running vs Closed overview
plt.figure(figsize=(6, 4))
sns.countplot(data=df, x="status", hue="status", palette="Set2", legend=False)
plt.title("Business Status Overview")
plt.xlabel("Status")
plt.ylabel("Number of Businesses")
plt.tight_layout()
plt.savefig("chart1_status_overview.png")
plt.close()

# STEP 4: Chart 2 - Top 10 cities by business count
top_cities = df["city"].value_counts().head(10)
plt.figure(figsize=(8, 5))
sns.barplot(x=top_cities.values, y=top_cities.index, hue=top_cities.index, palette="viridis", legend=False)
plt.title("Top 10 Cities by Business Count")
plt.xlabel("Number of Businesses")
plt.ylabel("City")
plt.tight_layout()
plt.savefig("chart2_top_cities.png")
plt.close()

# STEP 5: Chart 3 - Category-wise Running vs Closed
plt.figure(figsize=(10, 6))
sns.countplot(data=df, y="category", hue="status")
plt.title("Category-wise Business Status")
plt.xlabel("Count")
plt.ylabel("Category")
plt.tight_layout()
plt.savefig("chart3_category_status.png")
plt.close()

print("Done! Check this folder for 3 saved chart images.")