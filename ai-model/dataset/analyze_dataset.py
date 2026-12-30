
import pandas as pd

# Load the original dataset
df = pd.read_csv("dataset/financial_problem_types.csv")

print("FINANCIAL DATASET ANALYSIS")
print("==========================")

# 1. Total examples
print("\nTotal questions:", len(df))

# 2. Category distribution
print("\nCategory distribution:")
print(df["category"].value_counts())

# 3. Check duplicate questions
duplicates = df[df.duplicated(subset=["question"], keep=False)]

print("\nDuplicate questions:", len(duplicates))

if not duplicates.empty:
    print(duplicates[["question", "category"]].to_string(index=False))
else:
    print("No duplicate questions found.")

# 4. Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# 5. Check unique categories
print("\nUnique categories:")
print(df["category"].unique())
