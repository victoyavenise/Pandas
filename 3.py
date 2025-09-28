# ================================
# Pandas Notes  3: Selecting subsets of a DataFrame 
# ================================

import pandas as pd

# Make up some “artist” data 
artist = pd.DataFrame({
    "Name": ["Beyoncé Knowles", "Rihanna Fenty", "Teyana Taylor"],
    "Age": [41, 35, 33],
    "Genre": ["Pop/R&B", "Pop/R&B", "R&B"],
    "Albums": [7, 9, 3],
    "Awards": [28, 9, 5]
})

# -----------------------------
# Select a single column
# -----------------------------
ages = artist["Age"]
print(ages.head())
# 0    41
# 1    35
# 2    33
# Name: Age, dtype: int64

print(type(artist["Age"]))
# <class 'pandas.core.series.Series'>

print(artist["Age"].shape)
# (3,)

# -----------------------------
# Select multiple columns
# -----------------------------
age_genre = artist[["Age", "Genre"]]
print(age_genre.head())
#    Age    Genre
# 0   41  Pop/R&B
# 1   35  Pop/R&B
# 2   33      R&B

print(type(artist[["Age", "Genre"]]))
# <class 'pandas.core.frame.DataFrame'>

print(artist[["Age", "Genre"]].shape)
# (3, 2)

# -----------------------------
# Filter rows based on a condition
# -----------------------------
above_35 = artist[artist["Age"] > 35]
print(above_35.head())
#             Name  Age    Genre  Albums  Awards
# 0  Beyoncé Knowles   41  Pop/R&B       7      28

print(above_35.shape)
# (1, 5)

# -----------------------------
# Filter rows with isin()
# (e.g. artists in these genres)
# -----------------------------
pop_rnb = artist[artist["Genre"].isin(["Pop/R&B"])]
print(pop_rnb.head())
#             Name  Age    Genre  Albums  Awards
# 0  Beyoncé Knowles   41  Pop/R&B       7      28
# 1    Rihanna Fenty   35  Pop/R&B       9       9

# -----------------------------
# Filter rows with notna()
# (here pretend Awards could be missing)
# -----------------------------
awards_no_na = artist[artist["Awards"].notna()]
print(awards_no_na.head())
#             Name  Age    Genre  Albums  Awards
# 0  Beyoncé Knowles   41  Pop/R&B       7      28
# 1    Rihanna Fenty   35  Pop/R&B       9       9
# 2    Teyana Taylor   33      R&B       3       5

print(awards_no_na.shape)
# (3, 5)

# -----------------------------
# Select specific rows & columns with loc
# (names of artists older than 35)
# -----------------------------
adult_names = artist.loc[artist["Age"] > 35, "Name"]
print(adult_names.head())
# 0    Beyoncé Knowles
# Name: Name, dtype: object

# -----------------------------
# Select rows & columns by position with iloc
# (rows 0-2, columns 1-3)
# -----------------------------
print(artist.iloc[0:3, 1:4])
#    Age    Genre  Albums
# 0   41  Pop/R&B       7
# 1   35  Pop/R&B       9
# 2   33      R&B       3

# -----------------------------
# Assign new values using iloc
# (set first 2 artists' genre to 'Pop')
# -----------------------------
artist.iloc[0:2, 2] = "Pop"
print(artist.head())
#             Name  Age Genre  Albums  Awards
# 0  Beyoncé Knowles   41   Pop       7      28
# 1    Rihanna Fenty   35   Pop       9       9
# 2    Teyana Taylor   33   R&B       3       5


✅ Key points 
# - Square brackets [] for single or multiple column selection
# - Use a condition inside [] to filter rows
# - Use .isin([...]) to filter by list of values
# - Use .notna() to filter out missing values
# - Use .loc[rows, cols] for label-based selection
# - Use .iloc[rows, cols] for position-based selection
# - You can assign new values to selections with loc/iloc

