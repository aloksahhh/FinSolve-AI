# FinSolve AI — End-to-End Testing and Results

## 1. Introduction

This document describes the end-to-end testing performed on the text-based FinSolve AI system.

The purpose of this testing was to verify whether the integrated system could accept financial word problems, identify their categories, extract numerical information, select the appropriate calculation module, and return structured results.

Testing was performed using the integrated Python solver:

`solver/financial_solver.py`

The tests covered all four currently supported financial problem categories:

1. Simple Interest
2. Compound Interest
3. Loan EMI
4. Percentage Calculations

The testing also examined ML-based classification fallback, incomplete questions, and non-financial input.

## 2. Testing Objectives

The main objectives were:

- Verify that the integrated financial solver executes successfully.
- Test rule-based financial problem identification.
- Test ML-based classification when rule-based identification returns unknown.
- Verify numerical extraction for different financial problem categories.
- Verify routing to the correct calculation module.
- Check the accuracy of calculated financial results against expected mathematical values.
- Examine how the system handles incomplete questions.
- Identify limitations and areas requiring further improvement.

## 3. Testing Environment

The tests were performed using the following development environment.

| Component | Configuration |
|---|---|
| Operating System | macOS |
| Hardware | MacBook Air, Apple Silicon |
| Programming Language | Python 3.11.18 |
| Machine Learning Framework | PyTorch 2.15.0 |
| Development Environment | Visual Studio Code and Terminal |
| Python Environment | Virtual Environment |
| Project | FinSolve AI |

The solver was executed from the `ai-model` directory using:

```bash
python -m solver.financial_solver
```

## 4. Integrated System Under Testing

The end-to-end testing involved the following components.

### 4.1 Numerical Extraction and Identification

File:

`extraction/numerical_extractor.py`

Responsibilities:

- Identify financial problem categories using predefined keywords.
- Extract numerical values from financial questions.
- Identify principal, interest rate, duration, loan amount, percentage, and other required values.
- Convert extracted values into numerical representations.
- Convert time units where required.

### 4.2 Machine Learning Classifier

File:

`model/predict.py`

Responsibilities:

- Classify questions when rule-based identification returns unknown.
- Predict one of the four supported financial categories.
- Calculate a prediction confidence score.
- Mark predictions as accepted or uncertain.

The current confidence threshold is 0.60.

### 4.3 Financial Calculation Modules

The system uses four independent calculation modules:

| Module | File |
|---|---|
| Simple Interest | `calculation/simple_interest.py` |
| Compound Interest | `calculation/compound_interest.py` |
| Loan EMI | `calculation/loan_emi.py` |
| Percentage | `calculation/percentage.py` |

### 4.4 Main Solver

File:

`solver/financial_solver.py`

The main solver integrates classification, extraction, and calculation modules.

It determines the classification source, selects the appropriate calculation function, and returns a structured result.

## 5. Testing Methodology

The integrated solver was executed with nine sample questions.

Each question was processed through the following stages:

1. Input question received by the solver.
2. Rule-based problem identification attempted.
3. ML classification used when rule-based identification returned unknown.
4. Classification result passed to the relevant calculation module.
5. Numerical information extracted from the question.
6. Required information checked.
7. Calculation performed when sufficient information was available.
8. Structured result returned.

The testing examined both successful and unsuccessful processing scenarios.

## 6. Detailed Test Cases and Results

### Test Case 1: Simple Interest Calculation

**Input Question:**

```text
Calculate simple interest on Rs. 80000 at 7 percent for 4 years.
```

**Expected Behaviour:**

- Identify simple interest.
- Extract principal, rate, and time.
- Calculate simple interest and total amount.

**Actual Output:**

```text
Status: success
Problem Type: simple_interest
Classification Source: rule_based

principal: 80000.0
rate: 7.0
time: 4.0
simple_interest: 22400.0
total_amount: 102400.0
```

**Mathematical Verification:**

Simple interest formula:

SI = (P × R × T) / 100

SI = (80000 × 7 × 4) / 100

SI = 22400

