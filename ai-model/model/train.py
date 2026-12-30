import torch
import torch.nn as nn
import torch.optim as optim

from model.classifier import FinancialClassifier
from dataset.prepare_dataset import prepare_data


# 1. Prepare dataset
(
    X_train,
    y_train,
    X_val,
    y_val,
    X_test,
    y_test,
    vocab_size
) = prepare_data()


# 2. Configure model
embedding_dim = 16
hidden_dim = 32
num_classes = 4


# 3. Select device
device = torch.device(
    "mps" if torch.backends.mps.is_available() else "cpu"
)

print("\nTraining device:", device)


# 4. Create model
model = FinancialClassifier(
    vocab_size,
    embedding_dim,
    hidden_dim,
    num_classes
)

model = model.to(device)

print("\nModel created successfully!")
print(model)

# 5. Define loss function
criterion = nn.CrossEntropyLoss()


# 6. Define optimizer
optimizer = optim.Adam(
    model.parameters(),
    lr=0.001
)

print("\nLoss function and optimizer configured successfully!")

# 7. Create training dataset batches
from torch.utils.data import TensorDataset, DataLoader

train_dataset = TensorDataset(X_train, y_train)

train_loader = DataLoader(
    train_dataset,
    batch_size=8,
    shuffle=True
)

print("\nTraining batches created:", len(train_loader))

# 8. Train the model

epochs = 30

for epoch in range(epochs):

    model.train()

    total_loss = 0

    for batch_questions, batch_labels in train_loader:

        # Move batch to selected device
        batch_questions = batch_questions.to(device)
        batch_labels = batch_labels.to(device)

        # Clear previous gradients
        optimizer.zero_grad()

        # Forward propagation
        outputs = model(batch_questions)

        # Calculate loss
        loss = criterion(outputs, batch_labels)

        # Backpropagation
        loss.backward()

        # Update model weights
        optimizer.step()

        total_loss += loss.item()

    average_loss = total_loss / len(train_loader)

    print(
        f"Epoch [{epoch + 1}/{epochs}], "
        f"Training Loss: {average_loss:.4f}"
    )
    # Validation
    model.eval()

    correct = 0
    total = 0
    validation_loss = 0

    with torch.no_grad():

        val_questions = X_val.to(device)
        val_labels = y_val.to(device)

        val_outputs = model(val_questions)

        val_loss = criterion(val_outputs, val_labels)

        validation_loss = val_loss.item()

        predictions = torch.argmax(val_outputs, dim=1)

        correct = (predictions == val_labels).sum().item()
        total = val_labels.size(0)

    validation_accuracy = (correct / total) * 100

    print(
        f"Validation Loss: {validation_loss:.4f}, "
        f"Validation Accuracy: {validation_accuracy:.2f}%"
    )

    # 9. Inspect validation predictions

class_names = {
    0: "simple_interest",
    1: "compound_interest",
    2: "loan_emi",
    3: "percentage"
}

model.eval()

with torch.no_grad():

    val_questions = X_val.to(device)

    outputs = model(val_questions)

    predictions = torch.argmax(outputs, dim=1)

    print("\nVALIDATION PREDICTIONS")
    print("----------------------")

    for i in range(len(y_val)):

        actual = class_names[y_val[i].item()]
        predicted = class_names[predictions[i].item()]

        print(f"\nQuestion {i + 1}")
        print("Actual:", actual)
        print("Predicted:", predicted)

    # Save trained model
checkpoint = {
    "model_state_dict": model.state_dict(),
    "vocab_size": vocab_size,
    "embedding_dim": embedding_dim,
    "hidden_dim": hidden_dim,
    "num_classes": num_classes,
    "max_length": 30
}

torch.save(
    checkpoint,
    "model/financial_classifier.pth"
)

print("\nModel saved successfully!")
print("Location: model/financial_classifier.pth")
