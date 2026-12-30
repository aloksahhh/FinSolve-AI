# MLP Classifier Development

## 1. Introduction

The Multi-Layer Perceptron (MLP) classifier is the first machine learning model developed for FinSolve AI.

Its purpose is to classify financial word problems into one of four categories:

1. Simple Interest
2. Compound Interest
3. Loan EMI
4. Percentage

The classifier receives numerical representations of financial questions and predicts their corresponding financial problem category.

The model is implemented in:

`model/classifier.py`

The main class is named `FinancialClassifier`.

## 2. Model Architecture

The MLP classifier consists of the following components:

1. Embedding Layer
2. Padding Mask
3. Mean Pooling
4. Fully Connected Hidden Layer
5. ReLU Activation Function
6. Fully Connected Output Layer

### Architecture Overview

```text
Financial Question
       |
       v
 Numerical Token IDs
       |
       v
  Embedding Layer
       |
       v
   Padding Mask
       |
       v
    Mean Pooling
       |
       v
 Fully Connected Layer
       |
       v
   ReLU Activation
       |
       v
   Output Layer
       |
       v
  Four Class Scores
       |
       v
 Predicted Category
```

## 3. Embedding Layer

The embedding layer converts numerical token IDs into dense numerical vectors.

The model uses PyTorch's `nn.Embedding` layer.

The configuration includes:

- Vocabulary size: Determined during dataset preparation.
- Embedding dimension: 16.
- Padding index: 0.

Each token is represented using a 16-dimensional embedding vector.

These embedding values are learned during model training.

## 4. Padding Mask

Questions are padded to a maximum length of 30 tokens during dataset preparation.

Padding tokens should not influence the question representation.

The classifier creates a mask using:

`mask = (input_ids != 0).unsqueeze(-1)`

This identifies non-padding tokens and prevents padding embeddings from contributing to the pooled representation.

## 5. Mean Pooling

Mean pooling converts the sequence of word embeddings into a single vector representing the complete question.

The process involves:

1. Adding the embeddings of all non-padding tokens.
2. Counting the non-padding tokens.
3. Dividing the sum by the number of valid tokens.

The resulting vector has 16 dimensions.

This allows the model to process questions of different original lengths using a fixed-size representation.

One limitation of mean pooling is that it does not preserve the original word order.

## 6. Fully Connected Hidden Layer

The pooled representation is passed through a fully connected layer:

`self.fc1 = nn.Linear(embedding_dim, hidden_dim)`

With the current model configuration:

- Input dimension: 16
- Hidden dimension: 32

This layer learns relationships between the numerical features extracted from the question.

## 7. ReLU Activation Function

The model applies the Rectified Linear Unit (ReLU) activation function after the hidden layer.

ReLU introduces non-linearity into the network, allowing it to learn more complex patterns.

The activation function is implemented using:

`self.relu = nn.ReLU()`

## 8. Output Layer

The final fully connected layer converts the hidden representation into four output scores.

Configuration:

- Input dimension: 32
- Output dimension: 4

Each output corresponds to one financial problem category.

| Output Index | Category |
|---:|---|
| 0 | simple_interest |
| 1 | compound_interest |
| 2 | loan_emi |
| 3 | percentage |

The model returns these four scores as logits.

The category with the highest score is selected as the predicted class during classification.

## 9. Model Input and Output

### Input

The model receives a PyTorch tensor containing numerical token IDs.

For a batch of questions, the input shape is:

`[batch_size, 30]`

### Output

The model produces four class scores for each question.

The output shape is:

`[batch_size, 4]`

For a single batch of questions, each row contains the four category scores for one question.

## 10. Implementation Technology

The classifier is developed using:

- Python
- PyTorch
- PyTorch Neural Network (`torch.nn`) module

The model inherits from `torch.nn.Module` and implements its forward computation inside the `forward()` method.

## 11. Conclusion

The MLP classifier provides the first neural-network-based financial problem classification approach in FinSolve AI.

It uses word embeddings, padding-aware mean pooling, a fully connected hidden layer, ReLU activation, and a four-class output layer.

This model establishes a baseline for comparing different neural network architectures. Its results can later be compared with the LSTM classifier to understand the advantages and limitations of each approach.