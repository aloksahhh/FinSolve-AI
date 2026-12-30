
import pandas as pd
import torch

from sklearn.model_selection import train_test_split

from model.lstm_classifier import FinancialLSTMClassifier
from dataset.prepare_dataset import prepare_data


# 1. Category mapping
category_mapping = {
    "simple_interest": 0,
    "compound_interest": 1,
    "loan_emi": 2,
    "percentage": 3
}

class_names = {
    0: "simple_interest",
    1: "compound_interest",
    2: "loan_emi",
    3: "percentage"
}


# 2. Prepare test tensors
(
    X_train_tensor,
    y_train_tensor,
    X_val_tensor,
    y_val_tensor,
    X_test_tensor,
    y_test_tensor,
    vocab_size
) = prepare_data()


# 3. Recreate the same test split to retrieve questions
df = pd.read_csv("dataset/processed_financial_questions.csv")

df["label"] = df["category"].map(category_mapping)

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


# 4. Load saved LSTM model
device = torch.device(
    "mps" if torch.backends.mps.is_available() else "cpu"
)

checkpoint = torch.load(
    "model/financial_lstm_classifier.pth",
    map_location=device,
    weights_only=True
)


# 5. Recreate LSTM model
model = FinancialLSTMClassifier(
    vocab_size=checkpoint["vocab_size"],
    embedding_dim=checkpoint["embedding_dim"],
    hidden_dim=checkpoint["hidden_dim"],
    num_classes=checkpoint["num_classes"]
)

model.load_state_dict(checkpoint["model_state_dict"])

model = model.to(device)
model.eval()


# 6. Predict test questions
X_test_tensor = X_test_tensor.to(device)

with torch.no_grad():
    outputs = model(X_test_tensor)
    predictions = torch.argmax(outputs, dim=1)

predicted_labels = predictions.cpu().tolist()
actual_labels = y_test_tensor.tolist()


# 7. Display incorrect predictions
print("\nLSTM CLASSIFIER ERROR ANALYSIS")
print("===================================")

errors = 0

for index, (actual, predicted) in enumerate(
    zip(actual_labels, predicted_labels)
):

    if actual != predicted:

        errors += 1

        question = test_df.iloc[index]["question"]

        print(f"\nError {errors}")
        print("----------------")
        print("Question:", question)
        print("Actual category:", class_names[actual])
        print("Predicted category:", class_names[predicted])


print("\nSUMMARY")
print("-------")
print("Total test questions:", len(actual_labels))
print("Correct predictions:", len(actual_labels) - errors)
print("Incorrect predictions:", errors)

