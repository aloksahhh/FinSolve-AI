# FinSolve AI – Dataset Design and Description

## 1. Introduction

The dataset is an important component of FinSolve AI, a Multi-Model Financial Word Problem Solver.

The primary purpose of the dataset is to train machine learning models to identify the category of a financial word problem based on its textual description.

The classification model receives a financial question as input and predicts the financial problem category to which it belongs.

The dataset has been designed to cover different types of basic financial mathematics problems.

## 2. Dataset Objective

The main objectives of creating the dataset are:

- To provide labelled financial word problems for supervised machine learning.
- To train models to distinguish between different financial problem categories.
- To evaluate the classification performance of different neural network architectures.
- To provide a foundation for the future development of a financial problem-solving engine.

## 3. Dataset File Structure

The primary dataset is maintained in CSV format.

**Original dataset location:**

`ai-model/dataset/financial_problem_types.csv`

**Processed dataset location:**

`ai-model/dataset/processed_financial_questions.csv`

The original dataset contains the financial questions and their corresponding category labels.

The processed dataset contains the original question, its category, and the cleaned version of the question generated during preprocessing.

## 4. Dataset Schema

### 4.1 Original Dataset

The original CSV contains the following columns:

| Column | Data Type | Description |
|---|---|---|
| question | String | Financial word problem provided as input |
| category | String (Categorical) | Correct financial problem category |

### 4.2 Processed Dataset

The processed dataset contains:

| Column | Data Type | Description |
|---|---|---|
| question | String | Original financial question |
| category | String (Categorical) | Assigned category label |
| cleaned_question | String | Preprocessed version of the question |

## 5. Financial Problem Categories

The dataset currently contains four financial problem categories.

### 5.1 Simple Interest

Simple interest is calculated only on the original principal amount throughout the specified period.

Examples of problems include:
- Calculating simple interest.
- Finding the principal amount.
- Finding the annual interest rate.
- Calculating the total amount after a specified period.

### 5.2 Compound Interest

Compound interest is calculated on the principal amount along with previously accumulated interest.

Examples of problems include:
- Calculating compound interest.
- Finding the compound amount.
- Finding the annual compound interest rate.
- Problems involving annual or quarterly compounding.

### 5.3 Loan EMI

Loan EMI (Equated Monthly Instalment) represents a fixed periodic repayment amount made by a borrower towards a loan.

Examples of problems include:
- Calculating monthly loan instalments.
- Finding loan repayment amounts.
- Problems involving loan principal, interest rate and repayment duration.

### 5.4 Percentage

Percentage problems involve calculating a value as a proportion of another value.

Examples of problems include:
- Calculating percentages.
- Finding original prices after discounts.
- Calculating percentage increases and decreases.
- Finding the percentage difference between values.

## 6. Final Dataset Distribution

After dataset expansion, cleaning and duplicate verification, the dataset contains 360 financial questions.

| Category | Number of Questions |
|---|---:|
| Simple Interest | 110 |
| Compound Interest | 110 |
| Loan EMI | 100 |
| Percentage | 40 |
| **Total** | **360** |

The dataset is not perfectly balanced. The Percentage category contains fewer examples than the other three categories.

This imbalance is documented as a potential area for future dataset improvement.

## 7. Dataset Preparation and Labelling

Each financial question is assigned one of the four predefined category labels.

The category labels are used as target values during supervised model training.

The following numerical mapping is used:

| Category | Numerical Label |
|---|---:|
| simple_interest | 0 |
| compound_interest | 1 |
| loan_emi | 2 |
| percentage | 3 |

These numerical labels allow the classification models to process the target categories during training.

## 8. Dataset Quality Verification

Dataset quality was checked during development.

The following checks were performed:

- Verification of the total number of questions.
- Verification of category-wise question counts.
- Identification of duplicate questions.
- Replacement of duplicate entries with distinct questions.
- Verification of the final dataset after modification.

**Final verification results:**

- Total questions: 360
- Duplicate questions: 0
- Number of categories: 4

## 9. Dataset Splitting

The dataset was divided into three subsets for model development and evaluation.

| Dataset Subset | Percentage | Number of Questions |
|---|---:|---:|
| Training | 70% | 252 |
| Validation | 15% | 54 |
| Testing | 15% | 54 |
| **Total** | **100%** | **360** |

A stratified splitting strategy was used to maintain category representation across the three subsets.

The split was performed using `train_test_split` from Scikit-learn with `random_state=42`.

The same splitting configuration was used for both the MLP and LSTM experiments to support a fair model comparison.

## 10. Dataset Limitations and Future Improvements

Although the current dataset provides a foundation for training the classification models, some limitations remain.

1. The dataset contains only 360 questions.
2. The Percentage category has fewer examples than the other categories.
3. Some financial questions may have similar wording despite belonging to different categories.
4. The dataset may not cover all variations of real-world financial questions.
5. More diverse questions are required to improve the model's ability to generalize to unseen inputs.

Future improvements will focus on:

- Increasing the number of questions in each category.
- Improving category balance.
- Adding more variations in financial terminology and sentence structure.
- Reviewing ambiguous or incorrectly labelled questions.
- Evaluating the models on additional unseen questions.

## 11. Conclusion

The dataset currently contains 360 labelled financial word problems distributed across four categories: Simple Interest, Compound Interest, Loan EMI and Percentage.

It has been preprocessed, checked for duplicate questions and divided into training, validation and testing subsets.

This dataset serves as the foundation for the MLP and LSTM classification models developed as part of FinSolve AI.
