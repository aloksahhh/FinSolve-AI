# Basic Model and Dataset Testing

## 1. Introduction

Testing is an important part of the FinSolve AI development process. After developing the financial classification model and preparing the financial question dataset, basic testing was performed to verify that the model executes correctly and that the dataset satisfies important structural requirements.

This document describes the basic model execution test, dataset validation, and dataset analysis performed during the development of FinSolve AI.

The testing activities documented here focus on three Python scripts:

1. `model/test_classifier.py`
2. `dataset/validate_dataset.py`
3. `dataset/analyze_dataset.py`

These scripts help verify the model's basic forward-pass execution and inspect the quality and structure of the financial dataset.

This testing is different from model performance evaluation. Classification accuracy, precision, recall, F1-score, and detailed prediction errors are documented separately in the AI model documentation.

---

## 2. Objectives of Basic Testing

The main objectives of these testing activities are:

- Verify that the MLP classifier can be initialized successfully.
- Verify that the model accepts tokenized numerical input.
- Confirm that the model produces an output tensor.
- Check whether the output tensor has the expected dimensions.
- Verify that the dataset contains the expected financial categories.
- Identify missing values in the dataset.
- Identify duplicate financial questions.
- Detect empty question entries.
- Understand the distribution of questions across financial categories.
- Inspect the overall structure of the financial dataset.

These checks provide an initial level of confidence before using the model and dataset in the financial problem-solving system.

---

## 3. Testing Environment

The basic testing activities were performed in the FinSolve AI Python development environment.

### 3.1 Development Environment

| Component | Configuration |
|---|---|
| Project | FinSolve AI |
| Programming Language | Python 3.11.18 |
| Machine Learning Framework | PyTorch 2.15.0 |
| Data Processing Library | Pandas |
| Development Environment | VS Code and Terminal |
| Operating System | macOS |
| Hardware | Apple Silicon MacBook Air |
| Python Environment | Virtual Environment (`.venv`) |

The project uses Python modules and packages to organize model development, dataset preparation, extraction, and calculation functionality.

### 3.2 Project Location

The testing scripts are located inside the following project directories:

```text
ai-model/
│
├── dataset/
│   ├── analyze_dataset.py
│   ├── validate_dataset.py
│   ├── financial_problem_types.csv
│   ├── processed_financial_questions.csv
│   ├── prepare_dataset.py
│   └── preprocess_dataset.py
│
└── model/
    ├── classifier.py
    ├── test_classifier.py
    ├── train.py
    ├── predict.py
    └── financial_classifier.pth
```

The above structure shows the relevant files involved in model and dataset testing.

---

## 4. MLP Classifier Forward-Pass Testing

### 4.1 Purpose

The file `model/test_classifier.py` is used to perform a basic execution test of the custom MLP financial classifier.

The purpose of this test is to check whether:

1. The model can be imported.
2. The classifier can be initialized.
3. A sample input tensor can be passed to the model.
4. The model can perform its forward-pass computation.
5. The model produces an output tensor with the expected dimensions.

This test checks the basic execution of the model without performing a complete training or evaluation process.

### 4.2 Model Configuration

The test script defines the following model configuration:

```python
vocab_size = 141
embedding_dim = 16
hidden_dim = 32
num_classes = 4
```

Explanation:

| Parameter | Value | Purpose |
|---|---:|---|
| Vocabulary size | 141 | Number of token IDs supported by this test model |
| Embedding dimension | 16 | Size of the vector representation of each token |
| Hidden dimension | 32 | Number of neurons in the hidden layer |
| Number of classes | 4 | Number of financial categories |

The classifier is initialized using these parameters:

```python
model = FinancialClassifier(
    vocab_size,
    embedding_dim,
    hidden_dim,
    num_classes
)
```

This creates an instance of the `FinancialClassifier` class defined in `model/classifier.py`.

**Important:** The vocabulary size of 141 belongs to this basic test configuration. It should not be confused with the vocabulary size of 384 used in the later 360-question training pipeline.

### 4.3 Sample Input Tensor

The test script creates a sample input containing two tokenized questions:

```python
sample_input = torch.tensor([
    [2, 3, 4, 0, 0],
    [2, 5, 6, 7, 0]
])
```

The input tensor has the following structure:

```text
[
    [2, 3, 4, 0, 0],
    [2, 5, 6, 7, 0]
]
```

Explanation:

- Each row represents one tokenized question.
- Each integer represents a token ID.
- The value `0` is used as the padding token.
- Both questions are represented using a fixed sequence length of five positions.

The input tensor therefore contains two sample sequences.

Its dimensions are:

```text
[2, 5]
```

Where:

- 2 represents the number of input questions.
- 5 represents the number of token positions per question.

These are demonstration inputs used to test the model's forward pass, not actual financial question predictions.

### 4.4 Forward-Pass Execution

The test script passes the sample input into the model:

```python
output = model(sample_input)
```

This invokes the model's forward method.

During the forward pass, the model processes the token IDs through its embedding and classification layers.

The model produces four output scores for each input question, corresponding to the four financial categories.

The resulting tensor is printed:

```python
print("Model output:")
print(output)
```

### 4.5 Actual Model Output

The following output was obtained when the test script was executed:

```text
Model output:

tensor([
    [ 0.0067, -0.0239, -0.1929, -0.3354],
    [ 0.0891, -0.0183, -0.2938, -0.0955]
], grad_fn=<AddmmBackward0>)
```

The output contains two rows and four columns.

Each row represents the model output for one input question.

Each column corresponds to one of the four classification categories.

The values are raw output scores, known as **logits**.

They are not probability values.

The model would normally apply a softmax function to convert these logits into class probabilities before making a probability-based classification decision.

The `grad_fn=<AddmmBackward0>` part indicates that PyTorch is tracking the computation for gradient calculation.

### 4.6 Output Shape Verification

The test script also prints the dimensions of the output tensor:

```python
print("\nOutput shape:")
print(output.shape)
```

Actual output:

```text
Output shape:
torch.Size([2, 4])
```

This confirms that the model produces two rows and four output values per row.

The expected output shape is:

```text
[batch_size, num_classes]
```

In this test:

```text
[2, 4]
```

Where:

- Batch size = 2
- Number of classes = 4

The output shape is consistent with the configured classifier architecture.

### 4.7 Forward-Pass Test Result

**Result: Successful execution**

The test completed without
