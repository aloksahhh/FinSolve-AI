# Dataset Preparation

## 1. Introduction

Dataset preparation is the process of converting the preprocessed financial questions into numerical data that can be understood by machine learning models.

The project uses the `prepare_dataset.py` file to prepare the training, validation, and testing datasets.

The prepared data is used by both the MLP and LSTM classifiers.

## 2. Input Dataset

The preparation process loads the preprocessed dataset:

`dataset/processed_financial_questions.csv`

This file contains the original financial questions, their categories, and the cleaned versions of the questions.

## 3. Category-to-Label Conversion

Machine learning models require numerical labels instead of text-based category names.

The following mapping is used:

| Financial Category | Numerical Label |
|---|---:|
| simple_interest | 0 |
| compound_interest | 1 |
| loan_emi | 2 |
| percentage | 3 |

The category mapping is applied using Pandas.

## 4. Dataset Splitting

The dataset is divided into three subsets:

- Training dataset: 70%
- Validation dataset: 15%
- Testing dataset: 15%

The `train_test_split()` function from Scikit-learn is used.

The following settings are applied:

- `random_state=42`: Keeps the split reproducible.
- `stratify`: Maintains the category distribution across the subsets.

The splitting process happens in two stages:

1. First, 70% of the data is assigned to training and 30% is kept temporarily.
2. The remaining 30% is divided equally into validation and testing datasets.

### Current Dataset Split

The project currently contains 360 questions.

| Dataset | Number of Questions | Percentage |
|---|---:|---:|
| Training | 252 | 70% |
| Validation | 54 | 15% |
| Testing | 54 | 15% |
| **Total** | **360** | **100%** |

## 5. Vocabulary Creation

After splitting the dataset, a `FinancialTokenizer` object is created.

The vocabulary is built using only the training questions.

This is important because validation and testing data should not influence vocabulary creation.

The vocabulary is saved in:

`dataset/training_vocabulary.json`

The vocabulary assigns a unique numerical ID to each word.

Two special tokens are included:

| Token | ID | Purpose |
|---|---:|---|
| `<PAD>` | 0 | Used to pad shorter sequences |
| `<UNK>` | 1 | Used for words not found in the vocabulary |

The current training vocabulary contains 384 entries.

## 6. Question Encoding

Each cleaned financial question is converted into a sequence of numerical token IDs.

For example, a cleaned question is first divided into individual tokens. Each token is then replaced with its corresponding vocabulary ID.

If a token is not present in the vocabulary, its ID is set to `1`, representing `<UNK>`.

The same training vocabulary is used to encode training, validation, and testing questions.

## 7. Padding and Truncation

Machine learning models require input sequences of a consistent length.

The project uses a maximum sequence length of 30.

The tokenizer's `pad_sequence()` method handles two situations:

- Padding: If a question contains fewer than 30 tokens, zeros are added at the end.
- Truncation: If a question contains more than 30 tokens, tokens beyond the first 30 are removed.

This ensures that every encoded question has exactly 30 positions.

## 8. Conversion into PyTorch Tensors

After encoding and padding, the questions are converted into PyTorch tensors.

The input tensors use:

`torch.long`

The labels are also converted into tensors using `torch.long`.

The following six tensors are created:

- `X_train_tensor`: Training questions
- `y_train_tensor`: Training labels
- `X_val_tensor`: Validation questions
- `y_val_tensor`: Validation labels
- `X_test_tensor`: Testing questions
- `y_test_tensor`: Testing labels

### Current Tensor Shapes

| Tensor | Shape |
|---|---|
| X_train | 252 × 30 |
| y_train | 252 |
| X_val | 54 × 30 |
| y_val | 54 |
| X_test | 54 × 30 |
| y_test | 54 |

Each row in an input tensor represents one financial question encoded into 30 numerical positions.

## 9. Prepared Data Returned

The `prepare_data()` function returns:

1. Training input tensor
2. Training label tensor
3. Validation input tensor
4. Validation label tensor
5. Testing input tensor
6. Testing label tensor
7. Vocabulary size

These values are used by the model training and evaluation scripts.

## 10. Technologies and Libraries Used

| Technology | Purpose |
|---|---|
| Python | Dataset preparation |
| Pandas | Loading and processing CSV data |
| Scikit-learn | Splitting the dataset |
| PyTorch | Creating numerical tensors |
| FinancialTokenizer | Tokenization, encoding, padding and vocabulary management |

## 11. Important Design Decisions

### Training-only vocabulary

The vocabulary is created using only training questions to avoid using validation or test data during vocabulary creation.

### Stratified splitting

Stratification helps preserve the distribution of financial problem categories across the three datasets.

### Fixed sequence length

A maximum length of 30 makes the input dimensions consistent for the classifiers.

### Reproducible splitting

Using `random_state=42` makes the dataset split reproducible when the same dataset and splitting configuration are used.

## 12. Conclusion

The dataset preparation stage converts cleaned financial questions into numerical representations suitable for machine learning.

It creates separate training, validation, and testing datasets, builds a vocabulary using training data only, encodes questions, applies padding or truncation, and converts the results into PyTorch tensors.

The prepared tensors are then supplied to the MLP and LSTM classifiers for training and evaluation.