Total Amount = 80000 + 22400 = 102400

**Result:** PASS

The system correctly identified the category, extracted the numerical information, and calculated the result.

### Test Case 2: Compound Interest Calculation

**Input Question:**

```text
Calculate compound interest on Rs. 50000 at 8 percent for 2 years.
```

**Expected Behaviour:**

- Identify compound interest.
- Extract principal, rate, and duration.
- Calculate compound interest and total amount.

**Actual Output:**

```text
Status: success
Problem Type: compound_interest
Classification Source: rule_based

principal: 50000.0
rate: 8.0
time: 2.0
compound_interest: 8320.0
total_amount: 58320.0
```

**Mathematical Verification:**

For annual compounding:

A = P × (1 + R/100)^T

A = 50000 × (1 + 8/100)^2

A = 58320

Compound Interest = 58320 - 50000 = 8320

**Result:** PASS

The system correctly identified compound interest and returned the expected result.

### Test Case 3: Loan EMI Calculation

**Input Question:**

```text
Calculate EMI for a loan of Rs. 500000 at 10 percent for 5 years.
```

**Expected Behaviour:**

- Identify loan EMI.
- Extract loan amount, annual interest rate, and duration.
- Convert years into months.
- Calculate monthly EMI, total payment, and total interest.

**Actual Output:**

```text
Status: success
Problem Type: loan_emi
Classification Source: rule_based

principal: 500000.0
annual_rate: 10.0
monthly_rate: 0.008333333333333333
time_in_months: 60.0
emi: 10623.52
total_payment: 637411.34
total_interest: 137411.34
```

**Mathematical Verification:**

Monthly interest rate:

r = 10 / (12 × 100)

r = 0.0083333333

Loan duration:

N = 5 × 12 = 60 months

EMI formula:

EMI = P × r × (1+r)^N / ((1+r)^N - 1)

The calculated monthly EMI is approximately Rs. 10,623.52.

Total Payment = EMI × 60

Total Payment = Rs. 637,411.34

Total Interest = Total Payment - Principal

Total Interest = Rs. 137,411.34

**Result:** PASS

The system correctly converted the loan duration into months and calculated the EMI.

### Test Case 4: Percentage of a Value

**Input Question:**

```text
Find 20 percent of 500.
```

**Expected Behaviour:**

- Identify a percentage calculation.
- Extract the percentage and base value.
- Calculate the requested percentage.

**Actual Output:**

```text
Status: success
Problem Type: percentage
Classification Source: rule_based

operation: percentage_of
percentage: 20.0
base_value: 500.0
result: 100.0
```

**Mathematical Verification:**

Result = (20 / 100) × 500

Result = 100

**Result:** PASS

The system correctly calculated 20 percent of 500.

### Test Case 5: Percentage Discount Calculation

**Input Question:**

```text
Calculate 20 percent discount on Rs. 5000.
```

**Expected Behaviour:**

- Identify a percentage discount problem.
- Extract the discount percentage and original price.
- Calculate discount amount and selling price.

**Actual Output:**

```text
Status: success
Problem Type: percentage
Classification Source: rule_based

original_price: 5000.0
discount_percentage: 20.0
discount_amount: 1000.0
selling_price: 4000.0
operation: discount
```

**Mathematical Verification:**

Discount Amount = (20 / 100) × 5000

Discount Amount = Rs. 1000

Selling Price = 5000 - 1000

Selling Price = Rs. 4000

**Result:** PASS

The system correctly calculated the discount amount and final selling price.

### Test Case 6: ML-Based Simple Interest Classification

**Input Question:**

```text
How much interest will I earn on 80000 at 7 percent for 4 years?
```

**Expected Behaviour:**

The question does not contain the exact rule-based keyword `simple interest`.

Therefore, the rule-based identification should return unknown, and the ML classifier should be used.

**Actual Output:**

```text
Status: success
Problem Type: simple_interest
Classification Source: ml_model
ML Confidence: 72.90%

principal: 80000.0
rate: 7.0
time: 4.0
simple_interest: 22400.0
total_amount: 102400.0
```

