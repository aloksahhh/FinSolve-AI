# FinSolve AI — Error Handling and Input Validation

## 1. Introduction

Error handling and input validation are important parts of the FinSolve AI text-based financial problem solver.

A financial word problem may contain missing numerical information, invalid values, unsupported operations, or wording that cannot be understood by the current extraction patterns.

To handle these situations, FinSolve AI uses structured response statuses and validation conditions across its classification and calculation components.

This document explains the error-handling mechanisms currently implemented in the project, including:

- Financial problem category validation.
- Missing numerical information detection.
- Numerical value validation.
- Machine learning confidence validation.
- Unsupported operation handling.
- Structured error responses.
- Current limitations and possible improvements.

## 2. Objectives

The main objectives of error handling and input validation are:

1. Prevent calculations when required numerical information is missing.
2. Identify invalid financial input values.
3. Reject unsupported problem categories and operations.
4. Prevent uncertain ML predictions from proceeding to calculation.
5. Return understandable messages describing unsuccessful processing.
6. Maintain consistent result structures across calculation modules.
7. Identify areas where the current validation mechanisms need improvement.

## 3. Error Handling Architecture

Error handling is distributed across the different components of FinSolve AI.

### 3.1 Numerical Extraction Layer

File:

`extraction/numerical_extractor.py`

Responsibilities:

- Extract numerical information from financial questions.
- Identify principal, interest rate, duration, and other required values.
- Return structured financial information.
- Return `None` for fields that could not be extracted in the relevant extraction functions.

The extraction layer provides the numerical information required by the calculation modules.

### 3.2 Machine Learning Classification Layer

File:

`model/predict.py`

Responsibilities:

- Predict the financial problem category.
- Calculate classification confidence using softmax probabilities.
- Compare the confidence score with the configured threshold.
- Return either an accepted or uncertain prediction status.

### 3.3 Financial Calculation Layer

Files:

- `calculation/simple_interest.py`
- `calculation/compound_interest.py`
- `calculation/loan_emi.py`
- `calculation/percentage.py`

Responsibilities:

- Check whether the selected problem category is supported.
- Check whether required numerical information is available.
- Validate numerical values where explicit validation has been implemented.
- Perform calculations only when the relevant checks pass.
- Return structured responses.

### 3.4 Main Solver Layer

File:

`solver/financial_solver.py`

Responsibilities:

- Coordinate rule-based identification and ML classification.
- Stop processing when ML confidence is insufficient.
- Route questions to the appropriate calculation module.
- Preserve the calculation module's response status.
- Attach classification source and confidence information where applicable.

## 4. Response Statuses

The current implementation uses five main response statuses.

### 4.1 Success

Status:

`success`

This status indicates that the required information was available and the calculation was completed.

Example:

```python
{
    "status": "success",
    "problem_type": "simple_interest",
    "simple_interest": 22400.0,
    "total_amount": 102400.0
}
```

The exact result fields depend on the selected calculation module.

### 4.2 Incomplete

Status:

`incomplete`

This status indicates that one or more required numerical values could not be extracted.

For example, a simple-interest problem requires:

- Principal
- Interest rate
- Time

If any required field is unavailable, the solver returns an incomplete response.

Example:

```python
{
    "status": "incomplete",
    "problem_type": "simple_interest",
    "message": "Missing required information: principal, rate, time",
    "missing_fields": [
        "principal",
        "rate",
        "time"
    ]
}
```

The calculation is not performed when required information is missing.

### 4.3 Invalid

Status:

`invalid`

This status indicates that an extracted numerical value violates a validation condition implemented in the calculation module.

Examples include:

- Negative loan principal.
- Negative annual loan interest rate.
- Zero or negative loan duration.
- Discount percentage outside the permitted range.
- Zero base value when calculating what percentage one value is of another.

Example:

```python
{
    "status": "invalid",
    "problem_type": "loan_emi",
    "message": "Loan principal must be greater than zero."
}
```

### 4.4 Unsupported

Status:

`unsupported`

This status indicates that a calculation module has received an unsupported problem category or operation.

For example, the simple-interest module checks whether the supplied category is `simple_interest`.

If another category is supplied, the module returns an unsupported response.

Example:

```python
{
    "status": "unsupported",
    "problem_type": "compound_interest",
    "message": "This question is not identified as a simple interest problem."
}
```

The percentage module also returns unsupported when the extracted operation does not match one of its implemented operations.

### 4.5 Uncertain

Status:

`uncertain`

