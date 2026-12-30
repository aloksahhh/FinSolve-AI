
import pandas as pd
import re


def clean_text(text):

    # Convert text to lowercase
    text = text.lower()

    # Preserve currency information
    text = text.replace("₹", " inr ")

    # Preserve percentage information
    text = text.replace("%", " percent ")

    # Remove commas used as number separators
    text = re.sub(r"(?<=\d),(?=\d)", "", text)

    # Remove periods that are not decimal points
    text = re.sub(r"(?<!\d)\.(?!\d)", " ", text)

    # Remove other punctuation, but preserve decimal points
    text = re.sub(r"[^\w\s.]", " ", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text).strip()

    return text


def preprocess_dataset():

    # Load financial questions
    df = pd.read_csv("dataset/financial_problem_types.csv")

    # Clean every question
    df["cleaned_question"] = df["question"].apply(clean_text)

    # Display examples
    print("FINANCIAL TEXT PREPROCESSING")
    print("----------------------------")

    for index, row in df.head(10).iterrows():
        print("\nOriginal:", row["question"])
        print("Cleaned:", row["cleaned_question"])

    # Save processed dataset
    df.to_csv(
        "dataset/processed_financial_questions.csv",
        index=False
    )

    print("\nProcessed dataset saved successfully.")


# Run only when this file is executed directly
if __name__ == "__main__":
    preprocess_dataset()







