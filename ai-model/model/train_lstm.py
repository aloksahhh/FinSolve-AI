
import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader

from dataset.prepare_dataset import prepare_data
from model.lstm_classifier import FinancialLSTMClassifier


def main():

    # Prepare dataset
    (
        X_train, y_train,
        X_val, y_val,
        X_test, y_test,
        vocab_size
    ) = prepare_data()

    # Model configuration
    embedding_dim = 16
    hidden_dim = 32
    num_classes = 4
    max_length = 30

    # Select device
    device = torch.device(
        "mps" if torch.backends.mps.is_available() else "cpu"
    )

    print(f"\nUsing device: {device}")

    # Create model
    model = FinancialLSTMClassifier(
        vocab_size,
        embedding_dim,
        hidden_dim,
        num_classes
    ).to(device)

    # Loss and optimizer
    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

    # DataLoader
    train_dataset = TensorDataset(X_train, y_train)

    train_loader = DataLoader(
        train_dataset,
        batch_size=8,
        shuffle=True
    )

    # Early stopping configuration
    epochs = 30
    patience = 5

    best_val_loss = float("inf")
    best_epoch = 0
    epochs_without_improvement = 0

    checkpoint_path = "model/financial_lstm_classifier.pth"

    print("\nLSTM TRAINING WITH EARLY STOPPING")
    print("=" * 45)

    for epoch in range(epochs):

        # Training
        model.train()
        total_train_loss = 0

        for inputs, labels in train_loader:

            inputs = inputs.to(device)
            labels = labels.to(device)

            optimizer.zero_grad()

            outputs = model(inputs)
            loss = criterion(outputs, labels)

            loss.backward()
            optimizer.step()

            total_train_loss += loss.item()

        average_train_loss = total_train_loss / len(train_loader)

        # Validation
        model.eval()
        total_val_loss = 0
        correct = 0
        total = 0

        with torch.no_grad():

            X_val_device = X_val.to(device)
            y_val_device = y_val.to(device)

            outputs = model(X_val_device)

            val_loss = criterion(outputs, y_val_device)
            total_val_loss = val_loss.item()

            predictions = torch.argmax(outputs, dim=1)

            correct = (predictions == y_val_device).sum().item()
            total = y_val_device.size(0)

        val_accuracy = 100 * correct / total

        print(
            f"Epoch [{epoch + 1}/{epochs}] "
            f"Train Loss: {average_train_loss:.4f} | "
            f"Val Loss: {total_val_loss:.4f} | "
            f"Val Accuracy: {val_accuracy:.2f}%"
        )

        # Check whether validation loss improved
        if total_val_loss < best_val_loss:

            best_val_loss = total_val_loss
            best_epoch = epoch + 1
            epochs_without_improvement = 0

            # Save the best model checkpoint
            torch.save(
                {
                    "model_state_dict": model.state_dict(),
                    "vocab_size": vocab_size,
                    "embedding_dim": embedding_dim,
                    "hidden_dim": hidden_dim,
                    "num_classes": num_classes,
                    "max_length": max_length,
                    "best_epoch": best_epoch,
                    "best_val_loss": best_val_loss
                },
                checkpoint_path
            )

            print("  Best model checkpoint saved!")

        else:

            epochs_without_improvement += 1

            print(
                f"  No improvement: "
                f"{epochs_without_improvement}/{patience}"
            )

        # Early stopping condition
        if epochs_without_improvement >= patience:

            print("\nEarly stopping triggered!")
            break

    print("\nTRAINING COMPLETED")
    print("=" * 45)
    print(f"Best epoch: {best_epoch}")
    print(f"Best validation loss: {best_val_loss:.4f}")
    print(f"Checkpoint saved at: {checkpoint_path}")


if __name__ == "__main__":
    main()