This status is generated by the main solver when the ML classifier's confidence score is below the configured threshold.

Current threshold:

```python
0.60
```

If the predicted confidence is below 0.60, the solver returns an uncertain response without calling a calculation module.

Example:

```python
{
    "status": "uncertain",
    "problem_type": "percentage",
    "message": "The ML classifier is not confident enough to identify this financial problem.",
    "confidence": 0.52,
    "classification_source": "ml_model"
}
```

The predicted category and confidence in this example illustrate the response structure; they are not a recorded test result.

## 5. Missing Information Validation

Missing information validation is implemented separately in the financial calculation modules.

### 5.1 Simple Interest Validation

File:

`calculation/simple_interest.py`

Required fields:

| Field | Description |
|---|---|
| principal | Initial amount |
| rate | Annual interest rate |
| time | Investment duration |

The module creates a list named `missing_fields`.

It checks whether each required field contains `None`.

Conceptual implementation:

```python
required_fields = ["principal", "rate", "time"]

missing_fields = []

for field in required_fields:
    if financial_data[field] is None:
        missing_fields.append(field)
```

If missing fields are found, the module returns an incomplete response.

No simple-interest calculation is performed in that case.

### 5.2 Compound Interest Validation

File:

`calculation/compound_interest.py`

Required fields:

- principal
- rate
- time

The compound-interest module uses the same missing-field checking approach as the simple-interest module.

If one or more required values are unavailable, it returns:

`status = incomplete`

The compound-interest calculation is performed only when the required fields are available.

### 5.3 Loan EMI Validation

File:

`calculation/loan_emi.py`

Required fields:

| Field | Description |
|---|---|
| principal | Loan amount |
| annual_rate | Annual interest rate |
| time_in_months | Loan duration in months |

The module first checks whether all required values are available.

If information is missing, it returns an incomplete response.

For example:

```python
{
    "status": "incomplete",
    "problem_type": "loan_emi",
    "message": "Missing required information: annual_rate",
    "missing_fields": ["annual_rate"]
}
```

The exact missing fields depend on the input question.

### 5.4 Percentage Validation

File:

`calculation/percentage.py`

Required information depends on the percentage operation.

| Operation | Required fields |
|---|---|
| percentage_of | percentage, base_value |
| find_percentage | value, base_value |
| percentage_increase | original_value, new_value |
| percentage_decrease | original_value, new_value |
| discount | discount_percentage, original_price |

Each operation checks whether the required values are available.

If required information is missing, the corresponding function returns an incomplete response.

## 6. Numerical Value Validation

The current system does not apply identical numerical validation rules to every calculation module.

### 6.1 Simple Interest

The simple-interest module checks whether principal, rate, and time are available.

However, the current solver does not contain explicit numerical validation for:

- Negative principal.
- Negative interest rate.
- Zero duration.
- Negative duration.

If the required values are extracted, the module proceeds to the calculation function.

These are current implementation limitations, not implemented validation rules.

### 6.2 Compound Interest

The compound-interest module checks whether principal, rate, and time are available.

However, it does not currently implement explicit numerical validation for negative principal, negative interest rate, or invalid duration.

If all required fields are available, it proceeds to the compound-interest calculation.

### 6.3 Loan EMI

The EMI module contains explicit numerical validation.

#### Principal validation

Condition:

```python
principal <= 0
```

Error message:

```text
Loan principal must be greater than zero.
```

#### Annual interest rate validation

Condition:

```python
annual_rate < 0
```

Error message:

```text
Annual interest rate cannot be negative.
```

A zero annual interest rate is allowed by the current implementation.

The calculation function handles zero monthly interest separately.

#### Loan duration validation

Condition:

```python
time_in_months <= 0
```

Error message:

```text
Loan duration must be greater than zero.
```

The EMI calculation proceeds only after these validation conditions pass.

### 6.4 Percentage and Discount Validation

The percentage module implements different validation rules depending on the operation.

#### Discount validation

Original price must be greater than zero.

Condition:

```python
original_price <= 0
```

Error message:

```text
Original price must be greater than zero.
```

Discount percentage must be between 0 and 100.

Condition:

```python
discount_percentage < 0 or discount_percentage > 100
```

Error message:

```text
Discount percentage must be between 0 and 100.
```

#### Finding a percentage

When calculating what percentage one value represents of another, the base value must not be zero.

Condition:

```python
base_value == 0
```

Error message:

```text
Base value cannot be zero.
```

