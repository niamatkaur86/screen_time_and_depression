import pandas as pd
import numpy as np


# hours code that counts as high social media use (set after checking codebook)
high_use_code = 5




def clean_path(data_file, weight_file, prefix, weight_col, group, out_file):
   # load raw dataset and its weight file
   df = pd.read_stata(data_file, convert_categoricals=False)
   weights = pd.read_stata(weight_file, convert_categoricals=False)


   # standardize column names
   df.columns = df.columns.str.strip().str.lower()
   weights.columns = weights.columns.str.strip().str.lower()


   # check duplicate people
   print("duplicate rows:", df["personid"].duplicated().sum())


   # keep only needed columns
   # 0370 social media hours, 0161 sad or depressed, 0162 sleep trouble
   social = prefix + "0370"
   mood = prefix + "0161"
   sleep = prefix + "0162"
   df = df[["personid", social, mood, sleep]]
   weights = weights[["personid", weight_col]]


   # join survey weights (people without a weight are dropped)
   print("\nrows before joining weights:", len(df))
   df = pd.merge(df, weights, on="personid", how="inner")
   print("rows after joining weights:", len(df))


   # display answer codes
   print("\nanswer codes:")
   print(df[social].value_counts())
   print(df[mood].value_counts())


   # missing value codes from codebook (changing them to NaN)
   # -1 on the social media question means not asked (does not use social media),
   # so it is kept and counted as not high use
   df.loc[df[social] < -1, social] = np.nan
   df.loc[df[mood] < 0, mood] = np.nan
   df.loc[df[sleep] < 0, sleep] = np.nan


   # display missing values
   print("\nmissing values:")
   print(df.isnull().sum())


   # handle missing values (drop rows missing either main variable)
   print("\nrows before:", len(df))
   df = df.dropna(subset=[social, mood])
   print("rows after:", len(df))


   # recode frequent social media use (high_use_code or above)
   df["frequent_social"] = 0
   df.loc[df[social] >= high_use_code, "frequent_social"] = 1


   # recode depressed (1 or 2 = problem in the past 12 months)
   df["depressed"] = 0
   df.loc[df[mood] <= 2, "depressed"] = 1


   # recode enough sleep (1 or 2 = sleep trouble in the past 12 months)
   df["enough_sleep"] = None
   df.loc[df[sleep] <= 2, "enough_sleep"] = 0
   df.loc[df[sleep] >= 3, "enough_sleep"] = 1


   # add age group, keep original hours code, rename weight
   df["age_group"] = group
   df["social_code"] = df[social]
   df["weight"] = df[weight_col]


   # no physical activity question used from PATH
   df["active"] = None


   # keep only cleaned columns
   df = df[["age_group", "frequent_social", "social_code", "depressed",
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
   df.to_csv(out_file, index=False)
   print("\nPATH", group, "cleaning complete!")




# clean adult file
clean_path("data/raw/36498-6001-Data.dta", "data/raw/36498-6221-Data.dta",
          "r06_ax", "r06_a_s04wgt", "adult", "data/clean/path_adult_cleaned.csv")


# clean youth file
clean_path("data/raw/36498-6002-Data.dta", "data/raw/36498-6222-Data.dta",
          "r06_yx", "r06_y_s04wgt", "teen", "data/clean/path_youth_cleaned.csv")
