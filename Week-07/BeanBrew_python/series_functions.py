import pandas as pd
import numpy as np

# Create a Series with the given values.
s = pd.Series([10, 20, 30, 20, np.nan])

# Display the original Series.
print(s)

# Calculate summary statistics. There functions skip the missing value.
print("sum:", s.sum())
print("Mean:", s.mean())
print("Maximum:", s.max())
print("Minimum:", s.min())

# Display the first three values.
print("First three values")
print(s.head(3))

# Check which values are missing.
print("Missing values:")
print(s.isnull())
# Replace the missing value with 0.
print("Series with missing  value replaced by 0:")
print(s.fillna(0))

# Sort the Series values from smallest to largest.
print("Sorted values:")
print(s.sort_values())

# Count how often each value appears.
print("Value counts:")
print(s.value_counts())


