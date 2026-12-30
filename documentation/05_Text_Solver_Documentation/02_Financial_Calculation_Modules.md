# Financial Calculation Modules — FinSolve AI

## 1. Introduction

The Financial Calculation Modules form the calculation layer of the FinSolve AI project.

After a financial question has been identified and the required numerical information has been extracted, the appropriate calculation module processes the extracted values and generates the mathematical result.

The current text-based implementation supports four financial problem categories:

1. Simple Interest
2. Compound Interest
3. Loan Equated Monthly Installment (EMI)
4. Percentage Calculations

Each category has its own Python module inside the `calculation` directory.

These modules are responsible for:
- Receiving a financial question.
- Identifying or accepting the problem category.
- Extracting the required numerical information.
- Checking whether the necessary information is available.
- Validating selected numerical values.
- Performing the mathematical calculation.
- Returning the result in a structured Python dictionary.

The modules are designed to return different statuses depending on whether a question can be calculated successfully.

## 2. Objectives of the Calculation Modules

The main objectives are:

1. Implement mathematical formulas for common financial problems.
2. Separate calculation logic for different financial categories.
3. Connect numerical extraction with mathematical calculations.
4. Check whether required financial information is available.
5. Handle selected invalid numerical inputs.
6. Return structured calculation results.
7. Make the calculation functionality reusable from the main financial solver.
8. Keep the calculation logic independent of the user interface.

## 3. Project Directory Structure

The calculation modules are stored inside the `ai-model/calculation/` directory.

```text
FinSolve-AI/
│
├── ai-model/
│   │
│   ├── extraction/
│   │   └── numerical_extractor.py
│   │
│   ├── calculation/
│   │   ├── simple_interest.py
│   │   ├── compound_interest.py
│   │   ├── loan_emi.py
│   │   └── percentage.py
│   │
│   ├── model/
│   ├── solver/
│   └── dataset/
│
└── documentation/
```

### 3.1 Purpose of Each Module

| Module | Responsibility |
|---|---|
| `simple_interest.py` | Calculates simple interest and total amount. |
| `compound_interest.py` | Calculates compound interest and final amount. |
| `loan_emi.py` | Calculates monthly loan EMI, total repayment, and total interest. |
| `percentage.py` | Performs percentage-of, percentage comparison, increase, decrease, and discount calculations. |

## 4. Common Processing Structure

The calculation modules follow a similar processing pattern.

### Step 1: Problem Identification

The module first checks whether the supplied problem category matches the calculation it supports.

For example, the simple-interest module accepts the category `simple_interest`.

The modules use the function:

```python
identify_financial_problem(question)
```

If the caller has already identified the problem category, it can pass that category through the `problem_type` argument.

### Step 2: Numerical Information Extraction

The module calls the appropriate extraction function from:

```text
extraction/numerical_extractor.py
```

Examples:

- Simple interest: `extract_simple_interest_data()`
- Compound interest: `extract_simple_interest_data()`
- Loan EMI: `extract_loan_emi_data()`
- Percentage: `extract_percentage_data()`

The extracted information is stored in a Python dictionary.

### Step 3: Required Information Checking

The module checks whether the values required for the calculation are available.

If a required value is missing, the module returns an `incomplete` status.

### Step 4: Numerical Validation

Some modules perform additional checks to prevent calculations with invalid inputs.

For example:
- Loan principal must be greater than zero.
- Loan duration must be greater than zero.
- Discount percentage must be between 0 and 100.
- A percentage calculation cannot use zero as its denominator.

### Step 5: Mathematical Calculation

After the necessary information has been obtained and the applicable validation checks have passed, the calculation function performs the mathematical operation.

### Step 6: Structured Result

The module returns a dictionary containing the calculation status, problem category, input values, and calculated output.

## 5. Simple Interest Calculation Module

**File:** `calculation/simple_interest.py`

### 5.1 Introduction

Simple interest is calculated on the original principal amount throughout the specified duration.

The simple-interest module receives a financial question, extracts the principal, interest rate, and time, and calculates the simple interest and total amount.

### 5.2 Required Input Parameters

The calculation requires three values:

| Parameter | Meaning |
|---|---|
| Principal (P) | Original amount of money. |
| Rate (R) | Annual interest rate in percentage. |
| Time (T) | Duration expressed in years. |

