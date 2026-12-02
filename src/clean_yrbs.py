import pandas as pd

# load raw dataset
df = pd.read_csv("data/raw/yrbs2023.csv", low_memory=False)

# standardize column names
df.columns = df.columns.str.strip().str.lower()

# check duplicate rows
print("duplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()

# replace empty values with NaN (no missing code values according to codebook)
# https://www.cdc.gov/yrbs/media/pdf/2023/2023_National_YRBS_Data_Users_Guide508.pdf
df = df.replace(r"^\s*$", pd.NA, regex=True)

# keep only needed columns
# q1 age, q2 sex, q25 cyberbullied, q26 sad or hopeless,
# q76 days active, q80 social media, q85 sleep
df = df[["q1", "q2", "q25", "q26", "q76", "q80", "q85", "weight"]]

# display missing values
print("\nmissing values:")
print(df.isnull().sum())

# handle missing values (drop rows missing either main variable)
print("\nrows before:", len(df))
df = df.dropna(subset=["q26", "q80"])
print("rows after:", len(df))

# recode depressed (q26: 1 = yes, 2 = no)
df["depressed"] = 0
df.loc[df["q26"] == 1, "depressed"] = 1

# recode frequent social media use (q80: 6 to 8 = several times a day or more)
df["frequent_social"] = 0
df.loc[df["q80"] >= 6, "frequent_social"] = 1

# recode enough sleep (q85: 5 or higher = 8 or more hours)
df["enough_sleep"] = None
df.loc[df["q85"] >= 5, "enough_sleep"] = 1
df.loc[df["q85"] < 5, "enough_sleep"] = 0

# recode active (q76: 6 or higher = 5 or more days)
df["active"] = None
df.loc[df["q76"] >= 6, "active"] = 1
df.loc[df["q76"] < 6, "active"] = 0

# recode cyberbullied (q25: 1 = yes, 2 = no)
df["cyberbullied"] = None
df.loc[df["q25"] == 1, "cyberbullied"] = 1
df.loc[df["q25"] == 2, "cyberbullied"] = 0

# recode age (q1: 1 = 12 or younger, 7 = 18 or older)
df["age"] = df["q1"] + 11

# recode sex (q2: 1 = female, 2 = male)
df["sex"] = None
df.loc[df["q2"] == 1, "sex"] = "female"
df.loc[df["q2"] == 2, "sex"] = "male"

# add age group
df["age_group"] = "teen"

# keep only cleaned columns
df = df[["age_group", "age", "sex", "frequent_social", "depressed",
         "enough_sleep", "active", "cyberbullied", "weight"]]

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
df.to_csv("data/clean/yrbs_cleaned.csv", index=False)
print("\nYRBS cleaning complete!")