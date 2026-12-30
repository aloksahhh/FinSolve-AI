# Financial Solver Architecture and Integration — FinSolve AI

## 1. Introduction

The Financial Solver is the central coordination component of the FinSolve AI project.

The individual components developed earlier perform different responsibilities:

- The rule-based identification component identifies financial problem categories using predefined keywords.
- The ML classifier predicts financial problem categories when rule-based identification cannot identify the question.
- The numerical extraction component extracts financial values from the question.
- The calculation modules perform the mathematical calculations.

The Financial Solver connects these components and manages the complete processing flow.

Its main responsibility is to accept a financial question, identify its category, select the appropriate calculation module, and return the final result.

The central function implemented in this module is:

```python
solve_financial_question(question)
```

This function acts as the entry point for solving text-based financial word problems.

## 2. Objectives of the Financial Solver

The main objectives are:

1. Provide a single entry point for solving financial questions.
2. Integrate rule-based problem identification.
3. Integrate the trained ML classification model.
4. Use ML classification only when rule-based identification returns `unknown`.
5. Apply a confidence-based decision before using an ML prediction.
6. Route questions to the appropriate calculation module.
7. Coordinate numerical extraction and mathematical calculations.
8. Handle different calculation statuses.
9. Return structured results.
10. Provide a unified processing pipeline for the text-based FinSolve AI prototype.

## 3. Financial Solver Location

The main implementation is stored at:

```text
ai-model/solver/financial_solver.py
```

The project structure is:

```text
FinSolve-AI/
│
├── ai-model/
│   │
│   ├── extraction/
│   │   └── numerical_extractor.py
│   │
│   ├── model/
│   │   ├── classifier.py
│   │   ├── predict.py
│   │   └── financial_classifier.pth
│   │
│   ├── calculation/
│   │   ├── simple_interest.py
│   │   ├── compound_interest.py
│   │   ├── loan_emi.py
│   │   └── percentage.py
│   │
│   ├── solver/
│   │   └── financial_solver.py
│   │
│   └── dataset/
│
└── documentation/
```

## 4. Components Integrated into the Financial Solver

The Financial Solver imports functions from the extraction, model, and calculation modules.

### 4.1 Rule-Based Identification

The solver imports:

```python
from extraction.numerical_extractor import identify_financial_problem
```

This function identifies the financial problem category using predefined keywords and phrases.

The supported categories are:

- `simple_interest`
- `compound_interest`
- `loan_emi`
- `percentage`
- `unknown`

Rule-based identification is the first method used by the Financial Solver.

### 4.2 ML Classifier

The solver imports:

```python
from model.predict import predict_category
```

The trained ML classifier is used when the rule-based identification function returns `unknown`.

The prediction function returns three values:

```python
predicted_category, confidence, prediction_status
```

Their meanings are:

| Return Value | Meaning |
|---|---|
| `predicted_category` | Financial problem category predicted by the model. |
| `confidence` | Model confidence score for the predicted category. |
| `prediction_status` | Indicates whether the prediction is accepted or uncertain. |

The prediction function uses a confidence threshold of 0.60.

Therefore:

- Confidence below 0.60 produces an `uncertain` prediction status.
- Confidence at or above 0.60 produces an `accepted` prediction status.

The solver uses this status to decide whether it should proceed with the predicted category.

### 4.3 Calculation Modules

The solver imports four category-specific solving functions:

```python
from calculation.simple_interest import solve_simple_interest_question

from calculation.compound_interest import solve_compound_interest_question

from calculation.loan_emi import solve_loan_emi_question

from calculation.percentage import solve_percentage_question
```

Each function is responsible for processing its respective financial problem.

| Function | Supported Category |
|---|---|
| `solve_simple_interest_question()` | Simple Interest |
| `solve_compound_interest_question()` | Compound Interest |
| `solve_loan_emi_question()` | Loan EMI |
| `solve_percentage_question()` | Percentage |

## 5. Overall System Architecture

The Financial Solver follows a hybrid architecture that combines rule-based identification and machine learning.

The rule-based component is used first. The ML classifier acts as a fallback when the rule-based component cannot identify the problem.

After identifying the category, the solver routes the question to the corresponding calculation module.

