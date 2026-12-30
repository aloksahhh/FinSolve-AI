
import torch
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

from dataset.prepare_dataset import prepare_data
from model.lstm_classifier import FinancialLSTMClassifier


def main():

    # Load dataset
    (
        X_train, y_train,
        X_val, y_val,
        X_test, y_test,
        vocab_size
    ) = prepare_data()

    # Model configuration
    device = torch.device(
        "mps" if torch.backends.mps.is_available() else "cpu"
    )

    # Load best checkpoint
    checkpoint = torch.load(
        "model/financial_lstm_classifier.pth",
        map_location=device
    )

    # Create model
    model = FinancialLSTMClassifier(
        vocab_size=checkpoint["vocab_size"],
        embedding_dim=checkpoint["embedding_dim"],
        hidden_dim=checkpoint["hidden_dim"],
        num_classes=checkpoint["num_classes"]
    ).to(device)

    model.load_state_dict(checkpoint["model_state_dict"])

    model.eval()

    # Test the model
    X_test = X_test.to(device)

    with torch.no_grad():
        outputs = model(X_test)
        predictions = torch.argmax(outputs, dim=1)

    predictions = predictions.cpu().numpy()
    actual = y_test.numpy()

    # Class names
    class_names = [
        "simple_interest",
        "compound_interest",
        "loan_emi",
        "percentage"
    ]

    # Evaluation metrics
    accuracy = accuracy_score(actual, predictions)

    print("\nLSTM MODEL EVALUATION")
    print("=" * 45)

    print(f"Best checkpoint epoch: {checkpoint['best_epoch']}")
    print(f"Best validation loss: {checkpoint['best_val_loss']:.4f}")
    print(f"Test Accuracy: {accuracy * 100:.2f}%")

    print("\nClassification Report:")
    print(
        classification_report(
            actual,
            predictions,
            target_names=class_names,
            zero_division=0
        )
    )

    print("Confusion Matrix:")
    print(confusion_matrix(actual, predictions))


if __name__ == "__main__":
    main()

