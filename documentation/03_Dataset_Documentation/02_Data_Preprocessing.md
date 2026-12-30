# FinSolve AI – Data Preprocessing and Tokenization

## 1. Introduction

Data preprocessing and tokenization are important stages in the FinSolve AI machine learning pipeline.

Machine learning models cannot directly process raw textual financial questions. Therefore, the input text must be cleaned, tokenized and converted into numerical representations.

FinSolve AI uses Python, Pandas and regular expressions for text preprocessing and a custom FinancialTokenizer class for tokenization and vocabulary management.

## 2. Text Preprocessing

The preprocessing implementation is maintained in:

`ai-model/dataset/preprocess_dataset.py`

The main purpose of preprocessing is to standardize financial questions while preserving important financial information.

### 2.1 Lowercase Conversion

All input questions are converted into lowercase using Python's `lower()` method.

This ensures that words with different capitalization are treated consistently.

### 2.2 Currency Preservation

The Indian Rupee symbol (₹) is replaced with the text `inr`.

Example:

`₹50000` becomes `inr50000` or its equivalent separated representation depending on the input formatting.

### 2.3 Percentage Preservation

The percentage symbol (%) is replaced with the word `percent`.

Example:

`8%` becomes `8 percent`.

This preserves percentage information in textual form.

### 2.4 Number Separator Removal

Commas used as number separators are removed using a regular expression.

Example:

`50,000` becomes `50000`.

### 2.5 Punctuation Handling

Unnecessary punctuation is removed while decimal points are preserved.

This helps retain decimal financial values.

### 2.6 Whitespace Normalization

Multiple spaces and unnecessary whitespace are replaced with a single space.

### 2.7 Saving the Processed Dataset

The cleaned questions are stored in:

`ai-model/dataset/processed_financial_questions.csv`

The processed dataset contains the original question, category and cleaned question.

## 3. Tokenization

Tokenization is the process of dividing a text sequence into smaller units called tokens.

FinSolve AI implements a custom tokenizer in:

`ai-model/dataset/tokenizer.py`

The `FinancialTokenizer` class performs tokenization, vocabulary creation, numerical encoding and sequence padding.

### 3.1 Token Generation

The tokenizer uses Python's regular expression module to extract individual words and numbers.

The regular expression used is:

`r"\b\w+\b"`

Example:

Input:

`calculate simple interest on 50000`

Tokens:

`["calculate", "simple", "interest", "on", "50000"]`

### 3.2 Special Tokens

Two special tokens are reserved during tokenizer initialization.

| Special Token | Numerical ID | Purpose |
|---|---:|---|
| `<PAD>` | 0 | Used to pad shorter sequences |
| `<UNK>` | 1 | Represents unknown words |

These tokens allow the tokenizer to handle different sequence lengths and previously unseen words.

## 4. Vocabulary Creation

Vocabulary creation assigns a unique numerical identifier to each distinct token.

The `build_vocabulary()` method processes the supplied questions and adds previously unseen tokens to the vocabulary.

The vocabulary maintains two mappings:

- `word_to_id`: Maps words to numerical identifiers.
- `id_to_word`: Maps numerical identifiers back to words.

During the current dataset preparation, the vocabulary contains 384 entries, including the two reserved special tokens.

The vocabulary used by the training pipeline is stored in:

`ai-model/dataset/training_vocabulary.json`

## 5. Numerical Encoding

The `encode()` method converts a tokenized question into a list of numerical IDs.

Each token is looked up in the vocabulary.

If a token is unavailable, its ID is set to 1, representing `<UNK>`.

This numerical representation is supplied to the neural network models instead of raw text.

## 6. Sequence Padding and Truncation

Financial questions may have different numbers of tokens.

However, neural network models process batches of fixed-length input sequences.

To handle this, FinSolve AI uses a maximum sequence length of 30 tokens.

The `pad_sequence()` method performs two operations:

1. Padding: Adds zero-valued token IDs to sequences shorter than 30 tokens.
2. Truncation: Removes tokens beyond the maximum length when a sequence contains more than 30 tokens.

Consequently, each question is represented using a sequence of 30 token IDs.

## 7. Data Representation for PyTorch

After tokenization and padding, the sequences are converted into PyTorch tensors.

The input tensors contain token IDs and use the `torch.int64` data type.

The target tensors contain numerical category labels and also use `torch.int64`.

Current dataset tensor dimensions:

| Tensor | Shape | Description |
|---|---|---|
| X_train | 252 × 30 | Training input sequences |
| y_train | 252 | Training category labels |
| X_val | 54 × 30 | Validation input sequences |
| y_val | 54 | Validation category labels |
| X_test | 54 × 30 | Testing input sequences |
| y_test | 54 | Testing category labels |

## 8. Complete Preprocessing Pipeline

The implemented processing workflow is:

1. Load the original financial question dataset.
2. Convert questions into lowercase.
3. Preserve currency and percentage information.
4. Remove unnecessary punctuation and whitespace.
5. Save the processed dataset.
6. Tokenize the cleaned questions.
7. Build a vocabulary from the training questions.
8. Convert tokens into numerical IDs.
9. Pad or truncate sequences to 30 tokens.
10. Convert the numerical sequences and labels into PyTorch tensors.

## 9. Conclusion

The preprocessing and tokenization pipeline converts raw financial questions into standardized numerical sequences suitable for neural network training.

The custom FinancialTokenizer class provides vocabulary management, numerical encoding, unknown-token handling and sequence padding.

These operations form the input preparation stage for the MLP and LSTM classification models developed in FinSolve AI.
