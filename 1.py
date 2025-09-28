# =========================
# Pandas Notes –1: Introduction
# =========================

# 1. Import pandas
import pandas as pd

# 2. Creating a DataFrame
# Music artist data
df = pd.DataFrame({
    "Name": [
        "Beyoncé Knowles",
        "Rihanna Fenty",
        "Teyana Taylor",
    ],
    "Age": [41, 35, 33],  # example ages
    "Genre": ["Pop/R&B", "Pop/R&B", "R&B"],
})

print("DataFrame:\n", df)

# 3. Accessing a single column: Series
ages = df["Age"]
print("\nAge column as Series:\n", ages)

# Creating a Series from scratch
ages_series = pd.Series([41, 35, 33], name="Age")
print("\nSeries created from scratch:\n", ages_series)

# 4. Doing calculations
# Maximum age
max_age_df = df["Age"].max()
max_age_series = ages_series.max()
print("\nMaximum Age (DataFrame):", max_age_df)
print("Maximum Age (Series):", max_age_series)

# 5. Basic statistics
print("\nDescriptive statistics of numerical data:\n", df.describe())


#✅ Key points 
# - Import pandas: import pandas as pd
# - DataFrame: main table structure in pandas
# - Series: single column of a DataFrame
# - You can perform calculations and describe data easily
