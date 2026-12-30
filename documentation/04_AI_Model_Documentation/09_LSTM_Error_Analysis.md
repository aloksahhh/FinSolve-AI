# LSTM Model Error Analysis

## 1. Introduction

After evaluating the LSTM classifier, an additional error analysis was performed to understand the questions that the model classified incorrectly.

The model achieved 90.74% test accuracy, correctly classifying 49 out of 54 questions.

The purpose of this analysis is to identify incorrect predictions, examine possible classification difficulties, and understand where the model may need improvement.

## 2. Error Analysis Methodology

The error analysis is implemented in:

`model/error_analysis_lstm.py`

The script follows these steps:

1. Loads and prepares the dataset using `prepare_data()`.
2. Reads the processed financial questions CSV file.
3. Recreates the same stratified train, validation, and test split using `random_state=42`.
4. Loads the saved LSTM checkpoint.
5. Reconstructs the LSTM classifier using the saved configuration.
6. Loads the trained model parameters.
7. Generates predictions for the test dataset.
8. Compares predicted labels with actual labels.
9. Displays only incorrectly classified questions.

The test split is recreated using the same parameters as the dataset preparation process. This allows each test tensor to be matched with its corresponding original question.

## 3. Incorrect Predictions

The LSTM classifier produced five incorrect predictions.

### Error 1

**Question:**

"A deposit doubles to Rs 20000 in 10 years under compound interest. Find the annual rate"

- Actual category: Compound Interest
- Predicted category: Loan EMI

### Error 2

**Question:**

"An item is sold for 5400 after a 10 percent discount. Find its original price"

- Actual category: Percentage
- Predicted category: Compound Interest

### Error 3

**Question:**

"Find the interest earned when my investment grows with quarterly compounding"

- Actual category: Compound Interest
- Predicted category: Simple Interest

### Error 4

**Question:**

"Find the maturity value of Rs 85000 at 6 percent simple interest after 4 years"

- Actual category: Simple Interest
- Predicted category: Compound Interest

### Error 5

**Question:**

"Find the amount payable every month for borrowing Rs 880000 at 8 percent for 9 years"

- Actual category: Loan EMI
- Predicted category: Compound Interest

## 4. Error Analysis Summary

| Metric | Result |
|---|---:|
| Total test questions | 54 |
| Correct predictions | 49 |
| Incorrect predictions | 5 |
| Test accuracy | 90.74% |

### Error Distribution

| Actual Category | Incorrect Predictions |
|---|---:|
| Simple Interest | 1 |
| Compound Interest | 2 |
| Loan EMI | 1 |
| Percentage | 1 |
| **Total** | **5** |

## 5. Observations

### 5.1 Compound Interest Classification

Compound Interest appears in four of the five incorrect predictions, either as the actual category or as the predicted category.

This suggests that the distinction between Compound Interest and other financial problem types is worth investigating further.

### 5.2 Similar Financial Terminology

Different financial categories may contain overlapping words such as:

- Interest
- Rate
- Amount
- Investment
- Payment

The presence of similar terminology may make some questions difficult to distinguish.

However, the observed errors alone do not prove that shared vocabulary is their cause.

### 5.3 Percentage Classification

The discount-related question was incorrectly classified as Compound Interest.

This indicates that the model may need more varied examples involving discounts, selling prices, and original price calculations.

### 5.4 Loan EMI Classification

One monthly repayment question was incorrectly classified as Compound Interest.

This suggests that more varied examples involving loan repayment periods, monthly instalments, and borrowing amounts may help the model learn better distinctions.

## 6. Possible Improvements

Based on the observed errors, the following improvements can be investigated:

1. Add more varied Compound Interest questions.
2. Include additional discount and original-price examples in the Percentage category.
3. Add diverse loan repayment and monthly instalment questions.
4. Improve the balance and diversity of the dataset.
5. Experiment with different model architectures and hyperparameters.
6. Re-evaluate the model using a separate test dataset after making changes.

Any additional training examples should be added to the training data, not directly used to train on the existing test examples. The test dataset must remain separate to avoid data leakage.

## 7. Conclusion

The LSTM classifier correctly classified 49 out of 54 test questions, achieving an accuracy of 90.74%.

The error analysis identified five incorrect predictions. Compound Interest appeared in four of these errors, indicating an area that deserves further investigation.

The findings provide useful information about the model's current limitations and possible improvements for future experiments.

This analysis also helps establish a basis for comparing the LSTM classifier with the MLP classifier.
