
import pandas as pd
import torch

from sklearn.model_selection import train_test_split
from dataset.tokenizer import FinancialTokenizer


def prepare_data():

    # 1. Load dataset
    df = pd.read_csv("dataset/processed_financial_questions.csv")

    print("Dataset loaded successfully!")
    print("Total questions:", len(df))

    # 2. Convert categories into numerical labels
    category_mapping = {
        "simple_interest": 0,
        "compound_interest": 1,
        "loan_emi": 2,
        "percentage": 3
    }

    df["label"] = df["category"].map(category_mapping)

    # 3. Split dataset
    train_df, temp_df = train_test_split(
        df,
        test_size=0.30,
        random_state=42,
        stratify=df["label"]
    )

    val_df, test_df = train_test_split(
        temp_df,
        test_size=0.50,
        random_state=42,
        stratify=temp_df["label"]
    )

    print("\nDataset split:")
    print("Training:", len(train_df))
    print("Validation:", len(val_df))
    print("Testing:", len(test_df))

    # 4. Build vocabulary using training data only
    tokenizer = FinancialTokenizer()

    tokenizer.build_vocabulary(
        train_df["cleaned_question"].tolist()
    )

    tokenizer.save_vocabulary(
        "dataset/training_vocabulary.json"
    )

    vocab_size = len(tokenizer.word_to_id)

    # 5. Encode questions
    max_length = 30

    def encode_questions(questions):

        encoded_questions = []

        for question in questions:

            token_ids = tokenizer.encode(question)

            padded_ids = tokenizer.pad_sequence(
                token_ids,
                max_length
            )

            encoded_questions.append(padded_ids)

        return encoded_questions

    X_train = encode_questions(
        train_df["cleaned_question"].tolist()
    )

    X_val = encode_questions(
        val_df["cleaned_question"].tolist()
    )

    X_test = encode_questions(
        test_df["cleaned_question"].tolist()
    )

    # 6. Convert questions into tensors
    X_train_tensor = torch.tensor(X_train, dtype=torch.long)
    X_val_tensor = torch.tensor(X_val, dtype=torch.long)
    X_test_tensor = torch.tensor(X_test, dtype=torch.long)

    # 7. Convert labels into tensors
    y_train_tensor = torch.tensor(
        train_df["label"].tolist(),
        dtype=torch.long
    )

    y_val_tensor = torch.tensor(
        val_df["label"].tolist(),
        dtype=torch.long
    )

    y_test_tensor = torch.tensor(
        test_df["label"].tolist(),
        dtype=torch.long
    )

    print("\nPyTorch tensor shapes:")
    print("X_train:", X_train_tensor.shape)
    print("y_train:", y_train_tensor.shape)
    print("X_val:", X_val_tensor.shape)
    print("y_val:", y_val_tensor.shape)
    print("X_test:", X_test_tensor.shape)
    print("y_test:", y_test_tensor.shape)

    # 8. Return prepared data
    return (
        X_train_tensor,
        y_train_tensor,
        X_val_tensor,
        y_val_tensor,
        X_test_tensor,
        y_test_tensor,
        vocab_size
    )


if __name__ == "__main__":
    prepare_data()
