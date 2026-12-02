import pandas as pd
import numpy as np

# check answer labels against number codes
labeled = pd.read_stata("data/raw/hints6_public.dta",
                        columns=["SocMed_Visited", "Hopeless"])
print(labeled["SocMed_Visited"].value_counts())
print(labeled["Hopeless"].value_counts())

# load raw dataset (got a string utf-8 decoding warning)
df = pd.read_stata("data/raw/hints6_public.dta", convert_categoricals=False)

# standardize column names
df.columns = df.columns.str.strip().str.lower()

# check duplicate rows (returned 0 so we don't have to drop any)
print("duplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()

# replace empty values with NaN
df = df.replace(r"^\s*$", pd.NA, regex=True)

# keep only needed columns
cols = ["socmed_visited", "littleinterest", "hopeless",
        "averagesleepnight", "timesmoderateexercise", "age", "person_finwt0"]
df = df[cols]

# missing value codes from codebook (changing them to NaN)
# https://hints.cancer.gov/docs/methodologyreports/HINTS_6_MethodologyReport.pdf
missing_codes = [-1, -2, -4, -5, -6, -7, -9]
df = df.replace(missing_codes, np.nan)

# display missing values
print("\nmissing values:")
print(df.isnull().sum())

# display missing value percentages
print("\nmissing value percentages:")
print((df.isnull().mean() * 100).round(2))

# handle missing values (drop rows missing any main variable)
print("\nrows before:", len(df))
df = df.dropna(subset=["socmed_visited", "littleinterest", "hopeless"])
print("rows after:", len(df))

# recode frequent social media use (1 = almost every day)
df["frequent_social"] = 0
df.loc[df["socmed_visited"] == 1, "frequent_social"] = 1

# score depression screener (flip codes so 0 = not at all, 3 = nearly every day)
df["interest_score"] = 4 - df["littleinterest"]
df["hopeless_score"] = 4 - df["hopeless"]
df["phq2"] = df["interest_score"] + df["hopeless_score"]

# recode depressed (score of 3 or more)
df["depressed"] = 0
df.loc[df["phq2"] >= 3, "depressed"] = 1

# recode enough sleep (7 or more hours)
df["enough_sleep"] = None
df.loc[df["averagesleepnight"] >= 7, "enough_sleep"] = 1
df.loc[df["averagesleepnight"] < 7, "enough_sleep"] = 0

# recode active (moderate exercise on 5 or more days)
df["active"] = None
df.loc[df["timesmoderateexercise"] >= 5, "active"] = 1
df.loc[df["timesmoderateexercise"] < 5, "active"] = 0

# add age group and rename weight
df["age_group"] = "adult"
df["weight"] = df["person_finwt0"]

# keep only cleaned columns
df = df[["age_group", "age", "frequent_social", "depressed",
         "enough_sleep", "active", "weight"]]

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
df.to_csv("data/clean/hints6_cleaned.csv", index=False)
print("\nHints cleaning complete!")