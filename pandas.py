
# 1. Import pandas
import pandas as pd
import numpy as np

# 2. Create a DataFrame from dict
df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6]})

# 3. Create a Series
s = pd.Series([1, 2, 3, 4], index=['a', 'b', 'c', 'd'])

# 4. Read CSV
df = pd.read_csv('file.csv')

# 5. Read Excel
df = pd.read_excel('file.xlsx', sheet_name='Sheet1')

# 6. Write to CSV
df.to_csv('output.csv', index=False)

# 7. Write to Excel
df.to_excel('output.xlsx', sheet_name='Sheet1', index=False)

# 8. Show first n rows
df.head(10)

# 9. Show last n rows
df.tail(10)

# 10. DataFrame info (columns, dtypes, memory)
df.info()

# 11. Statistical summary
df.describe()

# 12. Column names
df.columns

# 13. Index values
df.index

# 14. Data types
df.dtypes

# 15. Shape of DataFrame
df.shape

# 16. Number of non-null values
df.count()

# 17. Check for nulls
df.isnull()

# 18. Count nulls per column
df.isnull().sum()

# 19. Drop null rows
df.dropna()

# 20. Drop null columns
df.dropna(axis=1)

# 21. Fill nulls with value
df.fillna(0)

# 22. Fill nulls forward
df.fillna(method='ffill')

# 23. Select a column (Series)
df['column_name']

# 24. Select multiple columns
df[['col1', 'col2']]

# 25. Select rows by index location
df.iloc[0]

# 26. Select rows by label
df.loc[0]

# 27. Select rows by condition (boolean indexing)
df[df['age'] > 30]

# 28. Multiple conditions
df[(df['age'] > 30) & (df['city'] == 'NYC')]

# 29. Select subset of rows and columns
df.loc[df['age'] > 30, ['name', 'age']]

# 30. Add a new column
df['new_col'] = df['A'] + df['B']

# 31. Drop a column
df.drop('column_name', axis=1, inplace=True)

# 32. Drop rows by index
df.drop([0, 1], axis=0)

# 33. Rename columns
df.rename(columns={'old_name': 'new_name'}, inplace=True)

# 34. Sort by column
df.sort_values('col_name')

# 35. Sort descending
df.sort_values('col_name', ascending=False)

# 36. Group by and sum
df.groupby('category')['values'].sum()

# 37. Group by with multiple aggregations
df.groupby('category').agg({'value1': 'sum', 'value2': 'mean'})

# 38. Group by multiple columns
df.groupby(['cat1', 'cat2']).size()

# 39. Pivot table
pd.pivot_table(df, values='sales', index='date', columns='product', aggfunc='sum')

# 40. Merge DataFrames (like SQL JOIN)
pd.merge(df1, df2, on='key', how='inner')

# 41. Left join
pd.merge(df1, df2, on='key', how='left')

# 42. Concatenate DataFrames vertically
pd.concat([df1, df2], axis=0)

# 43. Concatenate DataFrames horizontally
pd.concat([df1, df2], axis=1)

# 44. Apply function to column
df['col'].apply(lambda x: x * 2)

# 45. Unique values in column
df['category'].unique()

# 46. Value counts
df['category'].value_counts()

# 47. Map values to new values
df['category'].map({'A': 1, 'B': 2})

# 48. Replace values
df.replace({'old_val': 'new_val'}, inplace=True)

# 49. Set index
df.set_index('date_col', inplace=True)

# 50. Reset index
df.reset_index(inplace=True)
