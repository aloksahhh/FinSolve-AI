# LSTM Model Evaluation

## 1. Introduction

After training the LSTM classifier, the next step was to evaluate its performance using the reserved test dataset.

The evaluation process measures how effectively the trained model classifies financial word problems into four categories:

1. Simple Interest
2. Compound Interest
3. Loan EMI
4. Percentage

The best model checkpoint selected during training is used for evaluation.

## 2. Loading the Trained Model

The evaluation script loads the saved checkpoint from:

`model/financial_lstm_classifier.pth`

The checkpoint contains the model configuration and learned parameters.

The LSTM architecture is reconstructed using the saved configuration, and the learned weights are restored using `load_state_dict()`.

The model is then switched to evaluation mode using:

```python
model.eval()
```

## 3. Generating Predictions

The test input questions are moved to the selected computing device.

Predictions are generated without calculating gradients:

```python
with torch.no_grad():
    outputs = model(X_test)
    predictions = torch.argmax(outputs, dim=1)
```

The model generates four output scores for each question.

`torch.argmax()` selects the category with the highest score as the predicted class.

The predicted labels are then compared with the actual test labels.

## 4. Evaluation Metrics

The following metrics are used to measure model performance:

### 4.1 Accuracy

Accuracy measures the proportion of correctly classified questions out of all test questions.

\[
Accuracy = \frac{Correct\ Predictions}{Total\ Predictions}\times100
\]

### 4.2 Precision

Precision measures how many questions predicted as a particular category actually belong to that category.

\[
Precision = \frac{TP}{TP+FP}
\]

### 4.3 Recall

Recall measures how many actual questions belonging to a category were correctly identified.

\[
Recall = \frac{TP}{TP+FN}
\]

### 4.4 F1-Score

F1-score is the harmonic mean of precision and recall.

\[
F1 = 2\times\frac{Precision\times Recall}{Precision+Recall}
\]

These metrics provide a more detailed understanding of classification performance than accuracy alone.

## 5. LSTM Evaluation Results

The recorded evaluation results are:

| Metric | Result |
|---|---:|
| Best checkpoint epoch | 13 |
| Best validation loss | 0.2418 |
| Total test questions | 54 |
| Correct predictions | 49 |
| Incorrect predictions | 5 |
| Test accuracy | 90.74% |

The model correctly classified 49 out of 54 test questions.

## 6. Classification Report

The classification report produced the following results:

| Category | Precision | Recall | F1-Score | Support |
|---|---:|---:|---:|---:|
| Simple Interest | 0.94 | 0.94 | 0.94 | 17 |
| Compound Interest | 0.82 | 0.88 | 0.85 | 16 |
| Loan EMI | 0.93 | 0.93 | 0.93 | 15 |
| Percentage | 1.00 | 0.83 | 0.91 | 6 |
| Macro Average | 0.92 | 0.90 | 0.91 | 54 |
| Weighted Average | 0.91 | 0.91 | 0.91 | 54 |

### Observations

- Simple Interest achieved an F1-score of 0.94.
- Compound Interest achieved an F1-score of 0.85, the lowest among the four categories.
- Loan EMI achieved an F1-score of 0.93.
- Percentage achieved a precision of 1.00, meaning all predictions made for this category were correct.
- The percentage category had only six test examples, so its metrics should be interpreted carefully.

## 7. Confusion Matrix

The confusion matrix obtained during evaluation is:

| Actual / Predicted | Simple Interest | Compound Interest | Loan EMI | Percentage |
|---|---:|---:|---:|---:|
| Simple Interest | 16 | 1 | 0 | 0 |
| Compound Interest | 1 | 14 | 1 | 0 |
| Loan EMI | 0 | 1 | 14 | 0 |
| Percentage | 0 | 1 | 0 | 5 |

### Confusion Matrix Observations

- 16 out of 17 Simple Interest questions were classified correctly.
- 14 out of 16 Compound Interest questions were classified correctly.
- 14 out of 15 Loan EMI questions were classified correctly.
- 5 out of 6 Percentage questions were classified correctly.

The matrix shows that some questions were confused between Compound Interest and other financial categories.

## 8. Evaluation Conclusion

The LSTM classifier achieved a test accuracy of 90.74%, correctly classifying 49 out of 54 test questions.

The results demonstrate that the LSTM architecture can learn sequential patterns in financial word problems and perform classification across all four categories.

Although the model performed well, some classification errors remain, particularly involving Compound Interest.

The evaluation results will be used later to compare the LSTM classifier with the MLP classifier.

The test dataset contains only 54 questions, so these results should be considered an initial experimental evaluation rather than proof of performance on all possible financial word problems.
