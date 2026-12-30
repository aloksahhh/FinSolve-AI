# MLP Classifier Error Analysis

## 1. Introduction

After evaluating the MLP classifier, an error analysis was performed to identify questions that were incorrectly classified by the model.

The implementation is available in:

`model/error_analysis.py`

The purpose of error analysis is to understand the classification mistakes and identify areas where the dataset or model may need improvement.

## 2. Error Analysis Methodology

The error analysis script follows these steps:

1. Loads the prepared testing tensors.
2. Loads the processed financial questions dataset.
3. Recreates the original stratified dataset split using `random_state=42`.
4. Loads the trained MLP model checkpoint.
5. Generates predictions for all testing questions.
6. Compares predicted labels with actual labels.
7. Displays questions where the actual and predicted categories differ.
8. Calculates the total number of correct and incorrect predictions.

The original question text is retrieved from the recreated testing dataset using the corresponding row index.

This makes it possible to inspect the actual financial questions behind the incorrect predictions.

## 3. Identified Classification Errors

The MLP classifier produced two incorrect predictions during testing.

### Error 1: Percentage Classification

**Question:**

An item is sold for 5400 after a 10 percent discount. Find its original price.

| Parameter | Result |
|---|---|
| Actual Category | percentage |
| Predicted Category | simple_interest |
| Result | Incorrect |

The model classified a percentage and discount problem as a simple-interest problem.

### Error 2: Loan EMI Classification

**Question:**

What regular payment is needed each month to repay Rs 540000 over 5 years at 11 percent interest?

| Parameter | Result |
|---|---|
| Actual Category | loan_emi |
| Predicted Category | simple_interest |
| Result | Incorrect |

The model classified a monthly loan repayment problem as a simple-interest problem.

## 4. Error Analysis Summary

| Evaluation Parameter | Result |
|---|---:|
| Total Testing Questions | 54 |
| Correct Predictions | 52 |
| Incorrect Predictions | 2 |
| Test Accuracy | 96.30% |

Both incorrect predictions were classified as simple interest.

## 5. Observations

The identified errors highlight areas that may require further investigation.

### 5.1 Similar Financial Terminology

Financial problem categories may contain overlapping terminology.

For example, interest and percentage-related terms can appear in different types of financial questions.

The model may be confusing some of these patterns, although the two observed errors alone do not establish the cause.

### 5.2 Percentage and Discount Problems

The percentage question involving an item discount was incorrectly classified as simple interest.

Additional varied examples involving discounts and original prices may help investigate this classification boundary.

### 5.3 Loan EMI Problems

The loan EMI question involved regular monthly payments, a loan amount, and an interest rate.

The incorrect prediction suggests that loan repayment questions are another area worth investigating.

## 6. Potential Improvement Areas

Based on the observed errors, the following improvements can be explored:

1. Increase the variety of percentage and discount examples in the dataset.
2. Include more loan EMI questions involving monthly repayments and loan durations.
3. Improve the distinction between similar financial problem categories.
4. Experiment with different model architectures.
5. Compare MLP performance with the LSTM classifier.

These are proposed improvement areas and should be tested through separate experiments.

## 7. Avoiding Data Leakage

The two incorrectly classified questions belong to the testing dataset.

They should not simply be added to the training dataset while retaining the same testing examples for final evaluation.

Doing so would expose the model to questions that are also used to measure its performance.

Any future dataset changes should be followed by an appropriate new evaluation strategy, with a separate held-out test set where possible.

## 8. Conclusion

The MLP classifier correctly classified 52 out of 54 testing questions, achieving 96.30% accuracy.

Error analysis identified two incorrectly classified questions: one percentage problem and one loan EMI problem. Both were predicted as simple-interest questions.

These findings provide useful information about the current model's limitations and help identify possible directions for improving financial problem classification in FinSolve AI.