### 5.1 Architecture Diagram

```text
                    User Input
                        |
                        |
                        v
               Financial Question
                        |
                        v
                Financial Solver
                        |
                        v
             Rule-Based Identification
                        |
                 Is Category Known?
                        |
              +---------+---------+
              |                   |
             Yes                  No
              |                   |
              |                   v
              |              ML Classifier
              |                   |
              |                   v
              |            Confidence Check
              |                   |
              |             +-----+-----+
              |             |           |
              |          Accepted    Uncertain
              |             |           |
              |             |           v
              |             |      Return Uncertain
              |             |
              +-------------+
                        |
                        v
              Identified Category
                        |
                        v
                Module Selection
                        |
          +-------------+-------------+
          |             |             |
          v             v             v
      Simple         Compound       Loan EMI
      Interest       Interest       Module
      Module         Module
          |
          +-------------------------------+
                        |
                        v
                 Percentage Module
                        |
                        v
             Numerical Information
                    Extraction
                        |
                        v
               Input Validation
                        |
                        v
               Financial Formula
                        |
                        v
                Structured Result
```

The diagram shows the logical processing stages. The actual implementation uses conditional statements to select exactly one calculation module.

## 6. Detailed Processing Flow

The main function is:

```python
solve_financial_question(question)
```

It performs four major stages.

### 6.1 Step 1: Rule-Based Problem Identification

The first operation is:

```python
problem_type = identify_financial_problem(question)
```

The solver sends the user's question to the rule-based identification function.

This function checks for predefined words and phrases associated with the supported financial categories.

For example:

**Question:**

```text
Calculate simple interest on Rs. 80000 at 7 percent for 4 years.
```

The identification function returns:

```python
simple_interest
```

The solver also initializes two variables:

```python
classification_source = "rule_based"
confidence = None
```

The `classification_source` variable records which classification method identified the category.

The `confidence` variable is initially set to `None` because rule-based identification does not generate an ML confidence score.

### 6.2 Step 2: ML Classifier Fallback

The solver checks whether the rule-based identification result is:

```python
unknown
```

If it is not `unknown`, the solver continues directly to module selection.

If the category is `unknown`, the ML classifier is called:

```python
predicted_category, confidence, prediction_status = (
    predict_category(question)
)
```

This allows the system to recognize some financial questions that do not contain the exact keywords expected by the rule-based identification function.

#### Why ML Classification Is Used as a Fallback

Rule-based identification depends on predefined words and phrases.

A user may express the same financial concept using different wording.

For example:

```text
How much interest will I earn on 80000 at 7 percent for 4 years?
```

This question does not explicitly contain the phrase `simple interest`.

Therefore, the rule-based identification function may return `unknown`.

The ML classifier can then use the learned patterns in the training dataset to predict a financial category.

This is the reason the project combines rule-based identification and machine learning.

### 6.3 Step 3: Confidence-Based Decision

After obtaining the ML prediction, the solver checks:

```python
if prediction_status == "uncertain":
```

If the prediction status is uncertain, the solver does not call a calculation module.

Instead, it immediately returns:

```python
{
    "status": "uncertain",
    "problem_type": predicted_category,
    "message": "The ML classifier is not confident enough to identify this financial problem.",
    "confidence": round(confidence, 4),
    "classification_source": "ml_model"
}
```

This prevents the solver from automatically proceeding with an ML prediction that does not meet the confidence threshold.

If the prediction is accepted, the solver updates:

```python
problem_type = predicted_category
classification_source = "ml_model"
```

The predicted category is now used for calculation-module selection.

### 6.4 Step 4: Calculation Module Selection

After identifying the category, the solver uses conditional statements to select the corresponding calculation function.

The routing logic is:

```python
if problem_type == "simple_interest":

    result = solve_simple_interest_question(
        question,
        problem_type
    )

elif problem_type == "compound_interest":

    result = solve_compound_interest_question(
        question,
        problem_type
    )

elif problem_type == "loan_emi":

    result = solve_loan_emi_question(
        question,
        problem_type
    )

elif problem_type == "percentage":

    result = solve_percentage_question(
        question,
        problem_type
    )
```

Only the matching calculation function is called.

The solver passes two arguments:

