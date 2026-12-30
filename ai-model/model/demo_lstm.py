
import json
import torch

from model.lstm_classifier import FinancialLSTMClassifier
from dataset.preprocess_dataset import clean_text
from dataset.tokenizer import FinancialTokenizer


# File paths
CHECKPOINT_PATH = "model/financial_lstm_classifier.pth"
VOCABULARY_PATH = "dataset/training_vocabulary.json"


# Category mapping
CATEGORY_MAPPING = {
    0: "simple_interest",
    1: "compound_interest",
    2: "loan_emi",
    3: "percentage"
}


# Select available device
device = torch.device(
    "mps" if torch.backends.mps.is_available() else "cpu"
)


# Load vocabulary and tokenizer
def load_tokenizer():

    with open(VOCABULARY_PATH, "r") as file:
        vocabulary = json.load(file)

    tokenizer = FinancialTokenizer()

    tokenizer.word_to_id = vocabulary

    tokenizer.id_to_word = {
        int(token_id): word
        for word, token_id in vocabulary.items()
    }

    return tokenizer


# Load trained LSTM model
def load_lstm_model():

    checkpoint = torch.load(
        CHECKPOINT_PATH,
        map_location="cpu",
        weights_only=True
    )

    model = FinancialLSTMClassifier(
        vocab_size=checkpoint["vocab_size"],
        embedding_dim=checkpoint["embedding_dim"],
        hidden_dim=checkpoint["hidden_dim"],
        num_classes=checkpoint["num_classes"]
    )

    model.load_state_dict(checkpoint["model_state_dict"])

    model.to(device)

    model.eval()

    max_length = checkpoint["max_length"]

    print("\nLSTM MODEL LOADED SUCCESSFULLY")
    print("--------------------------------")
    print("Device:", device)
    print("Vocabulary size:", checkpoint["vocab_size"])
    print("Embedding dimension:", checkpoint["embedding_dim"])
    print("Hidden dimension:", checkpoint["hidden_dim"])
    print("Maximum sequence length:", max_length)
    print("Best training epoch:", checkpoint["best_epoch"])

    return model, max_length


# Prepare user question
def prepare_question(question, tokenizer, max_length):

    cleaned_question = clean_text(question)

    token_ids = tokenizer.encode(cleaned_question)

    token_ids = tokenizer.pad_sequence(
        token_ids,
        max_length
    )

    input_tensor = torch.tensor(
        [token_ids],
        dtype=torch.long
    )

    return input_tensor, cleaned_question


# Predict financial problem category
def predict_lstm(question, model, tokenizer, max_length):

    input_tensor, cleaned_question = prepare_question(
        question,
        tokenizer,
        max_length
    )

    if (input_tensor != 0).sum().item() == 0:
        print("\nPlease enter a question containing words.")
        return

    input_tensor = input_tensor.to(device)

    with torch.no_grad():

        outputs = model(input_tensor)

        probabilities = torch.softmax(outputs, dim=1)

        confidence, predicted_index = torch.max(
            probabilities,
            dim=1
        )

    predicted_index = predicted_index.item()

    confidence = confidence.item() * 100

    predicted_category = CATEGORY_MAPPING[predicted_index]

    print("\n" + "=" * 50)
    print("LSTM MODEL PREDICTION")
    print("=" * 50)

    print("\nOriginal Question:")
    print(question)

    print("\nPreprocessed Question:")
    print(cleaned_question)

    print("\nPredicted Category:")
    print(predicted_category)

    print(f"\nConfidence: {confidence:.2f}%")

    print("\nCATEGORY PROBABILITIES")
    print("-" * 35)

    for index, category in CATEGORY_MAPPING.items():

        probability = probabilities[0][index].item() * 100

        print(f"{category:22s}: {probability:.2f}%")

    print("=" * 50)


# Main demonstration
def main():

    print("\n========================================")
    print("     FINSOLVE AI - LSTM MODEL DEMO")
    print("========================================")

    tokenizer = load_tokenizer()

    model, max_length = load_lstm_model()

    print("\nEnter a financial question to test the LSTM.")
    print("Type 'exit' to close the demonstration.")

    while True:

        question = input("\nEnter your question: ").strip()

        if question.lower() in ["exit", "quit"]:

            print("\nLSTM demonstration completed.")
            break

        if not question:

            print("Please enter a question.")
            continue

        try:

            predict_lstm(
                question,
                model,
                tokenizer,
                max_length
            )

        except Exception as error:

            print("\nPrediction error:", error)


if __name__ == "__main__":
    main()

