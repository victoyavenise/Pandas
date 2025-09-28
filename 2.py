# =========================
# Pandas Notes 2: Read and Write Tabular Data
# =========================

import pandas as pd

# -------------------------
# 1. Creating example data 
# -------------------------
artist = pd.DataFrame({
    "Name": ["Beyoncé Knowles", "Rihanna Fenty", "Teyana Taylor"],
    "Age": [41, 35, 33],
    "Genre": ["Pop/R&B", "Pop/R&B", "R&B"],
    "Albums": [7, 9, 3]
})

print("Artist DataFrame:\n", artist)
# Expected output:
# Artist DataFrame:
#             Name  Age    Genre  Albums
# 0  Beyoncé Knowles   41  Pop/R&B       7
# 1    Rihanna Fenty   35  Pop/R&B       9
# 2    Teyana Taylor   33      R&B       3

# -------------------------
# 2. Save to CSV
# -------------------------
artist.to_csv("artist.csv", index=False)
print("\nSaved artist DataFrame to 'artist.csv'")
# Expected output:
# Saved artist DataFrame to 'artist.csv'

# -------------------------
# 3. Read from CSV
# -------------------------
artist_csv = pd.read_csv("artist.csv")
print("\nRead artist CSV:\n", artist_csv)
# Expected output:
# Read artist CSV:
#             Name  Age    Genre  Albums
# 0  Beyoncé Knowles   41  Pop/R&B       7
# 1    Rihanna Fenty   35  Pop/R&B       9
# 2    Teyana Taylor   33      R&B       3

# -------------------------
# 4. View first N rows (head)
# -------------------------
print("\nFirst 2 rows:\n", artist_csv.head(2))
# Expected output:
# First 2 rows:
#             Name  Age    Genre  Albums
# 0  Beyoncé Knowles   41  Pop/R&B       7
# 1    Rihanna Fenty   35  Pop/R&B       9

# -------------------------
# 5. View last N rows (tail)
# -------------------------
print("\nLast 2 rows:\n", artist_csv.tail(2))
# Expected output:
# Last 2 rows:
#             Name  Age    Genre  Albums
# 1    Rihanna Fenty   35  Pop/R&B       9
# 2    Teyana Taylor   33      R&B       3

# -------------------------
# 6. Check data types
# -------------------------
print("\nData types:\n", artist_csv.dtypes)
# Expected output:
# Data types:
# Name      object
# Age        int64
# Genre     object
# Albums     int64
# dtype: object

# -------------------------
# 7. Save to Excel
# -------------------------
artist_csv.to_excel("artist.xlsx", sheet_name="Artist", index=False)
print("\nSaved artist DataFrame to 'artist.xlsx'")
# Expected output:
# Saved artist DataFrame to 'artist.xlsx'

# -------------------------
# 8. Read from Excel
# -------------------------
artist_excel = pd.read_excel("artist.xlsx", sheet_name="Artist")
print("\nRead artist Excel:\n", artist_excel)
# Expected output:
# Read artist Excel:
#             Name  Age    Genre  Albums
# 0  Beyoncé Knowles   41  Pop/R&B       7
# 1    Rihanna Fenty   35  Pop/R&B       9
# 2    Teyana Taylor   33      R&B       3

# -------------------------
# 9. Technical summary
# -------------------------
print("\nDataFrame info():")
artist_excel.info()
# Expected console output for info() (will print something like):
# <class 'pandas.core.frame.DataFrame'>
# RangeIndex: 3 entries, 0 to 2
# Data columns (total 4 columns):
#  #   Column  Non-Null Count  Dtype 
# ---  ------  --------------  ----- 
#  0   Name    3 non-null      object
#  1   Age     3 non-null      int64 
#  2   Genre   3 non-null      object
#  3   Albums  3 non-null      int64 
# dtypes: int64(2), object(2)
# memory usage: 224.0+ bytes

✅ Key points 
# - Use read_csv() or read_excel() to load data into pandas
# - Use to_csv() or to_excel() to save data from pandas
# -.head() → shows the first rows of your DataFrame/Series.

#-.tail() → shows the last rows of your DataFrame/Series.
# - dtypes attribute shows the data type of each column
# - info() shows a technical summary of the DataFrame