The extraction module converts months into years before returning the time value.

### 5.3 Mathematical Formula

The simple-interest formula is:

\[
SI = \frac{P \times R \times T}{100}
\]

Where:

- SI = Simple Interest
- P = Principal
- R = Rate of Interest
- T = Time in Years

The total amount is calculated using:

\[
A = P + SI
\]

### 5.4 Calculation Function

The module contains:

```python
calculate_simple_interest(principal, rate, time)
```

This function:

1. Receives principal, rate, and time.
2. Calculates simple interest.
3. Adds the interest to the principal.
4. Rounds the calculated monetary outputs to two decimal places.
5. Returns the result in a dictionary.

### 5.5 Question-Solving Function

The main function is:

```python
solve_simple_interest_question(question, problem_type=None)
```

Its processing steps are:

1. Identify the problem category if one was not supplied.
2. Check whether the category is `simple_interest`.
3. Extract principal, rate, and time.
4. Identify any missing required fields.
5. Calculate simple interest if all required fields are available.
6. Return the result with its status and problem category.

### 5.6 Example

**Input question:**

```text
Calculate simple interest on 80000 at 7 percent for 4 years.
```

Extracted values:

- Principal = 80,000
- Rate = 7%
- Time = 4 years

Calculation:

\[
SI = \frac{80000 \times 7 \times 4}{100}
\]

\[
SI = 22400
\]

Total amount:

\[
A = 80000 + 22400
\]

\[
A = 102400
\]

**Expected result:**

```text
Status: success
Problem Type: simple_interest
Principal: 80000.0
Interest Rate: 7.0 %
Duration: 4.0 years
Simple Interest: 22400.0
Total Amount: 102400.0
```

### 5.7 Missing Information Handling

Consider the question:

```text
Calculate simple interest on Rs. 50000 for 2 years.
```

The principal and time are available, but the interest rate is missing.

The module returns:

```text
Status: incomplete
Problem Type: simple_interest
Missing fields: ['rate']
```

The calculation is not performed because all required inputs are not available.

### 5.8 Unsupported Category Handling

If a compound-interest question is sent to the simple-interest module, it returns:

```text
Status: unsupported
```

This prevents the simple-interest calculation function from processing a question belonging to another category.

## 6. Compound Interest Calculation Module

**File:** `calculation/compound_interest.py`

### 6.1 Introduction

Compound interest is calculated on the principal together with the interest accumulated from previous periods.

The compound-interest module extracts the principal, interest rate, and time and calculates the final amount and compound interest.

### 6.2 Required Input Parameters

| Parameter | Meaning |
|---|---|
| Principal (P) | Original investment or borrowed amount. |
| Rate (R) | Annual interest rate in percentage. |
| Time (T) | Duration in years. |

### 6.3 Mathematical Formula

The implementation uses the annual compounding formula:

\[
A = P\left(1+\frac{R}{100}\right)^T
\]

Compound interest is:

\[
CI = A-P
\]

Where:

- A = Final Amount
- P = Principal
- R = Annual Interest Rate
- T = Time in Years
- CI = Compound Interest

The current implementation assumes annual compounding. It does not extract or support a separate compounding frequency such as monthly or quarterly.

### 6.4 Calculation Function

The module contains:

```python
calculate_compound_interest(principal, rate, time)
```

This function:

1. Receives principal, rate, and time.
2. Calculates the final amount using the compound-interest formula.
3. Subtracts the principal from the final amount.
4. Rounds the monetary outputs to two decimal places.
5. Returns the calculated information in a dictionary.

### 6.5 Question-Solving Function

The main function is:

```python
solve_compound_interest_question(question, problem_type=None)
```

Its processing steps are:

1. Identify the financial problem if the category was not supplied.
2. Verify that the category is `compound_interest`.
3. Extract principal, rate, and time.
4. Check for missing information.
5. Calculate compound interest when the required values are available.
6. Add the success status and problem category.
7. Return the structured result.

An important implementation detail is that this module currently reuses:

```python
extract_simple_interest_data(question)
```

This is because the current compound-interest calculation requires the same three numerical inputs as simple interest: principal, rate, and time.

The mathematical calculation itself is different, even though the extraction function is shared.

### 6.6 Example

**Input question:**

```text
Calculate compound interest on Rs. 50000 at 8% for 2 years.
```

