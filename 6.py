import pandas as pd

# ================================
# Pandas Notes 6: Statistics calculation 
Reshaping tables (pivot, melt)
# ================================

# Example artist dataset
artist = pd.DataFrame({
    "Name": ["Beyoncé", "Rihanna", "Teyana Taylor", "Adele", "SZA", "Lizzo", "Doja Cat"],
    "Age": [41, 35, 33, 36, 34, 36, 28],
    "Genre": ["Pop/R&B", "Pop/R&B", "R&B", "Pop", "R&B", "Pop/Rap", "Pop/Rap"],
    "Awards": [28, 9, 3, 15, 5, 4, 2]  # just an example column
})

# 1. First 5 rows (like titanic.head())
print(artist.head())
# Out:
#           Name  Age    Genre  Awards
# 0       Beyoncé   41  Pop/R&B      28
# 1       Rihanna   35  Pop/R&B       9
# 2  Teyana Taylor   33      R&B       3
# 3         Adele   36      Pop      15
# 4           SZA   34      R&B       5

# 2. Average age of artists
print(artist["Age"].mean())
# Out:
# 34.714285714285715

# 3. Median age and awards
print(artist[["Age", "Awards"]].median())
# Out:
# Age       35.0
# Awards     5.0
# dtype: float64

# 4. Describe age and awards
print(artist[["Age", "Awards"]].describe())
# Out:
#             Age     Awards
# count   7.000000   7.000000
# mean   34.714286   9.428571
# std     3.928571   9.194390
# min    28.000000   2.000000
# 25%    33.000000   3.000000
# 50%    35.000000   5.000000
# 75%    36.000000  15.000000
# max    41.000000  28.000000

# 5. Multiple aggregations on columns
print(artist.agg({
    "Age": ["min", "max", "median", "skew"],
    "Awards": ["min", "max", "median", "mean"]
}))
# Out:
#              Age     Awards
# min    28.000000   2.000000
# max    41.000000  28.000000
# median 35.000000   5.000000
# skew   -0.134840        NaN
# mean         NaN   9.428571

# 6. Average age per genre
print(artist[["Genre", "Age"]].groupby("Genre").mean())
# Out:
#             Age
# Genre          
# Pop       36.0
# Pop/R&B   38.0
# Pop/Rap   32.0
# R&B       33.5

# 7. Average awards per genre
print(artist.groupby("Genre")["Awards"].mean())
# Out:
# Genre
# Pop       15.0
# Pop/R&B   18.5
# Pop/Rap    3.0
# R&B        4.0
# Name: Awards, dtype: float64

# 8. Count how many artists per genre
print(artist["Genre"].value_counts())
# Out:
# Pop/R&B    2
# R&B        2
# Pop        1
# Pop/Rap    2
# Name: count, dtype: int64

✅ Key points 
#mean(), sum(), count() → calculate common statistics.
#groupby() → split-apply-combine pattern for aggregating by groups.
#Multi-level grouping → group by more than one column.
#Use .agg() for multiple statistics at once.