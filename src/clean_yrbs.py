import pandas as pd

# load raw dataset
df = pd.read_csv("screen_time_and_depression/data/raw/yrbs2023.csv")

# standardize column names
df.columns = df.columns.str.strip().str.lower()

# remove duplicate rows
df = df.drop_duplicates()

# replace empty values with NaN (no missing code values according to codebook)
# https://www.cdc.gov/yrbs/media/pdf/2023/2023_National_YRBS_Data_Users_Guide508.pdf
df = df.replace(r"^\s*$", pd.NA, regex=True)

# display missing values
print("missing values:")
print(df.isnull().sum())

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
df.to_csv("screen_time_and_depression/data/clean/yrbs_cleaned.csv", index=False)
print("\nYRBS cleaning complete!")