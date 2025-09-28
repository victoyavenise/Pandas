import pandas as pd

# ================================
# Pandas Notes 10: Manipulating textual data
# ================================

# Example: Artist data
artist_data = pd.DataFrame({
    "Artist": [
        "Beyoncé Knowles", "Rihanna Fenty", "Adele Laurie Blue Adkins",
        "SZA", "Lizzo", "Doja Cat"
    ],
    "Genre": ["Pop", "Pop", "Pop", "R&B", "Pop", "Pop"],
    "Country": ["USA", "Barbados", "UK", "USA", "USA", "USA"],
    "Streams": [1000000, 900000, 1200000, 250000, 400000, 550000]
})

# ----------------------------
# Make all artist names lowercase
artist_data["Artist_lower"] = artist_data["Artist"].str.lower()
print(artist_data["Artist_lower"])

# ----------------------------
# Extract first name (everything after the first space)
artist_data["First_Name"] = artist_data["Artist"].str.split(" ").str.get(0)
print(artist_data["First_Name"])

# ----------------------------
# Extract last name (everything after the first space)
artist_data["Last_Name"] = artist_data["Artist"].str.split(" ").str.get(-1)
print(artist_data["Last_Name"])

# ----------------------------
# Find artists with 'Cat' in their name
cat_artists = artist_data[artist_data["Artist"].str.contains("Cat")]
print(cat_artists)
# Output: Doja Cat

# ----------------------------
# Longest artist name
longest_name_index = artist_data["Artist"].str.len().idxmax()
longest_name = artist_data.loc[longest_name_index, "Artist"]
print("Longest name:", longest_name)
# Output: Adele Laurie Blue Adkins

# ----------------------------
# Replace genres with shorthand codes
artist_data["Genre_short"] = artist_data["Genre"].replace({
    "Pop": "P", "R&B": "R"
})
print(artist_data["Genre_short"])
# Output: P, P, P, R, P, P

# ✅ Key points for artist textual data:
# str.lower() → lowercase strings.
# str.split() + str.get() → extract parts of strings (like first/last names).
# str.contains() → filter rows based on substring presence.
# str.len() + idxmax() → find longest string in a column.
# replace({}) → map values in a column to shorthand codes or new labels