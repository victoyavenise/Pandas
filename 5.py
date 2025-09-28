import pandas as pd
# ================================
# Pandas Notes 5: Working with multiple tables
# ================================


# Create a small DataFrame of artists
artist = pd.DataFrame(
    {
        "name": ["Beyoncé", "Rihanna", "Teyana Taylor"],
        "age": [41, 36, 33],
        "genre": ["Pop/R&B", "Pop", "R&B"],
        "albums": [7, 8, 3]  # number of studio albums each has released
    }
)

# Preview the first 5 rows of the DataFrame
print(artist.head())
# Out[1]:
#            name  age    genre  albums
# 0        Beyoncé   41  Pop/R&B       7
# 1        Rihanna   36      Pop       8
# 2  Teyana Taylor   33      R&B       3

# Create a new column showing estimated songs (albums * 12 songs each)
artist["estimated_songs"] = artist["albums"] * 12

print(artist.head())
# Out[2]:
#            name  age    genre  albums  estimated_songs
# 0        Beyoncé   41  Pop/R&B       7              84
# 1        Rihanna   36      Pop       8              96
# 2  Teyana Taylor   33      R&B       3              36

# Create a ratio column: age divided by number of albums
artist["age_per_album"] = artist["age"] / artist["albums"]

print(artist.head())
# Out[3]:
#            name  age    genre  albums  estimated_songs  age_per_album
# 0        Beyoncé   41  Pop/R&B       7              84       5.857143
# 1        Rihanna   36      Pop       8              96       4.500000
# 2  Teyana Taylor   33      R&B       3              36      11.000000

# Rename columns to something else (for example uppercase column names)
artist_renamed = artist.rename(
    columns={
        "name": "ARTIST",
        "age": "AGE",
        "genre": "GENRE",
        "albums": "ALBUMS",
        "estimated_songs": "ESTIMATED_SONGS",
        "age_per_album": "AGE_PER_ALBUM"
    }
)

print(artist_renamed.head())
# Out[4]:
#          ARTIST  AGE    GENRE  ALBUMS  ESTIMATED_SONGS  AGE_PER_ALBUM
# 0        Beyoncé   41  Pop/R&B       7              84       5.857143
# 1        Rihanna   36      Pop       8              96       4.500000
# 2  Teyana Taylor   33      R&B       3              36      11.000000

# Lowercase all column names automatically
artist_renamed = artist_renamed.rename(columns=str.lower)

print(artist_renamed.head())
# Out[5]:
#          artist  age    genre  albums  estimated_songs  age_per_album
# 0        Beyoncé   41  Pop/R&B       7              84       5.857143
# 1        Rihanna   36      Pop       8              96       4.500000
# 2  Teyana Taylor   33      R&B       3              36      11.000000

bjective: Learn to combine, merge, and join data from multiple tables.


✅ Key points 
#pd.concat() → combine tables row-wise or column-wise.
#keys argument → create hierarchical indexes when concatenating.
#pd.merge() → join tables using a common identifier (like a SQL join).
#left_on / right_on → merge tables when column names differ.
#Add metadata (like station coordinates or parameter descriptions) to a dataset.