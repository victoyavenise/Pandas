
# README – Pandas Getting Started Tutorials (Tutorials 1–10)

This repository contains **10 tutorials** introducing the core functionalities of **pandas**, a powerful Python library for data manipulation and analysis. Each tutorial focuses on a specific topic, progressively building your ability to work with tabular, time series, and textual data.

---

## Tutorials Overview and Examples

```python
import pandas as pd

# Tutorial 1 – Series
s = pd.Series([10, 20, 30])
s.mean()       # Calculate mean
s[0]           # Access first element

# Tutorial 2 – DataFrames
df = pd.DataFrame({'Name': ['Alice', 'Bob'], 'Age': [25, 30]})
df['Age']           # Select column
df[df['Age']>25]    # Filter rows

# Tutorial 3 – Reading/Writing
df = pd.read_csv("data/file.csv")
df.to_csv("output.csv", index=False)

# Tutorial 4 – Selection & Derived Columns
df['Double_Age'] = df['Age'] * 2
df.loc[df['Age']>25, 'Name']

# Tutorial 5 – Summary Statistics
df.groupby('City')['Population'].mean()
df['Salary'].sum()

# Tutorial 6 – Reshaping Tables
df.pivot(index='Date', columns='City', values='Temperature')
df.melt(id_vars=['Date'], value_vars=['City1','City2'])

# Tutorial 7 – Plotting
df['Sales'].plot(kind='bar', figsize=(10,5))
df.plot(x='Date', y='Revenue', style='-o')

# Tutorial 8 – Combining Tables
combined = pd.concat([df1, df2], axis=0)
merged = pd.merge(df, stations, on='location', how='left')

# Tutorial 9 – Time Series
df['datetime'] = pd.to_datetime(df['datetime'])
df.resample('D').mean()
df['month'] = df['datetime'].dt.month

# Tutorial 10 – Textual Data
df['Surname'] = df['Name'].str.split(',').str.get(0)
df[df['Name'].str.contains('Countess')]
df['Sex_short'] = df['Sex'].replace({'male':'M','female':'F'})

