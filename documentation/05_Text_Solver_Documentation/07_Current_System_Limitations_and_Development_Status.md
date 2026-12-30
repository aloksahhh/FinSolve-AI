# Current System Limitations and Development Status

## 1. Introduction

FinSolve AI is currently developed as a Python-based financial word problem solver. The system combines rule-based problem identification, numerical information extraction, a custom machine learning classifier, and mathematical calculation modules.

The purpose of this document is to record the current implementation status, identify limitations in the existing system, and distinguish completed functionality from improvements that remain pending.

This document describes the current text-based solver implementation rather than presenting future features as completed work.

## 2. Current System Architecture

The current system follows this general processing sequence:

1. Receives a financial question in text format.
2. Attempts to identify the financial problem using rule-based keyword matching.
3. Uses the trained ML classifier when rule-based identification returns unknown.
4. Extracts the required numerical information.
5. Routes the question to the appropriate calculation module.
6. Validates the extracted information.
7. Performs the mathematical calculation.
8. Returns a structured result containing the calculation status and relevant values.

The four currently supported problem categories are:

- Simple Interest
- Compound Interest
- Loan EMI
- Percentage

## 3. Rule-Based Problem Identification Limitations

The current problem identification mechanism uses predefined keywords and phrase patterns.

For example, the system checks for compound interest, simple interest, EMI-related terms, and percentage-related terms.

### Identified limitations

1. The system depends on predefined keywords.
2. Questions expressed using unfamiliar synonyms may not be identified correctly.
3. Different financial problems can sometimes use similar terminology.
4. The system does not understand the complete semantic meaning of a question.
5. The identification mechanism is not designed to recognize every possible financial problem category.

The rule-based approach works for supported wording patterns but requires additional improvements to handle more natural variations in user questions.

## 4. Numerical Extraction Limitations

The numerical extraction module uses regular expressions to identify numerical values and their surrounding financial context.

It currently supports extraction of:

- Principal amount
- Interest rate
- Duration
- Loan amount
- Loan repayment duration
- Percentage values
- Original price
- Discount percentage
- Values used in percentage increase and decrease calculations

### Identified limitations

1. Extraction depends on predefined regular-expression patterns.
2. Unusual sentence structures may prevent correct extraction.
3. The system may not correctly interpret every possible arrangement of financial values.
4. Some extraction operations use the first two extracted numerical values, which can become unreliable when a question contains additional numbers.
5. Loan EMI extraction supports years and months but does not currently implement duration conversion for days.
6. Percentage discount extraction supports specific sentence arrangements rather than every possible way of describing a discount.
7. The numerical extractor does not provide a general semantic understanding of the relationship between every number and its financial meaning.

These limitations mean that successful numerical recognition depends partly on how the question is written.

## 5. Machine Learning Classifier Limitations

The current ML component uses a custom-trained financial text classifier.

The classifier predicts one of four categories:

- Simple Interest
- Compound Interest
- Loan EMI
- Percentage

The prediction module applies Softmax to the model output and selects the category with the highest probability.

A confidence threshold of 60% is currently used:

- Below 60%: uncertain
- At least 60%: accepted

### Identified limitations

1. The classifier supports only four financial categories.
2. It does not contain a separate non-financial or unknown output class.
3. Softmax always selects one of the four available categories.
4. An unrelated question can therefore receive a financial category prediction.
5. A confidence score above 60% does not guarantee that the predicted category is correct.
6. The model's performance depends on the quality, size, and diversity of its training dataset.
7. The current dataset contains fewer percentage examples than examples from some other categories.
8. More diverse questions are required to improve the classifier's ability to handle different writing styles.

The ML classifier is currently used as a fallback when rule-based identification cannot determine the problem type.

It is not yet a complete solution for recognizing arbitrary financial and non-financial questions.

## 6. Calculation Module Limitations

The system currently contains four independent calculation modules.

### 6.1 Simple Interest

The simple interest module calculates:

- Simple interest
- Total amount

It checks whether principal, interest rate, and duration are available.

**Current limitations:**

- Explicit numerical validation for negative principal is not implemented.
- Negative interest rates are not explicitly rejected.
- Zero or negative duration is not explicitly rejected.

### 6.2 Compound Interest

The compound interest module calculates:

- Compound interest
- Total amount

It uses the compound interest formula:

A = P(1 + R/100)^T