- `question`: Original financial question.
- `problem_type`: Category already identified by the solver.

Passing the identified category avoids requiring the calculation module to identify the category again.

### 6.5 Step 5: Unsupported Category Handling

The solver includes a final `else` branch.

If the identified category does not match any supported calculation module, it returns:

```python
{
    "status": "unsupported",
    "problem_type": "unknown",
    "message": "This financial problem type is not supported yet."
}
```

This provides a fallback response when no supported calculation route is available.

### 6.6 Step 6: Classification Information

After the calculation module returns its result, the solver adds:

```python
result["classification_source"] = classification_source
```

This records whether the category was identified through:

- `rule_based`
- `ml_model`

If ML classification was used, the confidence score is also added:

```python
if confidence is not None:
    result["confidence"] = round(confidence, 4)
```

For rule-based identification, the confidence field is not added.

For ML-based identification, the confidence is returned as a decimal value rounded to four decimal places.

## 7. Rule-Based and ML-Based Classification

The hybrid identification approach is one of the important architectural decisions in FinSolve AI.

### 7.1 Rule-Based Identification

Rule-based identification is used first because it can directly recognize questions containing supported keywords and phrases.

Advantages:

- Simple to execute.
- Does not require model inference for recognized categories.
- Easy to understand and debug.
- Provides a predictable first-stage classification path.

Limitation:

- Depends on predefined words and phrases.
- May fail to identify questions expressed using unfamiliar wording.

### 7.2 ML-Based Identification

The ML classifier is used when rule-based identification returns `unknown`.

Advantages:

- Can recognize patterns learned from training examples.
- Can help identify questions with different wording.
- Reduces dependence on exact keyword matching.

Limitations:

- Predictions depend on the quality and coverage of the training dataset.
- Classification confidence does not guarantee correctness.
- The current classifier supports only four financial output categories.
- The current classification design does not include a dedicated unknown or non-financial output class.

### 7.3 Comparison

| Feature | Rule-Based Identification | ML Classification |
|---|---|---|
| Method | Predefined keyword matching | Learned patterns |
| Execution | First | Fallback |
| Training Required | No | Yes |
| Confidence Score | Not generated | Generated |
| Output Categories | Four categories and unknown | Four trained categories |
| Main Limitation | Wording dependency | Dataset and model dependency |

## 8. Classification Source Tracking

The solver records which method was responsible for identifying the category.

This is implemented through:

```python
classification_source = "rule_based"
```

If ML classification is required:

```python
classification_source = "ml_model"
```

This information is useful for:

1. Understanding the processing path.
2. Debugging classification behavior.
3. Evaluating the contribution of the ML classifier.
4. Comparing rule-based and ML-based question handling.
5. Displaying classification information during testing.

### Example: Rule-Based Classification

```text
Question:
Calculate simple interest on Rs. 80000 at 7 percent for 4 years.

Problem Type:
simple_interest

Classification Source:
rule_based
```

### Example: ML-Based Classification

```text
Question:
How much interest will I earn on 80000 at 7 percent for 4 years?

Problem Type:
simple_interest

Classification Source:
ml_model

ML Confidence:
72.90%
```

The confidence value above is an example from the recorded solver testing.

## 9. Structured Result Handling

The Financial Solver returns a Python dictionary.

The exact dictionary fields depend on the calculation module and the outcome.

### 9.1 Successful Result

A successful result includes:

- Status
- Problem type
- Input values
- Calculated values
- Classification source
- ML confidence when applicable

Example:

```python
{
    "status": "success",
    "problem_type": "simple_interest",
    "principal": 80000.0,
    "rate": 7.0,
    "time": 4.0,
    "simple_interest": 22400.0,
    "total_amount": 102400.0,
    "classification_source": "rule_based"
}
```

### 9.2 Incomplete Result

An incomplete result indicates that the calculation module could not obtain all required information.

Example:

```python
{
    "status": "incomplete",
    "problem_type": "simple_interest",
    "message": "Missing required information: rate",
    "missing_fields": ["rate"],
    "classification_source": "rule_based"
}
```

The solver preserves the incomplete status returned by the calculation module.

### 9.3 Invalid Result

