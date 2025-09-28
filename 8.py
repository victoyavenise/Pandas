import pandas as pd


# ================================
# Pandas Notes 8: Combining tables & database-style joins
#Combining tables, concatenation, merging, joins
# ================================

# Example: Artist streams on two platforms (Spotify and Apple Music)
spotify = pd.DataFrame({
    "Name": ["Beyoncé", "Rihanna", "Teyana Taylor", "Adele"],
    "Genre": ["Pop/R&B", "Pop/R&B", "R&B", "Pop"],
    "Streams": [100, 90, 40, 120]
})

apple = pd.DataFrame({
    "Name": ["SZA", "Lizzo", "Doja Cat", "Adele"],
    "Genre": ["R&B", "Pop/Rap", "Pop/Rap", "Pop"],
    "Streams": [25, 40, 55, 110]
})

# ----------------------------
# Concatenate tables (row-wise)
all_streams = pd.concat([spotify, apple], axis=0)
print(all_streams.head())
# Out:
#            Name    Genre  Streams
# 0       Beyoncé  Pop/R&B      100
# 1       Rihanna  Pop/R&B       90
# 2  Teyana Taylor      R&B       40
# 3          Adele      Pop      120
# 0           SZA      R&B       25

# Check shapes
print(spotify.shape)  # (4, 3)
print(apple.shape)    # (4, 3)
print(all_streams.shape)  # (8, 3)

# ----------------------------
# Merge tables using a common identifier
# Example: Adding artist awards info
awards = pd.DataFrame({
    "Name": ["Beyoncé", "Rihanna", "Teyana Taylor", "Adele", "SZA", "Lizzo", "Doja Cat"],
    "Awards": [28, 9, 3, 15, 5, 4, 2]
})

# Merge all_streams with awards (left join)
all_streams = pd.merge(all_streams, awards, how="left", on="Name")
print(all_streams.head())
# Out:
#            Name    Genre  Streams  Awards
# 0       Beyoncé  Pop/R&B      100      28
# 1       Rihanna  Pop/R&B       90       9
# 2  Teyana Taylor      R&B       40       3
# 3          Adele      Pop      120      15
# 4           SZA      R&B       25       5

# ----------------------------
# Merge tables with different column names
# Suppose another table has "Artist" instead of "Name"
extra_data = pd.DataFrame({
    "Artist": ["Beyoncé", "Rihanna", "Doja Cat"],
    "Country": ["USA", "Barbados", "USA"]
})

# Merge using left_on and right_on
all_streams = pd.merge(all_streams, extra_data, how="left", left_on="Name", right_on="Artist")
print(all_streams.head())
# Out:
#            Name    Genre  Streams  Awards Artist    Country
# 0       Beyoncé  Pop/R&B      100      28 Beyoncé       USA
# 1       Rihanna  Pop/R&B       90       9 Rihanna  Barbados
# 2  Teyana Taylor      R&B       40       3     NaN       NaN
# 3          Adele      Pop      120      15     NaN       NaN
# 4           SZA      R&B       25       5     NaN       NaN


#✅ Key points 
#pd.concat([...], axis=0) → combines tables row-wise. Axis 1 would combine column-wise.
#pd.merge(..., on=...) → joins tables on a common column.
#left_on and right_on → use when column names differ between tables.
#how="left" → keep all rows from the left table; other options: "inner", "right", "outer".