Extracted values:

- Principal = 50,000
- Rate = 8%
- Time = 2 years

Calculation:

\[
A = 50000\left(1+\frac{8}{100}\right)^2
\]

\[
A = 50000(1.08)^2
\]

\[
A = 58320
\]

Compound interest:

\[
CI = 58320-50000
\]

\[
CI = 8320
\]

**Expected result:**

```text
Status: success
Problem Type: compound_interest
Principal: 50000.0
Interest Rate: 8.0 %
Duration: 2.0 years
Compound Interest: 8320.0
Total Amount: 58320.0
```

### 6.7 Missing Information Handling

The module checks whether principal, rate, and time are available.

Examples:

| Question | Missing Information |
|---|---|
| Calculate compound interest on Rs. 50000 for 2 years. | Rate |
| Calculate compound interest on Rs. 50000 at 8%. | Time |
| Calculate compound interest at 8% for 2 years. | Principal |

When required information is missing, the module returns the `incomplete` status and a list of missing fields.

### 6.8 Unsupported Category Handling

If the question is not identified as compound interest, the module returns an `unsupported` status.

## 7. Loan EMI Calculation Module

**File:** `calculation/loan_emi.py`

### 7.1 Introduction

Equated Monthly Installment (EMI) is the fixed monthly payment made by a borrower to repay a loan over a specified duration.

The loan EMI module calculates:

1. Monthly EMI
2. Total repayment amount
3. Total interest payable

Unlike the simple-interest and compound-interest modules, this module converts the annual interest rate into a monthly interest rate and represents the loan duration in months.

### 7.2 Required Input Parameters

| Parameter | Meaning |
|---|---|
| Principal (P) | Original loan amount. |
| Annual Rate (R) | Annual interest rate in percentage. |
| Time in Months (N) | Total number of monthly installments. |

### 7.3 Annual-to-Monthly Interest Conversion

The annual percentage interest rate is converted into a monthly decimal interest rate:

\[
r = \frac{R}{12 \times 100}
\]

Where:

- R = Annual interest rate in percentage.
- r = Monthly interest rate in decimal form.

For example, an annual interest rate of 10% becomes:

\[
r = \frac{10}{12 \times 100}
\]

\[
r = 0.0083333
\]

### 7.4 EMI Formula

The EMI formula used in the implementation is:

\[
EMI =
\frac{P \times r \times (1+r)^N}
{(1+r)^N-1}
\]

Where:

- P = Loan Principal
- r = Monthly Interest Rate
- N = Total Number of Monthly Installments

### 7.5 Zero-Interest Special Case

The module handles a loan with zero interest separately.

When the monthly interest rate is zero:

\[
EMI = \frac{P}{N}
\]

This avoids division by zero in the standard EMI formula.

### 7.6 Total Repayment and Total Interest

After calculating the monthly EMI, the module calculates total repayment:

\[
Total\ Payment = EMI \times N
\]

Total interest is:

\[
Total\ Interest = Total\ Payment-P
\]

### 7.7 Calculation Function

The module contains:

```python
calculate_loan_emi(principal, annual_rate, time_in_months)
```

Its responsibilities are:

1. Convert the annual interest rate into a monthly decimal rate.
2. Check whether the monthly rate is zero.
3. Calculate EMI using the appropriate formula.
4. Calculate total repayment.
5. Calculate total interest.
6. Round the monetary outputs to two decimal places.
7. Return the calculated values in a dictionary.

### 7.8 Question-Solving Function

The main function is:

```python
solve_loan_emi_question(question, problem_type=None)
```

Its processing steps are:

1. Identify the problem category if necessary.
2. Verify that the category is `loan_emi`.
3. Extract loan principal, annual rate, and duration.
4. Check for missing fields.
5. Validate the extracted numerical values.
6. Calculate the EMI.
7. Return the result with a success status.

### 7.9 Input Validation

The current implementation performs the following checks:

**Principal validation**

\[
P > 0
\]

The loan principal must be greater than zero.

**Annual interest rate validation**

\[
R \geq 0
\]

The annual interest rate cannot be negative.

**Loan duration validation**

\[
N > 0
\]

The loan duration must be greater than zero months.

Invalid values return the `invalid` status with an explanatory message.

### 7.10 Example

**Input question:**

