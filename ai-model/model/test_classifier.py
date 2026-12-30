import torch
from model.classifier import FinancialClassifier

# Model configuration
vocab_size = 141
embedding_dim = 16
hidden_dim = 32
num_classes = 4

# Create the model
model = FinancialClassifier(
    vocab_size,
    embedding_dim,
    hidden_dim,
    num_classes
)

# Sample batch containing two questions
sample_input = torch.tensor([
    [2, 3, 4, 0, 0],
    [2, 5, 6, 7, 0]
])

# Pass input through the model
output = model(sample_input)

print("Model output:")
print(output)

print("\nOutput shape:")
print(output.shape)