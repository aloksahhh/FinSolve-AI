
import pandas as pd

# Load our financial dataset
df = pd.read_csv("dataset/financial_problem_types.csv")

# Define the categories our model should recognize
expected_categories = [
    "simple_interest",
    "compound_interest",
    "loan_emi",
    "percentage"
]

print("FINANCIAL DATASET VALIDATION")
print("----------------------------")

# Check total records
print("Total questions:", len(df))

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Check duplicate questions
print("\nDuplicate questions:", df["question"].duplicated().sum())

# Check category labels
actual_categories = sorted(df["category"].unique())
print("\nCategories found:", actual_categories)

# Check whether all expected categories exist
if set(actual_categories) == set(expected_categories):
    print("\nCategory validation: PASSED")
else:
    print("\nCategory validation: FAILED")

# Check whether questions are empty
empty_questions = df["question"].str.strip().eq("").sum()
print("Empty questions:", empty_questions)