```text
Calculate EMI for a loan of Rs. 500000 at 10 percent for 5 years.
```

Extracted values:

- Principal = 500,000
- Annual Rate = 10%
- Duration = 5 years

Duration conversion:

\[
N = 5 \times 12 = 60\ months
\]

Monthly rate:

\[
r = \frac{10}{1200}
\]

Applying the EMI formula produces approximately:

```text
Status: success
Problem Type: loan_emi
Loan Principal: 500000.0
Annual Interest Rate: 10.0 %
Duration: 60 months
Monthly EMI: 10623.52
Total Repayment: 637411.34
Total Interest: 137411.34
```

The displayed monetary values are rounded to two decimal places.

### 7.11 Zero-Interest Example

**Input question:**

```text
Calculate EMI for a loan of Rs. 120000 at 0 percent for 2 years.
```

Duration:

\[
N = 2 \times 12 = 24
\]

EMI:

\[
EMI = \frac{120000}{24}
\]

\[
EMI = 5000
\]

The module handles this case through its separate zero-interest branch.

### 7.12 Invalid and Incomplete Inputs

The implementation checks for:

- Missing principal.
- Missing annual interest rate.
- Missing duration.
- Principal less than or equal to zero.
- Negative annual interest rate.
- Duration less than or equal to zero.

Missing information produces an `incomplete` status. Invalid numerical values produce an `invalid` status.

## 8. Percentage Calculation Module

**File:** `calculation/percentage.py`

### 8.1 Introduction

Percentage calculations are used in many financial problems, including discounts, price changes, and comparisons between numerical values.

The percentage module supports five operations:

1. Finding a percentage of a number.
2. Finding what percentage one number represents of another.
3. Calculating percentage increase.
4. Calculating percentage decrease.
5. Calculating discounts and final selling prices.

### 8.2 Percentage of a Number

This operation calculates a specified percentage of a given base value.

**Function:**

```python
calculate_percentage_of(percentage, base_value)
```

Formula:

\[
Result = \frac{Percentage}{100}\times Base\ Value
\]

Example:

Find 20% of 500.

\[
Result = \frac{20}{100}\times500
\]

\[
Result = 100
\]

### 8.3 Finding What Percentage One Number Is of Another

**Function:**

```python
calculate_find_percentage(value, base_value)
```

Formula:

\[
Percentage = \frac{Value}{Base\ Value}\times100
\]

Example:

What percentage is 50 of 200?

\[
Percentage = \frac{50}{200}\times100
\]

\[
Percentage = 25\%
\]

The module checks that the base value is not zero before performing this calculation.

### 8.4 Percentage Increase

**Function:**

```python
calculate_percentage_increase(original_value, new_value)
```

Formula:

\[
Increase\ Percentage =
\frac{New\ Value-Original\ Value}{Original\ Value}
\times100
\]

Example:

Calculate the percentage increase from 100 to 150.

\[
Increase\ Percentage =
\frac{150-100}{100}\times100
\]

\[
Increase\ Percentage = 50\%
\]

The solver checks that the original value is greater than zero and the new value is not less than the original value.

### 8.5 Percentage Decrease

**Function:**

```python
calculate_percentage_decrease(original_value, new_value)
```

Formula:

\[
Decrease\ Percentage =
\frac{Original\ Value-New\ Value}{Original\ Value}
\times100
\]

Example:

Calculate the percentage decrease from 200 to 150.

\[
Decrease\ Percentage =
\frac{200-150}{200}\times100
\]

\[
Decrease\ Percentage = 25\%
\]

The solver checks that the original value is greater than zero and the new value is not greater than the original value.

### 8.6 Discount Calculation

**Function:**

```python
calculate_discount(original_price, discount_percentage)
```

This operation calculates the discount amount and the final selling price.

Discount amount:

\[
Discount =
\frac{Original\ Price\times Discount\ Percentage}{100}
\]

Selling price:

\[
Selling\ Price=Original\ Price-Discount
\]

Example:

Calculate a 20% discount on Rs. 5000.

\[
Discount=\frac{5000\times20}{100}
\]

\[
Discount=1000
\]

\[
Selling\ Price=5000-1000
\]

\[
Selling\ Price=4000
\]

### 8.7 Question-Solving Function

The main function is:

```python
solve_percentage_question(question, problem_type=None)
```