This prevents division by zero.

#### Percentage increase

The original value must be greater than zero.

Condition:

```python
original_value <= 0
```

The new value must be greater than or equal to the original value.

Condition:

```python
new_value < original_value
```

These checks prevent an invalid input from being treated as a percentage increase.

#### Percentage decrease

The original value must be greater than zero.

Condition:

```python
original_value <= 0
```

The new value must be less than or equal to the original value.

Condition:

```python
new_value > original_value
```

These checks prevent an invalid input from being treated as a percentage decrease.

## 7. ML Confidence Validation

File:

`model/predict.py`

The ML classifier uses softmax to calculate class probabilities.

The highest probability is selected as the predicted class confidence.

The implementation compares this confidence against the threshold of 0.60.

Conceptual logic:

```python
if confidence_score < 0.60:
    status = "uncertain"
else:
    status = "accepted"
```

The classifier returns:

- Predicted category.
- Confidence score.
- Prediction status.

The main solver checks the prediction status before routing the question to a calculation module.

If the prediction is uncertain, the solver immediately returns an uncertain response.

This prevents low-confidence ML predictions from proceeding to calculation.

### Important limitation

The current classifier has four financial output classes and does not include a non-financial category.

Therefore, the confidence threshold alone cannot guarantee that an input is a valid financial question.

A non-financial question may still receive a high-confidence prediction for one of the four financial classes.

For example, the previously tested question:

```text
Tell me a joke.
```

was classified as simple interest with 87.84% confidence.

This demonstrates why confidence validation and financial-domain validation are separate concerns.

## 8. Unsupported Category and Operation Handling

The calculation modules verify whether the supplied problem category matches the module.

For example:

- Simple-interest module accepts `simple_interest`.
- Compound-interest module accepts `compound_interest`.
- EMI module accepts `loan_emi`.
- Percentage module accepts `percentage`.

If a different category is supplied, the corresponding module returns an unsupported response.

The percentage module also checks whether the extracted operation belongs to its supported operations.

Currently supported percentage operations include:

1. Percentage of a value.
2. Finding what percentage one value represents of another.
3. Percentage increase.
4. Percentage decrease.
5. Discount calculation.

If the operation is not recognized, the module returns:

```python
{
    "status": "unsupported",
    "problem_type": "percentage",
    "message": "Percentage operation is not supported."
}
```

## 9. Error Handling in the Main Solver

File:

`solver/financial_solver.py`

The main solver coordinates error handling across the system.

Its processing sequence is:

1. Attempt rule-based problem identification.
2. Use ML classification when rule-based identification returns unknown.
3. Check the ML prediction status.
4. Stop processing if the ML prediction is uncertain.
5. Route accepted categories to the appropriate calculation module.
6. Return unsupported when no calculation category matches.
7. Preserve the status returned by the calculation module.
8. Add classification-source information to the result.

The main solver does not independently repeat all numerical validation checks.

Instead, it delegates missing-information and numerical validation to the selected calculation module.

This separation keeps the main solver responsible for coordination while individual modules manage their own calculation requirements.

## 10. Structured Error Response Design

The calculation modules return Python dictionaries.

This makes it possible for the system to communicate both successful results and processing failures in a structured format.

Common response fields include:

- `status`
- `problem_type`
- `message`
- `missing_fields`

Some responses also include:

- `classification_source`
- `confidence`

The fields vary depending on the response status and calculation module.

For example, a successful EMI response contains financial output fields, while an incomplete response contains information about missing values.

This structured design can later be used by an application interface or API to display meaningful results and error messages.

## 11. Error Handling Flow

The following flow describes how errors are handled in the integrated solver.

```text
Financial Question
        |
        v
Rule-Based Identification
        |
        v
Category Identified?
        |
     No | Yes
        |
        v
ML Classification
        |
        v
Confidence Check
        |
        v
Uncertain?
   |         |
  Yes        No
   |         |
   v         v
Return     Calculation
Uncertain  Module
             |
             v
      Category Supported?
             |
          No | Yes
             |
             v
      Extract Required Data
             |
             v
       Required Data Present?
          |          |
         No          Yes
          |          |
          v          v
      Incomplete   Numerical
                   Validation
                       |
                       v
                   Values Valid?
                    |       |
                   No       Yes
                    |       |
                    v       v
                  Invalid  Calculate
                              |
                              v
                           Success
```

Note: This diagram represents the overall error-handling concept. The exact validation conditions depend on the selected calculation module. Numerical validation is not explicitly implemented for every module.

