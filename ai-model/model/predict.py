
import torch
import json

from model.classifier import FinancialClassifier
from dataset.tokenizer import FinancialTokenizer


# Select device
device = torch.device(
    "mps" if torch.backends.mps.is_available() else "cpu"
)


# Load saved checkpoint
checkpoint = torch.load(
    "model/financial_classifier.pth",
    map_location=device,
    weights_only=True
)


# Load model configuration
model = FinancialClassifier(
    vocab_size=checkpoint["vocab_size"],
    embedding_dim=checkpoint["embedding_dim"],
    hidden_dim=checkpoint["hidden_dim"],
    num_classes=checkpoint["num_classes"]
)

model.load_state_dict(checkpoint["model_state_dict"])
model = model.to(device)
model.eval()


# Load training vocabulary
with open("dataset/training_vocabulary.json", "r") as file:
    word_to_id = json.load(file)


# Create tokenizer
tokenizer = FinancialTokenizer()
tokenizer.word_to_id = word_to_id
tokenizer.id_to_word = {
    int(value): key for key, value in word_to_id.items()
}


# Category mapping
class_names = {
    0: "simple_interest",
    1: "compound_interest",
    2: "loan_emi",
    3: "percentage"
}


def predict_category(question):

    token_ids = tokenizer.encode(question)

    token_ids = tokenizer.pad_sequence(
        token_ids,
        checkpoint["max_length"]
    )

    input_tensor = torch.tensor(
        [token_ids],
        dtype=torch.long
    ).to(device)

    with torch.no_grad():
        output = model(input_tensor)

        probabilities = torch.softmax(output, dim=1)

        confidence, prediction = torch.max(
            probabilities,
            dim=1
        )

    predicted_category = class_names[prediction.item()]
    confidence_score = confidence.item()

    if confidence_score < 0.60:
     status = "uncertain"
    else:
     status = "accepted"

    return predicted_category, confidence_score, status

if __name__ == "__main__":

    test_questions = [
        "How much interest will I earn on 80000 at 7 percent for 4 years?",
        "Find the monthly installment for a loan of 500000 over 5 years at 10 percent interest.",
        "A product costs 2000 and receives a discount of 15 percent. Find its selling price.",
        "Calculate the maturity value of 100000 invested at 9 percent compounded annually for 3 years.",
        "Find the simple interest on 60000 at 8 percent for 2 years."
    ]

    print("\nFINANCIAL CLASSIFIER TEST")
    print("=========================")

    for question in test_questions:

        result, confidence, status = predict_category(question)

        print("\nQuestion:", question)
        print("Predicted category:", result)
        print(f"Confidence score: {confidence * 100:.2f}%")
        print("Prediction status:", status)
        