Its processing steps are:

1. Identify the financial problem category if not supplied.
2. Verify that the category is `percentage`.
3. Extract percentage-related information.
4. Identify the operation.
5. Call the corresponding calculation function.
6. Perform the relevant input checks.
7. Return a structured result.

The module uses the `operation` field returned by `extract_percentage_data()` to select the appropriate calculation.

### 8.8 Operation Selection

| Operation | Calculation Function |
|---|---|
| `percentage_of` | `calculate_percentage_of()` |
| `find_percentage` | `calculate_find_percentage()` |
| `percentage_increase` | `calculate_percentage_increase()` |
| `percentage_decrease` | `calculate_percentage_decrease()` |
| `discount` | `calculate_discount()` |

### 8.9 Discount Question Processing

Discount questions are handled through a separate helper function:

```python
solve_discount_question(question)
```

This function:

1. Extracts the discount percentage.
2. Extracts the original price.
3. Checks whether both values are available.
4. Checks that the original price is greater than zero.
5. Checks that the discount percentage is between 0 and 100.
6. Calculates the discount amount and selling price.
7. Returns the result with the discount operation identified.

### 8.10 Validation Rules

The percentage module includes these validation checks:

| Operation | Validation |
|---|---|
| Percentage of | Percentage and base value must be present. |
| Find percentage | Value and base value must be present; base value cannot be zero. |
| Percentage increase | Both values must be present; original value must be positive; new value cannot be less than original value. |
| Percentage decrease | Both values must be present; original value must be positive; new value cannot be greater than original value. |
| Discount | Original price must be positive; discount must be between 0 and 100. |

When the required values are missing, the module returns `incomplete`.

When a numerical condition is violated, it returns `invalid`.

If the extracted operation is not supported, the module returns `unsupported`.

## 9. Status Handling Across Calculation Modules

The modules use structured status values to communicate the outcome of a question.

### 9.1 Success

The `success` status indicates that the required information was available and the calculation was completed.

Example:

```python
{
    "status": "success",
    "problem_type": "simple_interest",
    "principal": 80000.0,
    "rate": 7.0,
    "time": 4.0,
    "simple_interest": 22400.0,
    "total_amount": 102400.0
}
```

### 9.2 Incomplete

The `incomplete` status indicates that one or more required values could not be extracted.

Example:

```python
{
    "status": "incomplete",
    "problem_type": "simple_interest",
    "message": "Missing required information: rate",
    "missing_fields": ["rate"]
}
```

### 9.3 Invalid

The `invalid` status indicates that an extracted numerical value violates a validation rule.

Examples include:
- A loan principal that is not greater than zero.
- A negative loan interest rate.
- A loan duration that is not greater than zero.
- A discount percentage outside the permitted range.
- A zero denominator in a percentage comparison.

### 9.4 Unsupported

The `unsupported` status indicates that the module does not support the supplied category or operation.

For example, the simple-interest module rejects a question identified as compound interest.

### 9.5 Status Comparison

| Status | Meaning |
|---|---|
| `success` | Calculation completed. |
| `incomplete` | Required information is missing. |
| `invalid` | An input violates a validation condition. |
| `unsupported` | The category or operation is not supported by that module. |

Not every module implements every possible status in exactly the same way. For example, the simple-interest and compound-interest modules check for missing information and unsupported categories, while the loan EMI and percentage modules also include explicit numerical validation.

## 10. Integration with the Financial Solver

The individual calculation modules are called by:

```text
solver/financial_solver.py
```

The financial solver acts as the central coordinator of the text-based calculation system.

It imports the four solving functions:

```python
from calculation.simple_interest import solve_simple_interest_question
from calculation.compound_interest import solve_compound_interest_question
from calculation.loan_emi import solve_loan_emi_question
from calculation.percentage import solve_percentage_question
```

After identifying the financial problem category, it selects the corresponding calculation function.

The integration follows this structure:

```text
                    User Question
                          |
                          v
                 Financial Solver
                          |
                          v
              Problem Type Identification
                          |
             +------------+------------+
             |            |            |
             v            v            v
        Simple         Compound       Loan EMI
        Interest       Interest
             |            |            |
             v            v            v
        Simple         Compound       EMI
        Interest       Interest       Module
        Module         Module
             |
             +-----------------------------+
                           |
                           v
                   Percentage Module
                           |
                           v
                  Structured Result
```