**Current limitations:**

- The implementation assumes annual compounding.
- Monthly, quarterly, and other compounding frequencies are not supported.
- Explicit numerical validation for negative principal, negative rates, and invalid duration is not implemented.
- It uses the shared numerical extraction function currently used by the simple interest module.

### 6.3 Loan EMI

The EMI module calculates:

- Monthly EMI
- Total repayment
- Total interest

It supports zero-interest loans through a separate calculation condition.

**Current limitations:**

- Extraction depends on supported loan-related sentence patterns.
- The current extractor does not support every possible duration expression.
- More comprehensive validation and testing with varied loan questions are required.

The module already checks that the principal and duration are positive and that the annual interest rate is not negative.

### 6.4 Percentage

The percentage module currently supports:

- Finding a percentage of a number.
- Finding what percentage one number represents of another.
- Calculating percentage increase.
- Calculating percentage decrease.
- Calculating discounts and selling prices.

**Current limitations:**

- Extraction depends on predefined sentence patterns.
- Additional numerical values in a question may affect operations that use the first two extracted numbers.
- Some incomplete responses do not provide a structured list of missing fields.
- More varied sentence structures and edge cases require testing.

## 7. Input Validation and Error Handling Limitations

The current modules implement several validation conditions.

Examples include:

- Missing principal, rate, or duration.
- Missing percentage information.
- Zero base value in percentage calculations.
- Invalid discount percentage.
- Invalid original price.
- Invalid loan principal.
- Negative annual loan interest rate.
- Invalid loan duration.

The system uses different result statuses, including:

- `success`
- `incomplete`
- `invalid`
- `unsupported`
- `uncertain`

### Identified limitations

1. Validation is implemented separately inside the calculation modules rather than through one centralized validation layer.
2. Not all modules validate the same types of numerical conditions.
3. Some incomplete responses do not include a `missing_fields` list.
4. The main solver does not itself perform comprehensive input validation before classification.
5. More testing is required for empty inputs, unexpected input types, and unusual numerical values.
6. A consistent response structure across all calculation modules would improve integration with a future application interface.

## 8. Current System Integration Limitations

The main financial solver connects the rule-based identification system, ML classifier, and four calculation modules.

The solver currently:

1. Attempts rule-based problem identification.
2. Calls the ML classifier when rule-based identification returns unknown.
3. Rejects low-confidence ML predictions by returning an uncertain status.
4. Routes accepted categories to their corresponding calculation modules.
5. Adds classification information to the calculation result.

### Identified limitations

- The ML classifier cannot independently establish whether every input is a financial question.
- Incorrect category identification can lead to routing a question to an unsuitable calculation module.
- The overall system depends on successful numerical extraction.
- The current implementation is a Python-based solver prototype, not yet a complete independent web application.
- The current system does not provide a graphical user interface through this solver implementation.

## 9. Current Development Status

The following table summarizes the implementation status.

| Component | Current status |
|---|---|
| Financial dataset creation | Implemented |
| Dataset preprocessing | Implemented |
| Dataset validation | Implemented |
| Dataset analysis | Implemented |
| Custom MLP classifier | Implemented and tested |
| LSTM classifier experiment | Implemented and tested |
| Model prediction module | Implemented |
| Rule-based problem identification | Implemented |
| Numerical extraction | Implemented |
| Simple Interest calculation | Implemented |
| Compound Interest calculation | Implemented |
| Loan EMI calculation | Implemented |
| Percentage calculation | Implemented |
| Main financial solver integration | Implemented |
| End-to-end text-based testing | Performed |
| Comprehensive input validation | Partially implemented |
| General non-financial question detection | Not implemented |
| Graphical user interface | Not implemented in the current solver |
| Complete web application | Not implemented |
| OCR and document-based input | Not implemented in the current solver |

## 10. Summary

The current FinSolve AI prototype successfully combines rule-based identification, machine learning classification, numerical extraction, and mathematical calculation modules into one text-based financial problem-solving workflow.

It supports four major financial problem categories and returns structured calculation results.

However, the system still has limitations in natural-language understanding, numerical extraction, non-financial question detection, input validation, and handling different financial question formats.

The current implementation provides a working foundation for further development. Future improvements should focus on making the system more reliable, flexible, and capable of handling a wider range of financial word problems.

This document records the actual development status and limitations of the current text-based solver.