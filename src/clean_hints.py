import pandas as pd

# load raw dataset (got a string utf-8 decoding warning)
df = pd.read_stata("screen_time_and_depression/data/raw/hints6_public.dta")

# standardize column names
df.columns = df.columns.str.strip().str.lower()

# check duplicate rows (returned 0 so we don't have to drop any)
print("duplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()

# replace empty values with NaN
df = df.replace(r"^\s*$", pd.NA, regex=True)

# missing value codes from codebook (changing them to NaN)
# https://hints.cancer.gov/docs/methodologyreports/HINTS_6_MethodologyReport.pdf
import numpy as np
missing_codes = [-1, -2, -4, -5, -6, -7, -9]
df = df.replace(missing_codes, np.nan)

# display missing values
print("\nmissing values:")
print(df.isnull().sum())

# display missing value percentages
print("\nmissing value percentages:")
print((df.isnull().mean() * 100).round(2))

# handle missing values
# ...

# display dataset information
print("\ndataset information:")
df.info()

# display column names
print("\ncolumn names:")
print(df.columns.tolist())

# display data types
print("\ndata types:")
print(df.dtypes)

# save cleaned dataset
df.to_csv("screen_time_and_depression/data/clean/hints6_cleaned.csv", index=False)
print("\nHints cleaning complete!")