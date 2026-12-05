import pandas as pd
import numpy as np

data = {
    "Order": ["O01", "O02", "O03", "O04", "O05", "O06", "O07", "O08"],
    "Method": ["Standard", "Express", "Standard", "Express",
              "Standard", "Express", "Standard", "Express"],
    "Items": [1, 2, 3, 4, 2, 1, 4, 3],
    "Value": [12, 23, 31, 38, np.nan, 15, 42, 29],
    "Delivery days": [4, 1, 3, 2, 5, 2, 4, 1],
    "Rating": ["Fair", "Excellent", "Good", "Good",
               "Poor", "Good", "Fair", "Excellent"],
    "Late": ["Yes", "No", "No", "No", "Yes", "No", "Yes", "No"]
}

df = pd.DataFrame(data)

df.head()

df.dtypes

df.isnull().sum()

# Display first five rows
print(df.head())

# Check data types
print(df.dtypes)

# Count missing values per column
print(df.isnull().sum())

# Total missing values
print("Total missing values:", df.isnull().sum().sum())