## 12. Observed Error-Handling Examples

The following examples are based on actual project execution or implemented source-code conditions.

### 12.1 Missing Simple Interest Information

Example:

```text
Calculate simple interest on Rs. 50000 for 2 years.
```

Expected handling:

- Principal is available.
- Time is available.
- Interest rate is missing.

Response:

`incomplete`

Missing field:

`rate`

### 12.2 Missing Compound Interest Information

Example:

```text
Calculate compound interest on Rs. 50000 at 8%.
```

Expected handling:

- Principal is available.
- Interest rate is available.
- Time is missing.

Response:

`incomplete`

Missing field:

`time`

### 12.3 Invalid Loan Principal

Example:

```text
Calculate EMI for a loan of Rs. 0 at 10 percent for 5 years.
```

Implemented validation:

`principal <= 0`

Response:

`invalid`

Message:

`Loan principal must be greater than zero.`

### 12.4 Invalid Loan Interest Rate

Example:

```text
Calculate EMI for a loan of Rs. 120000 at -5 percent for 2 years.
```

Implemented validation:

`annual_rate < 0`

Response:

`invalid`

Message:

`Annual interest rate cannot be negative.`

### 12.5 Invalid Loan Duration

Example:

```text
Calculate EMI for a loan of Rs. 120000 at 10 percent for 0 years.
```

Implemented validation:

`time_in_months <= 0`

Response:

`invalid`

Message:

`Loan duration must be greater than zero.`

### 12.6 Invalid Discount Percentage

Example:

```text
Calculate 120 percent discount on Rs. 5000.
```

Implemented validation:

Discount percentage must be between 0 and 100.

Response:

`invalid`

Message:

`Discount percentage must be between 0 and 100.`

### 12.7 Uncertain ML Prediction

If the ML classifier returns a confidence below 0.60, the main solver returns:

`uncertain`

No calculation module is called.

## 13. Current Limitations

The source-code review identified the following limitations.

### 13.1 Inconsistent Numerical Validation

Simple-interest and compound-interest modules do not currently implement explicit numerical checks comparable to the EMI and percentage modules.

### 13.2 Limited Non-Financial Input Detection

The classifier does not have a separate non-financial output category.

Consequently, unrelated questions can be assigned to one of the supported financial categories.

### 13.3 Inconsistent Missing-Field Reporting

Some incomplete percentage responses contain only a message and do not provide a `missing_fields` list.

For example, the tested alternative discount question returned:

```text
Status: incomplete
Message: Missing discount percentage or original price.
Missing fields: []
```

This makes the response less informative than the missing-field responses generated by the simple-interest, compound-interest, and EMI modules.

### 13.4 Extraction Limitations

If the numerical extractor cannot recognize a value because of an unsupported sentence structure, the calculation module may treat that information as missing.

### 13.5 No General Exception Handling Layer

The inspected solver and calculation modules use structured return dictionaries for expected validation conditions.

However, a general exception-handling layer for unexpected runtime errors is not implemented in the reviewed processing flow.

### 13.6 No Universal Numerical Validation

The current implementation does not apply one common validation framework to every financial category.

Validation rules are defined within the individual calculation modules.

## 14. Future Improvements

The following improvements have been identified for future development.

1. Add explicit numerical validation to simple-interest and compound-interest modules.
2. Improve non-financial question detection.
3. Introduce consistent missing-field reporting across all calculation modules.
4. Expand extraction patterns to support more natural sentence structures.
5. Introduce a common validation utility where appropriate.
6. Add controlled exception handling for unexpected runtime failures.
7. Develop automated tests for invalid, incomplete, unsupported, and uncertain inputs.
8. Improve user-facing error messages.
9. Evaluate whether the ML confidence threshold is appropriate using a broader validation dataset.

These are proposed improvements and should not be considered completed features.

## 15. Conclusion

The FinSolve AI text-based solver implements multiple error-handling mechanisms across its classification, extraction, and calculation components.

The system currently distinguishes between successful calculations, incomplete information, invalid numerical values, unsupported operations, and uncertain ML predictions.

The EMI and percentage modules contain explicit numerical validation rules, while the simple-interest and compound-interest modules currently focus on checking whether required information is available.

The testing and source-code review also revealed limitations in non-financial input detection, extraction flexibility, and consistency of error reporting.

Documenting these behaviours provides a clear understanding of the current implementation and establishes a foundation for improving the reliability and robustness of FinSolve AI.