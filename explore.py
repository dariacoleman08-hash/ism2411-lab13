# 1. A boolean filter selects only the rows of data that meet a specific condition. For example, filtering by South shows only South region sales.
# 2. df["revenue"] returns a Series, while df[["revenue"]] returns a DataFrame. This matters when working with functions that expect either
# a single column or a two-dimensional table.
# 3. I would choose pandas over Excel because it makes it easier to automate data analysis, work with large datasets, and repeat tasks
# without manually editing spreadsheets.#



import pandas as pd

#Exercise 1: Load It

from pathlib import Path

folder = Path(__file__).resolve().parent
df = pd.read_csv(folder / "data" / "retail_sales.csv")

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# Exercise 2: Filter by Region

south = df[df['region'] == 'South']

print("\nExercise 2: Filter by Region")
print(len(south))
print(south.head())

# Exercise 3: Top 5 by Revenue

top_5 = df.sort_values('revenue', ascending=False).head(5)

print("\nExercise 3: Top 5 by Revenue")
print(top_5)

# Exercise 4: Two-Condition Filter

big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

print("\nExercise 4: Two-Condition Filter")
print(len(big_south))
print(big_south.head())

#Exercise 5: A New Column

df['per_unit'] = df['revenue'] / df['quantity']

print("\nExercise 5: A New Column")
print(df.head())
print(df['per_unit'].mean())

# Exercise 6: Unique Values

print("\nExercise 6: Unique Values")
print(df['region'].unique())
print(df['region'].value_counts())

# Exercise 7: Select Columns

df_subset = df[['region', 'product', 'revenue']]

print("\nExercise 7: Select Columns")
print(df_subset.shape)

# Exercise 8 

df.to_csv('data/explored.csv', index=False)