# Numerical Extraction and Financial Problem Identification

## 1. Introduction

Numerical extraction and financial problem identification are important components of the FinSolve AI text-based financial problem-solving system.

When a user submits a financial word problem, the system must determine the type of financial problem and identify the numerical values required for calculation.

For example:

"Calculate simple interest on 80,000 at 7 percent for 4 years."

The extraction module identifies:

- Problem type: Simple Interest
- Principal: 80,000
- Interest rate: 7%
- Duration: 4 years

These extracted values are passed to the appropriate calculation module.

The implementation is available in:

`ai-model/extraction/numerical_extractor.py`

## 2. Objectives

The numerical extraction module was developed to:

1. Identify financial problem categories using text-based rules.
2. Extract numerical values from financial questions.
3. Convert comma-separated numbers into numeric values.
4. Identify principal amounts, interest rates, and durations.
5. Convert time units into the formats required by calculation modules.
6. Extract information required for percentage and discount calculations.
7. Return structured dictionaries that can be used by other modules.

## 3. Number Extraction Using Regular Expressions

The module uses Python's `re` library to identify numerical values in text.

The regular expression used is:

```python
NUMBER_PATTERN = r"-?\d+(?:,\d{2,3})*(?:\.\d+)?"
```

This pattern supports:

- Positive integers: `50000`
- Comma-separated numbers: `50,000`
- Indian comma-separated numbers: `1,00,000`
- Decimal numbers: `6.5`
- Negative numbers: `-500`

### 3.1 Understanding the Pattern

| Pattern component | Purpose |
|---|---|
| `-?` | Allows an optional negative sign |
| `\d+` | Matches one or more digits |
| `(?:,\d{2,3})*` | Matches optional comma-separated groups containing two or three digits |
| `(?:\.\d+)?` | Matches an optional decimal portion |

The pattern allows the extractor to recognize different numerical formats commonly found in financial questions.

## 4. Converting Extracted Numbers

The function `convert_to_number()` converts a numerical string into a Python floating-point value.

Implementation:

```python
def convert_to_number(value):
    """Convert a comma-separated number string into a float."""
    return float(value.replace(",", ""))
```

The function removes commas before converting the value.

| Input | Converted value |
|---|---:|
| `"50000"` | 50000.0 |
| `"50,000"` | 50000.0 |
| `"1,00,000"` | 100000.0 |
| `"6.5"` | 6.5 |

This conversion ensures that financial values can be used in mathematical calculations.

## 5. Identifying Financial Problem Types

The function `identify_financial_problem()` identifies the category of a financial question using keyword-based rules.

It first converts the question to lowercase so that keyword matching is not affected by capitalization.

The function currently identifies four categories.

### 5.1 Compound Interest

The system checks for:

- `compound interest`
- `compounded`

If either condition is found, the function returns:

`compound_interest`

Compound interest is checked before simple interest to prioritize the more specific phrase.

### 5.2 Simple Interest

The system checks for:

- `simple interest`

If the phrase is present, it returns:

`simple_interest`

### 5.3 Loan EMI

The system checks for:

- `emi`
- `monthly installment`
- `monthly payment`
- `loan repayment`

If any of these terms are found, it returns:

`loan_emi`

### 5.4 Percentage

The system checks for:

- `percentage`
- `percent of`
- `what percent`
- `discount`

If any of these terms are found, it returns:

`percentage`

### 5.5 Unknown Problem Type

If none of the supported keywords are found, the function returns:

`unknown`

This allows the main solver to consider another classification method when rule-based identification cannot recognize the question.

## 6. Extracting All Numerical Values

The function `extract_numbers()` uses `re.findall()` with `NUMBER_PATTERN` to find all numerical values in a question.

Each matched value is converted into a floating-point number using `convert_to_number()`.

Example:

Input:

"Calculate simple interest on 80,000 at 7 percent for 4 years."

Output:

```python
[80000.0, 7.0, 4.0]
```

This function provides a general numerical extraction mechanism used by other extraction functions.

## 7. Simple Interest Data Extraction

The function `extract_simple_interest_data()` extracts the information required for simple interest calculations.

It identifies three main values:

- Principal
- Interest rate
- Duration

### 7.1 Principal Extraction

The principal extraction pattern searches for a number following terms such as:

- `on`
- `principal`
- `principal amount`
- `principal amount of`

It also supports optional currency indicators such as `Rs.`, `INR`, and `₹`.

### 7.2 Interest Rate Extraction

The interest rate pattern identifies a number followed by:

- `%`
- `percent`
- `per cent`

Example: `7 percent`

Extracted rate: `7.0`

### 7.3 Duration Extraction

The duration pattern supports:

- Years
- Yrs
- Months
- Days

The original duration and its unit are retained.

### 7.4 Converting Duration into Years

The simple interest calculation module requires time in years.

Therefore, the extractor converts the duration as follows:

| Original duration | Converted duration |
|---|---:|
| 4 years | 4 years |
| 6 months | 0.5 years |
| 90 days | Approximately 0.2466 years |

The conversion formulas are:

\[
\text{Years} = \text{Original Years}
\]

\[
\text{Years} = \frac{\text{Months}}{12}
\]

\[
\text{Years} = \frac{\text{Days}}{365}
\]

### 7.5 Structured Output

The function returns a dictionary containing:

```python
{
    "principal": principal,
    "rate": rate,
    "time": time_in_years,
    "original_time": original_time,
    "time_unit": time_unit
}
```

