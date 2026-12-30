
import torch

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

from model.classifier import FinancialClassifier
from dataset.prepare_dataset import prepare_data


# 1. Select device
device = torch.device(
    "mps" if torch.backends.mps.is_available() else "cpu"
)


# 2. Prepare dataset and retrieve test tensors
(
    X_train_tensor,
    y_train_tensor,
    X_val_tensor,
    y_val_tensor,
    X_test_tensor,
    y_test_tensor,
    vocab_size
) = prepare_data()


# 3. Load saved model
checkpoint = torch.load(
    "model/financial_classifier.pth",
    map_location=device,
    weights_only=True
)


# 4. Recreate model architecture
model = FinancialClassifier(
    vocab_size=checkpoint["vocab_size"],
    embedding_dim=checkpoint["embedding_dim"],
    hidden_dim=checkpoint["hidden_dim"],
    num_classes=checkpoint["num_classes"]
)


# 5. Load trained weights
model.load_state_dict(checkpoint["model_state_dict"])

model = model.to(device)
model.eval()


# 6. Category names
class_names = [
    "simple_interest",
    "compound_interest",
    "loan_emi",
    "percentage"
]


# 7. Move test tensors to device
X_test_tensor = X_test_tensor.to(device)
y_test_tensor = y_test_tensor.to(device)


# 8. Make predictions
with torch.no_grad():

    outputs = model(X_test_tensor)

    predictions = torch.argmax(
        outputs,
        dim=1
    )


# 9. Convert tensors to lists
actual_labels = y_test_tensor.cpu().tolist()
predicted_labels = predictions.cpu().tolist()


# 10. Calculate accuracy
accuracy = accuracy_score(
    actual_labels,
    predicted_labels
)


# 11. Display evaluation results
print("\nFINANCIAL CLASSIFIER EVALUATION")
print("================================")

print(f"\nTest Accuracy: {accuracy * 100:.2f}%")


print("\nCLASSIFICATION REPORT")
print("--------------------")

print(
    classification_report(
        actual_labels,
        predicted_labels,
        labels=[0, 1, 2, 3],
        target_names=class_names,
        zero_division=0
    )
)


# 12. Display confusion matrix
matrix = confusion_matrix(
    actual_labels,
    predicted_labels,
    labels=[0, 1, 2, 3]
)

print("\nCONFUSION MATRIX")
print("----------------")

print("Rows = Actual categories")
print("Columns = Predicted categories")

print("\nCategory order:")
print(class_names)

print(matrix)