The diagram represents the available category-specific calculation paths. In the actual solver, the category determines which one of the four modules is called.

The solver also integrates the trained ML classifier when rule-based problem identification returns `unknown`. The calculation modules themselves remain responsible for extracting their required values and performing their calculations.

The central solver adds classification metadata to the returned result, including the classification source and, when applicable, the ML confidence.

## 11. Testing of Calculation Modules

Each calculation module contains a `__main__` section with example questions.

These test sections allow the modules to be executed independently using Python.

### 11.1 Simple Interest Tests

The simple-interest test cases include:

- A complete simple-interest question.
- A compound-interest question.
- A loan EMI question.
- A percentage question.
- A simple-interest question with a missing rate.

### 11.2 Compound Interest Tests

The compound-interest test cases include:

- A complete compound-interest question.
- A question with missing interest rate.
- A question with missing time.
- A question with missing principal.

### 11.3 Loan EMI Tests

The loan EMI test cases include:

- A normal loan EMI calculation.
- A larger loan with a longer duration.
- A question with a missing interest rate.
- An unrelated simple-interest question.
- A zero-interest loan.
- A negative-interest-rate input.

### 11.4 Percentage Tests

The percentage test cases include:

- Finding a percentage of a number.
- Finding what percentage one number is of another.
- Percentage increase.
- Percentage decrease.
- Discount calculation.
- Zero base-value validation.
- Invalid increase and decrease inputs.
- Discount above 100%.
- Negative original price.

These examples provide basic testing of successful calculations, missing inputs, unsupported categories, and invalid values.

## 12. Technologies and Python Concepts Used

| Technology or Concept | Purpose |
|---|---|
| Python | Implements the calculation logic. |
| Regular Expressions | Used indirectly through the numerical extraction module. |
| Python Functions | Separate extraction, solving, and calculation responsibilities. |
| Dictionaries | Store extracted information and return structured results. |
| Conditional Statements | Select calculation operations and handle validation. |
| Mathematical Operators | Implement financial formulas. |
| `round()` | Round monetary outputs to two decimal places. |
| Module Imports | Connect calculation modules with numerical extraction and the solver. |

## 13. Current Limitations

The current implementation provides working calculation logic for the supported categories, but several limitations remain.

### 13.1 Simple Interest Validation

The simple-interest module checks for missing principal, rate, and time, but it does not currently perform explicit numerical validation for negative principal, negative rate, or negative duration.

### 13.2 Compound Interest Validation

The compound-interest module checks for missing principal, rate, and time but does not currently implement explicit numerical validation for negative inputs.

### 13.3 Annual Compounding Assumption

The compound-interest calculation uses annual compounding.

It does not currently support user-specified monthly, quarterly, or other compounding frequencies.

### 13.4 EMI Assumptions

The EMI calculation assumes:
- A fixed annual interest rate.
- Conversion to a monthly interest rate.
- Equal monthly installments.
- A specified duration in months.

It does not currently model changing interest rates or irregular repayment schedules.

### 13.5 Percentage Extraction Limitations

Percentage calculations depend on the patterns supported by the numerical extraction module.

Questions expressed in significantly different wording may not always produce the correct structured values.

### 13.6 Rounding

Monetary outputs are rounded to two decimal places. The EMI total repayment is calculated using the EMI value before it is rounded in the returned dictionary, so multiplying the displayed rounded EMI by the number of months may produce a small difference from the displayed total repayment.

### 13.7 Language and Question Structure

The current extraction and calculation pipeline is primarily designed for English-language financial questions that match the implemented patterns.

It does not yet provide general-purpose understanding of every possible financial word problem.

## 14. Conclusion

The Financial Calculation Modules implement the mathematical processing layer of FinSolve AI.

Four independent modules have been developed to solve simple-interest, compound-interest, loan EMI, and percentage-related financial questions.

Each module connects with the numerical extraction component to obtain the required input values. It then applies the corresponding financial formula and returns the result through a structured Python dictionary.

The implementation also includes handling for missing information, unsupported problem categories, and selected invalid numerical values.

These modules are integrated with the central financial solver, allowing the system to select the appropriate calculation function after identifying the financial problem category.

This establishes the calculation foundation of the current text-based FinSolve AI prototype.