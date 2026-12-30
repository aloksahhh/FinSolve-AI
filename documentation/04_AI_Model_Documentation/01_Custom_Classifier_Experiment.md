# Custom Financial Classifier — Experiment 1

## 1. Experiment Overview

The first custom financial problem classifier was developed using PyTorch. Its purpose is to identify the category of a financial word problem.

## 2. Dataset

- Total questions: 120
- Simple Interest: 30
- Compound Interest: 30
- Loan EMI: 30
- Percentage: 30

Dataset split:
- Training: 84
- Validation: 18
- Testing: 18

Vocabulary size: 225

## 3. Model Architecture

- Embedding layer: 16 dimensions
- Hidden layer: 32 neurons
- Activation function: ReLU
- Output layer: 4 classes
- Loss function: Cross Entropy Loss
- Optimizer: Adam
- Learning rate: 0.001
- Training epochs: 30

## 4. Training Environment

- Device: Apple Silicon Mac
- Framework: PyTorch
- Hardware acceleration: Apple MPS

## 5. Validation Results

Training run used for the saved model:
- Final training loss: 0.5298
- Final validation loss: 0.6168
- Validation accuracy: 77.78%

## 6. Unseen Question Experiment

Five additional questions were used for an initial qualitative prediction check.

- Correct classifications: 4
- Incorrect classifications: 1
- Observed accuracy: 80%

One question asking about interest without specifying the interest method was classified as compound interest. This demonstrates that ambiguous questions require additional handling.

## 7. Limitations

- Small dataset.
- Limited vocabulary and basic tokenizer.
- Numerical values are not handled as structured financial parameters.
- The model only classifies broad problem categories.
- It does not calculate financial answers.
- Ambiguous questions are not reliably detected.

## 8. Conclusion

The experiment demonstrates that a small neural network can learn an initial classification task for financial word problems. Further dataset expansion, improved preprocessing, ambiguity detection, and evaluation are required before integration into the complete FinSolve AI platform.

## Final Test Evaluation

The trained financial question classifier was evaluated
on the held-out test dataset.

### Test Dataset

- Total test questions: 18
- Simple Interest: 5
- Compound Interest: 4
- Loan EMI: 5
- Percentage: 4

### Evaluation Results

- Test Accuracy: 83.33%
- Correct Predictions: 15
- Incorrect Predictions: 3
- Macro Precision: 87%
- Macro Recall: 85%
- Macro F1-Score: 84%

### Observations

The classifier achieved 83.33% accuracy on the
held-out test dataset.

Percentage and Compound Interest achieved 100%
recall in this evaluation.

Loan EMI achieved 60% recall. Some Loan EMI
questions were incorrectly classified as Simple
Interest or Compound Interest.

### Limitations

The test dataset contains only 18 questions.
Therefore, the evaluation results should be treated
as an initial performance baseline.

Further testing with a larger and more diverse
dataset is required to evaluate generalization.