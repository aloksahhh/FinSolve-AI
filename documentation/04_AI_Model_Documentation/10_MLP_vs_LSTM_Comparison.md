# MLP vs LSTM Model Comparison

## 1. Introduction

FinSolve AI implements two neural network architectures for financial word problem classification:

1. Multi-Layer Perceptron (MLP) Classifier
2. Long Short-Term Memory (LSTM) Classifier

Both models were trained using the same financial question dataset and evaluated using the same test dataset.

The purpose of this comparison is to understand their classification performance and identify the strengths and limitations of each architecture.

## 2. Dataset and Experimental Setup

Both models use the same prepared dataset containing 360 financial questions.

The dataset is divided into:

| Dataset | Questions |
|---|---:|
| Training | 252 |
| Validation | 54 |
| Testing | 54 |
| Total | 360 |

Both models use the same deterministic, stratified dataset split with `random_state=42`.

The four classification categories are:

1. Simple Interest
2. Compound Interest
3. Loan EMI
4. Percentage

This common test dataset makes the comparison more consistent because both models are evaluated on the same questions.

## 3. Architectural Differences

### 3.1 MLP Classifier

The MLP classifier consists of:

- Embedding layer
- Masked mean pooling
- Fully connected layer
- ReLU activation
- Output layer

The model converts token IDs into embedding vectors and calculates their masked mean representation.

It does not preserve the original word order through its mean pooling operation.

### 3.2 LSTM Classifier

The LSTM classifier consists of:

- Embedding layer
- LSTM layer
- Packed sequence processing
- Fully connected layer
- ReLU activation
- Output layer

The LSTM processes the question as a sequence and maintains hidden and cell states while reading tokens.

Packed sequences are used to avoid processing padding positions as actual words.

## 4. Overall Evaluation Results

The recorded test results are:

| Metric | MLP Classifier | LSTM Classifier |
|---|---:|---:|
| Total test questions | 54 | 54 |
| Correct predictions | 52 | 49 |
| Incorrect predictions | 2 | 5 |
| Test accuracy | 96.30% | 90.74% |
| Macro F1-score | 0.95 | 0.91 |
| Weighted F1-score | 0.96 | 0.91 |

The MLP classifier achieved a higher test accuracy than the LSTM classifier in this experiment.

The accuracy difference is approximately 5.56 percentage points.

## 5. Category-wise F1-Score Comparison

| Category | MLP F1-Score | LSTM F1-Score |
|---|---:|---:|
| Simple Interest | 0.94 | 0.94 |
| Compound Interest | 1.00 | 0.85 |
| Loan EMI | 0.97 | 0.93 |
| Percentage | 0.91 | 0.91 |

### Observations

**Simple Interest:**

Both models achieved an F1-score of 0.94, showing similar performance for this category.

**Compound Interest:**

The MLP achieved an F1-score of 1.00, while the LSTM achieved 0.85. This was the largest performance difference between the two models.

**Loan EMI:**

The MLP achieved 0.97, compared with 0.93 for the LSTM.

**Percentage:**

Both models achieved an F1-score of 0.91.

The Percentage category has only six test examples, so its metrics should be interpreted carefully.

## 6. Error Comparison

The MLP classifier produced two incorrect predictions:

1. A discount and original-price question was classified as Simple Interest instead of Percentage.
2. A monthly loan repayment question was classified as Simple Interest instead of Loan EMI.

The LSTM classifier produced five incorrect predictions:

1. A Compound Interest question was classified as Loan EMI.
2. A discount question was classified as Compound Interest.
3. A Compound Interest question was classified as Simple Interest.
4. A Simple Interest question was classified as Compound Interest.
5. A Loan EMI question was classified as Compound Interest.

Compound Interest appeared in four of the five LSTM errors.

These observations identify areas that may benefit from further dataset improvements and experimentation.

## 7. Performance Analysis

Based on the recorded results:

- The MLP classifier achieved higher overall test accuracy.
- The MLP classifier produced fewer incorrect predictions.
- Both models performed similarly on Simple Interest and Percentage according to their F1-scores.
- The largest difference was observed in Compound Interest classification.
- The LSTM architecture provides sequential processing, but this did not translate into better test performance in the current experiment.

The results demonstrate that a more complex architecture does not automatically guarantee better performance on a small dataset.

## 8. Limitations

The comparison has several limitations:

1. The dataset contains only 360 questions.
2. The test dataset contains only 54 questions.
3. The Percentage category has only six test examples.
4. The results represent a particular training and testing configuration.
5. Performance may change with a larger and more diverse dataset.
6. Additional experiments with different hyperparameters and random seeds may produce different results.

Therefore, the results should not be interpreted as proof that MLP is universally better than LSTM.

## 9. Conclusion

Both MLP and LSTM classifiers were successfully implemented and evaluated as part of the FinSolve AI project.

The MLP classifier achieved 96.30% test accuracy, while the LSTM classifier achieved 90.74% test accuracy.

For the current dataset and experimental configuration, the MLP classifier demonstrated better overall classification performance.

The comparison also helped identify differences in how the two architectures process financial word problems.

These findings provide a foundation for selecting a classifier for the next stage of FinSolve AI development and for conducting further experiments as the dataset grows.