An invalid result indicates that a calculation module rejected an extracted numerical value.

For example, the loan EMI module rejects a negative annual interest rate.

The solver does not independently perform these numerical checks. It passes the question to the calculation module and preserves the returned result.

### 9.4 Uncertain Result

An uncertain result is returned directly by the Financial Solver when the ML classifier does not meet the required confidence threshold.

The calculation module is not called in this case.

### 9.5 Unsupported Result

An unsupported result is returned when the identified category does not match any available calculation route.

It can also be returned by an individual calculation module when that module receives a category it does not support.

## 10. Testing the Complete Financial Solver

The `financial_solver.py` file includes a `__main__` section for testing the complete system.

The test list contains nine questions.

These questions are divided into two groups.

### 10.1 Rule-Based Identification Tests

The first five questions test rule-based identification.

| No. | Question | Expected Category |
|---|---|---|
| 1 | Calculate simple interest on Rs. 80000 at 7 percent for 4 years. | Simple Interest |
| 2 | Calculate compound interest on Rs. 50000 at 8 percent for 2 years. | Compound Interest |
| 3 | Calculate EMI for a loan of Rs. 500000 at 10 percent for 5 years. | Loan EMI |
| 4 | Find 20 percent of 500. | Percentage |
| 5 | Calculate 20 percent discount on Rs. 5000. | Percentage |

These examples contain phrases recognized by the rule-based identification function.

### 10.2 ML-Based Identification Tests

The remaining four questions are intended to test the ML fallback path.

| No. | Question | Purpose |
|---|---|---|
| 6 | How much interest will I earn on 80000 at 7 percent for 4 years? | Tests alternate interest-question wording. |
| 7 | Find the monthly installment for a loan of 500000 over 5 years at 10 percent interest. | Tests alternate EMI wording. |
| 8 | A product costs 2000 and receives a discount of 15 percent. Find its selling price. | Tests alternate discount wording. |
| 9 | Tell me a joke. | Tests behavior on an unrelated question. |

The first three examples are intended to demonstrate ML-based identification when the rule-based function does not recognize the wording.

The joke example is included to observe how the current classifier behaves on unrelated input.

Because the model has only four financial output classes, it can still predict one of those categories for a non-financial question. A sufficiently high confidence score does not prove that the question is financial.

The current implementation does not yet contain a separate non-financial input rejection mechanism.

## 11. Recorded Integration Test Results

The following results were observed during the earlier complete solver test.

| No. | Question Type | Status | Classification Source |
|---|---|---|---|
| 1 | Simple Interest | Success | Rule-Based |
| 2 | Compound Interest | Success | Rule-Based |
| 3 | Loan EMI | Success | Rule-Based |
| 4 | Percentage of a Number | Success | Rule-Based |
| 5 | Discount | Success | Rule-Based |
| 6 | Alternate Interest Wording | Success | ML Model |
| 7 | Alternate Loan EMI Wording | Success | Rule-Based |
| 8 | Alternate Discount Wording | Incomplete | Rule-Based |
| 9 | Unrelated Question | Incomplete | ML Model |

Important observations:

1. The first five questions demonstrate successful rule-based identification and calculation.
2. The alternate interest question was identified through the ML fallback.
3. The alternate EMI question was recognized by the rule-based identification function.
4. The alternate discount question was identified as a percentage problem but did not provide all information in the form expected by the extraction logic.
5. The unrelated question was assigned a financial category by the ML classifier and reached the corresponding calculation module.

The last observation demonstrates an important limitation: the current ML classifier is a four-category classifier rather than a general financial-versus-non-financial detector.

## 12. Main System Processing Example

Consider the following question:

```text
How much interest will I earn on 80000 at 7 percent for 4 years?
```

The processing flow is:

### Step 1: User Input

The question enters:

```python
solve_financial_question(question)
```

### Step 2: Rule-Based Identification

The rule-based identification function checks the question.

It returns:

```python
unknown
```

because the question does not contain the exact simple-interest phrase recognized by the current rules.

### Step 3: ML Classification

The solver calls:

```python
predict_category(question)
```

The model predicts:

```text
Category: simple_interest
Confidence: 72.90%
```

The prediction is accepted because its confidence meets the configured threshold.

