import torch
import torch.nn as nn


class FinancialClassifier(nn.Module):

    def __init__(self, vocab_size, embedding_dim, hidden_dim, num_classes):
        super(FinancialClassifier, self).__init__()

        # Embedding layer
        self.embedding = nn.Embedding(
            vocab_size,
            embedding_dim,
            padding_idx=0
        )

        # Hidden layer
        self.fc1 = nn.Linear(embedding_dim, hidden_dim)

        # Activation function
        self.relu = nn.ReLU()

        # Output layer
        self.fc2 = nn.Linear(hidden_dim, num_classes)

    def forward(self, input_ids):

        # Convert token IDs into embeddings
        embedded = self.embedding(input_ids)

        # Ignore padding tokens
        mask = (input_ids != 0).unsqueeze(-1)
        masked_embeddings = embedded * mask

        # Mean pooling
        summed_embeddings = masked_embeddings.sum(dim=1)
        lengths = mask.sum(dim=1).clamp(min=1)
        pooled = summed_embeddings / lengths

        # Hidden layer
        hidden = self.fc1(pooled)

        # Activation
        activated = self.relu(hidden)

        # Output layer
        output = self.fc2(activated)

        return output