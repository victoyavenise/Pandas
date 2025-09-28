import pandas as pd

# ================================
# Pandas Notes 7: Reshaping data
# Plotting basic stats and data exploration
# ================================


# Example artist dataset
artist = pd.DataFrame({
    "Name": ["Beyoncé", "Rihanna", "Teyana Taylor", "Adele", "SZA", "Lizzo", "Doja Cat"],
    "Age": [41, 35, 33, 36, 34, 36, 28],
    "Genre": ["Pop/R&B", "Pop/R&B", "R&B", "Pop", "R&B", "Pop/Rap", "Pop/Rap"],
    "Awards": [28, 9, 3, 15, 5, 4, 2]
})

# 1. First 5 rows
print(artist.head())
# Out:
#           Name  Age    Genre  Awards
# 0       Beyoncé   41  Pop/R&B      28
# 1       Rihanna   35  Pop/R&B       9
# 2  Teyana Taylor  33      R&B       3
# 3         Adele   36      Pop      15
# 4           SZA   34      R&B       5

# 2. Sort artists by Age
print(artist.sort_values(by="Age"))
# Oldest → youngest

# 3. Sort by Genre and Age descending
print(artist.sort_values(by=["Genre", "Age"], ascending=False))
# Sort within genre

# 4. Group by Genre and take first 2 artists (like head per group)
artist_subset = artist.groupby("Genre").head(2)
print(artist_subset)

# 5. Pivot: create wide format
# Example: streams per platform
streams_long = pd.DataFrame({
    "Artist": ["Beyoncé", "Beyoncé", "Rihanna", "Rihanna", "Adele", "Adele"],
    "Platform": ["Spotify", "Apple", "Spotify", "Apple", "Spotify", "Apple"],
    "Streams": [100, 80, 90, 70, 120, 110]
})
streams_wide = streams_long.pivot(index="Artist", columns="Platform", values="Streams")
print(streams_wide)
# Out:
# Platform   Apple  Spotify
# Artist                    
# Adele        110      120
# Beyoncé       80      100
# Rihanna       70       90

# 6. Pivot table with aggregation
print(streams_long.pivot_table(index="Artist", columns="Platform", values="Streams", aggfunc="mean"))

# 7. Reset index and melt (wide → long)
streams_melted = streams_wide.reset_index().melt(
    id_vars="Artist",
    value_vars=["Spotify", "Apple"],
    var_name="Platform",
    value_name="Streams"
)
print(streams_melted)
# Out:
#       Artist Platform  Streams
# 0       Adele  Spotify      120
# 1     Beyoncé  Spotify      100
# 2     Rihanna  Spotify       90
# 3       Adele    Apple      110
# 4     Beyoncé    Apple       80
# 5     Rihanna    Apple       70

#✅ Key points 
# - sort_values(): sort rows by column(s)
# - pivot(): reshape without aggregation
# - pivot_table(): reshape with aggregation
# - melt(): reverse of pivot (wide → long)
