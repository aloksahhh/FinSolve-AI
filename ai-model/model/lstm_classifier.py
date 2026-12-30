
import torch
import torch.nn as nn

from torch.nn.utils.rnn import pack_padded_sequence


class FinancialLSTMClassifier(nn.Module):

    def __init__(
        self,
        vocab_size,
        embedding_dim,
        hidden_dim,
        num_classes
    ):

        super(FinancialLSTMClassifier, self).__init__()

        # 1. Embedding layer
        self.embedding = nn.Embedding(
            vocab_size,
            embedding_dim,
            padding_idx=0
        )

        # 2. LSTM layer
        self.lstm = nn.LSTM(
            input_size=embedding_dim,
            hidden_size=hidden_dim,
            batch_first=True
        )

        # 3. Fully connected layer
        self.fc1 = nn.Linear(
            hidden_dim,
            32
        )

        # 4. Activation function
        self.relu = nn.ReLU()

        # 5. Output layer
        self.fc2 = nn.Linear(
            32,
            num_classes
        )

    def forward(self, input_ids):

        # Calculate the actual length of each question
        lengths = (input_ids != 0).sum(dim=1)

        # Convert token IDs into embeddings
        embedded = self.embedding(input_ids)

        # Pack sequences to ignore padding tokens
        packed_embedded = pack_padded_sequence(
            embedded,
            lengths.cpu(),
            batch_first=True,
            enforce_sorted=False
        )

        # Process packed sequences using LSTM
        packed_output, (hidden_state, cell_state) = self.lstm(
            packed_embedded
        )

        # Get the final hidden state
        final_hidden = hidden_state[-1]

        # Fully connected layer
        hidden = self.fc1(final_hidden)

        # Apply ReLU
        activated = self.relu(hidden)

        # Generate category scores
        output = self.fc2(activated)

        return output