The `time` field contains the converted duration in years. The `original_time` and `time_unit` fields preserve the duration as it appeared in the question.

## 8. Loan EMI Data Extraction

The function `extract_loan_emi_data()` extracts the information required for loan EMI calculations.

It identifies:

- Loan principal
- Annual interest rate
- Loan duration

### 8.1 Loan Principal Extraction

The extractor searches for a numerical value following phrases such as:

- `loan`
- `loan amount`
- `loan amount of`
- `borrow`
- `borrowed`
- `borrowed an amount of`

Optional currency indicators are also supported.

### 8.2 Annual Interest Rate Extraction

The interest rate is identified using the same percentage pattern used for simple interest.

The extracted value represents the annual interest rate.

### 8.3 Loan Duration Extraction

The function supports durations expressed in:

- Years
- Yrs
- Months

### 8.4 Converting Duration into Months

Loan EMI calculations require the repayment duration in months.

The extractor converts the duration using:

\[
\text{Months} = \text{Years} \times 12
\]

If the duration is already expressed in months, the original value is retained.

### 8.5 Structured Output

The function returns:

```python
{
    "principal": principal,
    "annual_rate": rate,
    "time_in_months": time_in_months,
    "original_time": original_time,
    "time_unit": time_unit
}
```

This structured information is used by the loan EMI calculation module.

## 9. Percentage and Discount Data Extraction

The function `extract_percentage_data()` identifies the percentage operation and extracts the values required for the calculation.

The currently implemented operations are:

1. Percentage of a number
2. Finding what percentage one number is of another
3. Percentage increase
4. Percentage decrease
5. Discount calculation

### 9.1 Percentage of a Number

Example:

"Find 20 percent of 500."

Extracted information:

```python
{
    "operation": "percentage_of",
    "percentage": 20.0,
    "base_value": 500.0
}
```

### 9.2 Finding What Percentage One Number Is of Another

Example:

"What percentage is 50 of 200?"

The function extracts the first number as the value and the second as the base value.

Output:

```python
{
    "operation": "find_percentage",
    "value": 50.0,
    "base_value": 200.0
}
```

### 9.3 Percentage Increase

Example:

"Calculate the percentage increase from 100 to 150."

The function extracts:

- Original value: 100
- New value: 150

Output:

```python
{
    "operation": "percentage_increase",
    "original_value": 100.0,
    "new_value": 150.0
}
```

### 9.4 Percentage Decrease

Example:

"Calculate the percentage decrease from 200 to 150."

The function extracts:

- Original value: 200
- New value: 150

Output:

```python
{
    "operation": "percentage_decrease",
    "original_value": 200.0,
    "new_value": 150.0
}
```

### 9.5 Discount Extraction

The implementation supports two discount question formats.

**Format 1:**

"Calculate 20 percent discount on Rs. 5000."

**Format 2:**

"Find the discount of 15 percent on 2000."

The function returns:

```python
{
    "operation": "discount",
    "discount_percentage": 20.0,
    "original_price": 5000.0
}
```

The discount calculation module uses these values to calculate the discount amount and selling price.

If the expected discount pattern is not found, the function returns the discount operation with missing numerical values represented by `None`.

## 10. Structured Data and Module Integration

The extraction functions return dictionaries instead of individual values.

This design makes the extracted information easier to pass between modules.

For example, the simple interest extractor returns principal, rate, and time in a structured format.

The calculation module can then access these values using dictionary keys.

The overall text-based processing sequence is:

```text
User Financial Question
          |
          v
Problem Type Identification
          |
          v
Numerical Data Extraction
          |
          v
Structured Financial Information
          |
          v
Relevant Calculation Module
```

The numerical extractor is therefore an important part of the text-based solver pipeline.

## 11. Implementation Technologies

| Technology | Purpose |
|---|---|
| Python | Implementation language |
| `re` module | Regular expression-based text matching |
| Dictionaries | Storing extracted financial information |
| Floating-point values | Representing numerical inputs |

The extraction module uses Python's built-in regular expression library and does not require a separately trained machine learning model.

## 12. Current Limitations

The current implementation uses predefined patterns and keyword-based rules. It does not understand every possible way a user can express a financial problem.

The following limitations have been identified:

1. **Limited wording patterns:** A question using an unsupported sentence structure may not produce the expected extracted values.
2. **Principal extraction constraints:** Simple interest and EMI extraction depend on specific surrounding keywords and patterns.
3. **Percentage extraction constraints:** The extractor expects particular arrangements of numbers and percentage-related words.
4. **Compound interest extraction:** The current file identifies compound interest as a problem category, but does not contain a dedicated `extract_compound_interest_data()` function.
5. **Unknown input handling:** The rule-based identifier returns `unknown` when it cannot match the supported keywords. Further classification is handled by the main solver.
6. **No complete natural-language understanding:** The module uses regular expressions and keyword matching rather than understanding the meaning of arbitrary sentences.

These limitations indicate areas where the extraction system can be improved in later development.

## 13. Conclusion

The numerical extraction and problem identification module provides the initial text-processing functionality of FinSolve AI.

It identifies supported financial problem categories, extracts numerical values, converts comma-separated numbers, and prepares structured information for the calculation modules.

The implementation currently supports simple interest, compound interest identification, loan EMI, percentage calculations, and discount-related extraction.

This module connects the user's natural-language financial question with the mathematical calculation components of the FinSolve AI system.