**Result:** PASS

The ML classifier successfully identified the question as a simple-interest problem with 72.90% confidence.

The system then routed the question to the simple-interest calculation module and produced the expected result.

This test demonstrates the integration between the trained classifier and the rule-based calculation system.

### Test Case 7: Alternative Loan EMI Wording

**Input Question:**

```text
Find the monthly installment for a loan of 500000 over 5 years at 10 percent interest.
```

**Expected Behaviour:**

- Identify the loan EMI category.
- Extract the loan amount, annual interest rate, and duration.
- Calculate the monthly installment.

**Actual Output:**

```text
Status: success
Problem Type: loan_emi
Classification Source: rule_based

principal: 500000.0
annual_rate: 10.0
monthly_rate: 0.008333333333333333
time_in_months: 60.0
emi: 10623.52
total_payment: 637411.34
total_interest: 137411.34
```

**Result:** PASS

The system correctly identified the phrase `monthly installment` using its predefined rules.

Although this question was included in the ML-labelled section of the test list, its actual execution used rule-based identification.

This demonstrates that classification behaviour is determined by the implemented rules, not by the comment describing the test question.

### Test Case 8: Alternative Discount Wording

**Input Question:**

```text
A product costs 2000 and receives a discount of 15 percent. Find its selling price.
```

**Expected Behaviour:**

The system should:

- Identify a percentage discount problem.
- Extract the original price of Rs. 2000.
- Extract the discount percentage of 15%.
- Calculate the discount amount and selling price.

**Actual Output:**

```text
Status: incomplete
Problem Type: percentage
Classification Source: rule_based
Message: Missing discount percentage or original price.
Missing fields: []
```

**Result:** FAIL — Extraction limitation

The rule-based identification successfully recognized the percentage category.

However, the percentage extraction patterns did not recognize this particular sentence structure.

The implemented discount extraction patterns support specific arrangements of discount percentage and price. The wording in this question does not match those patterns.

As a result, the calculation module could not obtain the required values.

**Observation:**

The problem is not with the discount formula. It is a limitation in the current numerical extraction patterns.

The empty `missing_fields` list also indicates an area where incomplete-result reporting could be improved.

### Test Case 9: Non-Financial Question

**Input Question:**

```text
Tell me a joke.
```

**Expected Behaviour:**

The system should recognize that the question is not a supported financial problem and avoid attempting a financial calculation.

**Actual Output:**

```text
Status: incomplete
Problem Type: simple_interest
Classification Source: ml_model
ML Confidence: 87.84%
Message: Missing required information: principal, rate, time
Missing fields: ['principal', 'rate', 'time']
```

**Result:** FAIL — Classification limitation

The rule-based identification returned unknown.

The ML classifier then predicted simple interest with 87.84% confidence.

The current classifier has only four output categories:

- simple_interest
- compound_interest
- loan_emi
- percentage

It does not contain a separate non-financial or unknown class.

Consequently, it selects one of the four financial categories even when the input is unrelated to financial calculations.

The calculation module subsequently reports missing numerical information.

**Observation:**

A high classification confidence does not necessarily mean that an input is a valid financial question.

This limitation should be considered in future classifier improvements.

## 7. Summary of Test Results

The following table summarizes the nine executed test cases.

| Test Case | Problem Type | Classification Source | Status |
|---|---|---|---|
| 1 | Simple Interest | Rule-based | PASS |
| 2 | Compound Interest | Rule-based | PASS |
| 3 | Loan EMI | Rule-based | PASS |
| 4 | Percentage | Rule-based | PASS |
| 5 | Percentage Discount | Rule-based | PASS |
| 6 | Simple Interest | ML Model | PASS |
| 7 | Loan EMI | Rule-based | PASS |
| 8 | Percentage Discount | Rule-based | FAIL |
| 9 | Non-financial Input | ML Model | FAIL |

### Overall Test Summary

| Metric | Result |
|---|---:|
| Total test cases | 9 |
| Successful test cases | 7 |
| Failed