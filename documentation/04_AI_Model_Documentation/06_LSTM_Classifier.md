# LSTM Classifier Architecture

## 1. Introduction

After implementing the MLP classifier, an LSTM-based classifier was developed to explore how sequential deep learning models can classify financial word problems.

The main difference between the MLP and LSTM classifiers is how they process text.

- **MLP Classifier:** Uses embedding vectors and mean pooling to create a fixed-size representation. It does not preserve the original word order.
- **LSTM Classifier:** Processes words sequentially and maintains information from previous words through its hidden and cell states.

The purpose of implementing the LSTM classifier is to understand whether capturing sequential information can improve financial problem classification.

## 2. Model Architecture

The LSTM classifier consists of the following layers:

1. Embedding Layer
2. LSTM Layer
3. Fully Connected Layer
4. ReLU Activation Function
5. Output Layer

### 2.1 Embedding Layer

The embedding layer converts numerical token IDs into dense vector representations.

Implementation:

```python
self.embedding = nn.Embedding(
    vocab_size,
    embedding_dim,
    padding_idx=0
)
```

The embedding dimension used in the experiment is 16.

The `padding_idx=0` parameter identifies the padding token. Its embedding is not updated during training.

### 2.2 LSTM Layer

The LSTM layer processes the embedded question as a sequence.

Implementation:

```python
self.lstm = nn.LSTM(
    input_size=embedding_dim,
    hidden_size=hidden_dim,
    batch_first=True
)
```

The hidden dimension used in the experiment is 32.

Unlike the MLP architecture, the LSTM processes tokens in sequence. It maintains hidden and cell states that help it retain information while processing a question.

The `batch_first=True` parameter indicates that the input tensor follows the format:

`[batch_size, sequence_length, embedding_dimension]`

### 2.3 Packed Sequences

The dataset uses padding to make all questions the same length. However, padding tokens do not contain meaningful information.

To avoid processing padded positions as actual words, the model uses `pack_padded_sequence()`.

First, the actual question lengths are calculated:

```python
lengths = (input_ids != 0).sum(dim=1)
```

The embedded sequences are then packed:

```python
packed_embedded = pack_padded_sequence(
    embedded,
    lengths.cpu(),
    batch_first=True,
    enforce_sorted=False
)
```

Important parameters:

- `lengths.cpu()`: Supplies the actual sequence lengths to the packing function.
- `batch_first=True`: Indicates that the batch dimension comes first.
- `enforce_sorted=False`: Allows questions to remain unsorted by sequence length.

This helps the LSTM ignore padding positions when processing the input.

### 2.4 Final Hidden State

The packed sequences are passed into the LSTM:

```python
packed_output, (hidden_state, cell_state) = self.lstm(
    packed_embedded
)
```

The final hidden representation is extracted:

```python
final_hidden = hidden_state[-1]
```

This representation contains information learned by the LSTM while processing the question.

### 2.5 Fully Connected Layer

The final hidden representation is passed through a fully connected layer:

```python
self.fc1 = nn.Linear(hidden_dim, 32)
```

This layer transforms the LSTM representation into a 32-dimensional feature representation.

### 2.6 ReLU Activation Function

The ReLU activation function introduces non-linearity:

```python
self.relu = nn.ReLU()
```

It is applied after the first fully connected layer.

### 2.7 Output Layer

The final layer generates scores for the four financial problem categories:

```python
self.fc2 = nn.Linear(
    32,
    num_classes
)
```

The four categories are:

1. Simple Interest
2. Compound Interest
3. Loan EMI
4. Percentage

The model returns four logits. The category with the highest score can be selected using `torch.argmax()`.

## 3. Forward Pass

The forward method defines how input questions move through the network.

The processing sequence is:

1. Calculate the actual length of each question.
2. Convert token IDs into embedding vectors.
3. Pack the embedded sequences to exclude padding positions.
4. Process the packed sequences using the LSTM layer.
5. Extract the final hidden state.
6. Pass the representation through the fully connected layer.
7. Apply ReLU activation.
8. Generate four category scores through the output layer.

## 4. Model Configuration

The model architecture used in the experiment has the following configuration:

| Component | Configuration |
|---|---|
| Embedding dimension | 16 |
| LSTM hidden dimension | 32 |
| Fully connected layer | 32 neurons |
| Activation function | ReLU |
| Output classes | 4 |
| Padding index | 0 |
| Batch format | Batch first |

The vocabulary size is supplied dynamically when the model is initialized.

## 5. Difference Between MLP and LSTM

| Feature | MLP Classifier | LSTM Classifier |
|---|---|---|
| Text processing | Mean pooling | Sequential processing |
| Word order | Not preserved by mean pooling | Captured through sequential processing |
| Main architecture | Embedding + Linear layers | Embedding + LSTM + Linear layers |
| Padding handling | Masked mean pooling | Packed sequences |
| Internal states | No recurrent states | Hidden and cell states |

Both models perform the same four-category classification task but use different approaches to understand the input text.

## 6. Conclusion

The LSTM classifier introduces sequential processing into the FinSolve AI project.

By using an LSTM layer and packed sequences, the model can learn information from the order of words while avoiding unnecessary processing of padded positions.

This implementation provides an opportunity to compare a basic MLP-based text classifier with a recurrent neural network on the same financial problem classification dataset.

The actual classification performance is evaluated separately in the LSTM model evaluation documentation.
