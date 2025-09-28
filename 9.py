import pandas as pd
import matplotlib.pyplot as plt

# ================================
# Pandas Notes 9: Working with time series data
# ================================

# Example: Artist streams over time
artist_streams = pd.DataFrame({
    "Artist": ["Beyoncé", "Rihanna", "Adele", "SZA", "Lizzo", "Doja Cat"],
    "Country": ["USA", "Barbados", "UK", "USA", "USA", "USA"],
    "Datetime": [
        "2025-09-01 10:00:00", "2025-09-01 11:00:00", "2025-09-01 12:00:00",
        "2025-09-02 10:00:00", "2025-09-02 11:00:00", "2025-09-02 12:00:00"
    ],
    "Streams": [100, 90, 120, 25, 40, 55]
})

# ----------------------------
# Convert Datetime to pandas datetime object
artist_streams["Datetime"] = pd.to_datetime(artist_streams["Datetime"])
print(artist_streams.dtypes)
# Out:
# Artist              object
# Country             object
# Datetime    datetime64[ns]
# Streams              int64

# ----------------------------
# Extract month from datetime
artist_streams["Month"] = artist_streams["Datetime"].dt.month
artist_streams["Weekday"] = artist_streams["Datetime"].dt.weekday  # Monday=0
artist_streams["Hour"] = artist_streams["Datetime"].dt.hour

print(artist_streams.head())
# Out:
#     Artist   Country            Datetime  Streams  Month  Weekday  Hour
# 0  Beyoncé       USA 2025-09-01 10:00:00      100      9        0    10
# 1  Rihanna   Barbados 2025-09-01 11:00:00       90      9        0    11

# ----------------------------
# Average streams by weekday
avg_weekday = artist_streams.groupby(
    ["Weekday", "Artist"]
)["Streams"].mean()

print(avg_weekday)
# Example output:
# Weekday  Artist
# 0        Beyoncé     100.0
#          Rihanna      90.0
# 1        SZA          25.0
#          Lizzo        40.0
#          Doja Cat     55.0

# ----------------------------
# Average streams by hour
fig, ax = plt.subplots(figsize=(10, 4))
artist_streams.groupby("Hour")["Streams"].mean().plot(kind="bar", rot=0, ax=ax)
plt.xlabel("Hour of the day")
plt.ylabel("Average Streams")
plt.title("Average Artist Streams by Hour")
plt.show()

# ----------------------------
# Pivot table: each artist as a column
pivot_streams = artist_streams.pivot(index="Datetime", columns="Artist", values="Streams")
print(pivot_streams.head())
# Out:
# Artist              Adele  Beyoncé  Doja Cat  Lizzo  Rihanna  SZA
# Datetime
# 2025-09-01 10:00:00   NaN     100.0       NaN    NaN      NaN  NaN
# 2025-09-01 11:00:00   NaN       NaN       NaN    NaN     90.0  NaN

# ----------------------------
# Slice by date range
pivot_streams["2025-09-01":"2025-09-02"].plot(figsize=(10, 4))
plt.title("Artist Streams over Selected Days")
plt.show()

# ----------------------------
# Resample to daily streams (sum)
daily_streams = pivot_streams.resample("D").sum()
daily_streams.plot(style="-o", figsize=(10, 5))
plt.title("Daily Total Streams by Artist")
plt.show()


✅ Key points 
#pd.to_datetime() → convert string to datetime object.
#.dt accessor → extract properties like month, weekday, hour.
#groupby → compute statistics per time unit (weekday, hour, month).
#pivot() → convert long table to wide format with each artist as a column.
#DatetimeIndex → enables slicing by date strings.
#resample() → aggregate data to another frequency (D=daily, M=monthly, H=hourly).