# ====================================
# Task 5 - Data Cleaning
# ====================================

import pandas as pd


# ====================================
# Create Output TXT File
# ====================================

output_file = open(
    "task5_output.txt",
    "w",
    encoding="utf-8"
)


def write_output(text):

    print(text)

    output_file.write(str(text) + "\n")


# ====================================
# Step 1 : Load Dataset
# ====================================

df = pd.read_csv(
    "digital_burnout_productivity_dataset_5M (1).csv"
)

write_output("\nDataset Loaded Successfully\n")


# ====================================
# Step 2 : Display Basic Information
# ====================================

write_output("First 5 Rows:\n")

write_output(df.head())

write_output("\nDataset Information:\n")

write_output(df.info())

write_output("\nDataset Statistics:\n")

write_output(df.describe())


# ====================================
# Step 3 : Check Missing Values
# ====================================

write_output("\nMissing Values:\n")

write_output(df.isnull().sum())


# ====================================
# Step 4 : Handle Missing Values
# ====================================

# Fill numerical missing values

numeric_columns = df.select_dtypes(
    include=['int64', 'float64']
).columns

for col in numeric_columns:

    df[col] = df[col].fillna(
        df[col].mean()
    )


# Fill categorical missing values

categorical_columns = df.select_dtypes(
    include=['object']
).columns

for col in categorical_columns:

    df[col] = df[col].fillna(
        df[col].mode()[0]
    )

write_output(
    "\nMissing Values Handled Successfully"
)


# ====================================
# Step 5 : Remove Duplicate Rows
# ====================================

duplicates = df.duplicated().sum()

write_output(
    f"\nDuplicate Rows Found: {duplicates}"
)

df = df.drop_duplicates()

write_output(
    "Duplicate Rows Removed Successfully"
)


# ====================================
# Step 6 : Encode Categorical Columns
# ====================================

df = pd.get_dummies(
    df,
    drop_first=True
)

write_output(
    "\nCategorical Columns Encoded Successfully"
)


# ====================================
# Step 7 : Save Cleaned Dataset
# ====================================

# Full dataset (keep local)

df.to_csv(
    "cleaned_dataset.csv",
    index=False
)

write_output(
    "\nCleaned Dataset Saved Successfully"
)


# ====================================
# Step 8 : Save Small Sample
# ====================================

sample_df = df.head(1000)

sample_df.to_csv(
    "cleaned_dataset_sample.csv",
    index=False
)

write_output(
    "\nSample Dataset Saved Successfully"
)


# ====================================
# Step 9 : Final Dataset Preview
# ====================================

write_output("\nFinal Cleaned Dataset:\n")

write_output(df.head())


# ====================================
# Close TXT File
# ====================================

output_file.close()