### Step 4: Category Assignment

The solver updates:

```python
problem_type = "simple_interest"
classification_source = "ml_model"
```

### Step 5: Calculation Module Selection

The solver calls:

```python
solve_simple_interest_question(
    question,
    problem_type
)
```

### Step 6: Numerical Extraction

The simple-interest module extracts:

```text
Principal: 80000
Rate: 7
Time: 4
```

### Step 7: Mathematical Calculation

The module calculates:

\[
SI = \frac{80000 \times 7 \times 4}{100}
\]

\[
SI = 22400
\]

Total amount:

\[
A = 80000+22400
\]

\[
A = 102400
\]

### Step 8: Result Integration

The Financial Solver adds the classification source and ML confidence.

The final result contains:

```text
Status: success
Problem Type: simple_interest
Classification Source: ml_model
ML Confidence: 72.90%
Simple Interest: 22400.0
Total Amount: 102400.0
```

This example demonstrates how the rule-based component, ML classifier, numerical extractor, and calculation module work together.

## 13. Advantages of the Current Architecture

### 13.1 Hybrid Identification

Combining rule-based identification and ML classification provides two different approaches to identifying financial problem categories.

### 13.2 Modular Design

Each calculation category has its own module.

This keeps the mathematical logic separated and makes individual modules easier to test.

### 13.3 Centralized Processing

The Financial Solver provides a single function for processing different supported financial questions.

### 13.4 Confidence-Based ML Decision

The solver does not automatically use every ML prediction. It checks the prediction status before proceeding.

### 13.5 Structured Results

The system returns information in dictionaries instead of only printing mathematical answers.

This makes the output easier to consume in other Python components.

### 13.6 Separation of Responsibilities

The project separates:

- Identification
- Classification
- Extraction
- Validation
- Calculation
- Result handling

This makes the current system easier to understand, test, and maintain.

## 14. Current Limitations

The current Financial Solver is a working text-based prototype, but it has limitations.

### 14.1 Non-Financial Question Detection

The current classifier supports only four financial categories.

It does not have a dedicated non-financial category.

As a result, an unrelated question can receive a financial category prediction.

The confidence threshold alone cannot reliably solve this problem.

### 14.2 Dependency on Extraction Patterns

Even when a financial question is correctly identified, the calculation can return an incomplete result if the numerical extraction patterns cannot identify the required values.

### 14.3 Classification Errors

The ML classifier may predict an incorrect financial category because its predictions depend on the training dataset and learned patterns.

### 14.4 Confidence Is Not a Guarantee

A high confidence score does not guarantee that a prediction is correct.

It represents the model's confidence in its predicted category, not proof that the input belongs to the financial domain.

### 14.5 Limited Problem Categories

The current solver supports four financial problem categories.

Other types of financial word problems are not implemented in the current calculation routing.

### 14.6 Text-Based Processing

The current solver accepts a text question.

It does not directly process handwritten images, scanned documents, or spreadsheet files.

## 15. Technologies and Concepts Used

| Technology or Concept | Purpose |
|---|---|
| Python | Implements the central solver. |
| Rule-Based Identification | Recognizes supported financial categories using predefined patterns. |
| PyTorch | Runs the trained ML classification model. |
| MLP Classifier | Predicts financial problem categories. |
| Python Functions | Organize the processing pipeline. |
| Module Imports | Connect the solver to extraction and calculation components. |
| Conditional Statements | Select classification and calculation paths. |
| Python Dictionaries | Return structured results. |
| Confidence Threshold | Controls whether an ML prediction is accepted. |

## 16. Conclusion

The Financial Solver integrates the main components developed for the text-based FinSolve AI prototype.

It begins with rule-based problem identification and uses the trained ML classifier when the rule-based approach returns `unknown`.

After identifying the financial problem category, it selects the corresponding calculation module.

The selected module extracts the required numerical values, checks the available information, performs the financial calculation, and returns a structured result.

The Financial Solver also adds classification metadata, including the identification method and ML confidence when applicable.

This architecture establishes a unified processing pipeline connecting problem identification, machine learning, numerical extraction, and mathematical calculation.

The current implementation demonstrates the integration of these components into a single text-based financial word problem solver.