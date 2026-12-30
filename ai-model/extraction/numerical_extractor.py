
import re


# Supports numbers such as:
# 50000, 50,000, 1,00,000, 6.5
NUMBER_PATTERN = r"-?\d+(?:,\d{2,3})*(?:\.\d+)?"


def convert_to_number(value):
    """Convert a comma-separated number string into a float."""
    return float(value.replace(",", ""))


def identify_financial_problem(question):

    question = question.lower()

    # Identify compound interest first
    if "compound interest" in question or "compounded" in question:
        return "compound_interest"

    # Identify simple interest
    if "simple interest" in question:
        return "simple_interest"

    # Identify loan EMI
    if any(word in question for word in [
        "emi",
        "monthly installment",
        "monthly payment",
        "loan repayment"
    ]):
        return "loan_emi"

    # Identify percentage
    # Identify percentage
    if any(word in question for word in [
      "percentage",
      "percent of",
      "what percent",
      "discount"
    ]):
     return "percentage"

    return "unknown"


def extract_numbers(question):

    numbers = re.findall(NUMBER_PATTERN, question)

    numbers = [convert_to_number(number) for number in numbers]

    return numbers


def extract_simple_interest_data(question):

    question = question.lower()

    # Extract principal
    principal_match = re.search(
        rf"(?:on|principal(?:\s+amount)?(?:\s+of)?)\s*(?:rs\.?|inr|₹)?\s*({NUMBER_PATTERN})",
        question
    )

    # Extract interest rate
    rate_match = re.search(
        rf"({NUMBER_PATTERN})\s*(?:%|percent|per\s*cent)",
        question
    )

    # Extract duration
    time_match = re.search(
        rf"({NUMBER_PATTERN})\s*(years?|yrs?|months?|days?)",
        question
    )

    principal = (
        convert_to_number(principal_match.group(1))
        if principal_match else None
    )

    rate = (
        convert_to_number(rate_match.group(1))
        if rate_match else None
    )

    original_time = (
        convert_to_number(time_match.group(1))
        if time_match else None
    )

    time_unit = time_match.group(2) if time_match else None

    # Convert duration into years
    time_in_years = None

    if original_time is not None:

        if time_unit.startswith(("year", "yr")):
            time_in_years = original_time

        elif time_unit.startswith("month"):
            time_in_years = original_time / 12

        elif time_unit.startswith("day"):
            time_in_years = original_time / 365

    financial_data = {
        "principal": principal,
        "rate": rate,
        "time": time_in_years,
        "original_time": original_time,
        "time_unit": time_unit
    }

    return financial_data


def extract_loan_emi_data(question):

    question = question.lower()

    # Extract loan amount
    principal_match = re.search(
        rf"(?:loan(?:\s+amount)?(?:\s+of)?|borrow(?:ed)?(?:\s+an?\s+amount\s+of)?)\s*(?:rs\.?|inr|₹)?\s*({NUMBER_PATTERN})",
        question
    )

    # Extract annual interest rate
    rate_match = re.search(
        rf"({NUMBER_PATTERN})\s*(?:%|percent|per\s*cent)",
        question
    )

    # Extract loan duration
    time_match = re.search(
        rf"({NUMBER_PATTERN})\s*(years?|yrs?|months?)",
        question
    )

    principal = (
        convert_to_number(principal_match.group(1))
        if principal_match else None
    )

    rate = (
        convert_to_number(rate_match.group(1))
        if rate_match else None
    )

    original_time = (
        convert_to_number(time_match.group(1))
        if time_match else None
    )

    time_unit = time_match.group(2) if time_match else None

    # Convert loan duration into months
    time_in_months = None

    if original_time is not None:

        if time_unit.startswith(("year", "yr")):
            time_in_months = original_time * 12

        elif time_unit.startswith("month"):
            time_in_months = original_time

    financial_data = {
        "principal": principal,
        "annual_rate": rate,
        "time_in_months": time_in_months,
        "original_time": original_time,
        "time_unit": time_unit
    }

    return financial_data



def extract_percentage_data(question):

    question = question.lower()

    # Identify discount operation
    if "discount" in question:

        # Pattern 1: 20 percent discount on 5000
        discount_match = re.search(
            rf"({NUMBER_PATTERN})\s*(?:%|percent|per\s*cent)\s+discount\s+(?:on|of)\s+(?:rs\.?|inr|₹)?\s*({NUMBER_PATTERN})",
            question
        )

        # Pattern 2: discount of 15 percent on 2000
        if not discount_match:

            discount_match = re.search(
                rf"discount\s+of\s+({NUMBER_PATTERN})\s*(?:%|percent|per\s*cent)\s+(?:on|of)\s+(?:rs\.?|inr|₹)?\s*({NUMBER_PATTERN})",
                question
            )

        if discount_match:

            discount_percentage = convert_to_number(
                discount_match.group(1)
            )

            original_price = convert_to_number(
                discount_match.group(2)
            )

            return {
                "operation": "discount",
                "discount_percentage": discount_percentage,
                "original_price": original_price
            }

        return {
            "operation": "discount",
            "discount_percentage": None,
            "original_price": None
        }

    # Find percentage of a number
    if "percent of" in question or "% of" in question:

        percentage_match = re.search(
            rf"({NUMBER_PATTERN})\s*(?:%|percent|per\s*cent)\s+of\s+({NUMBER_PATTERN})",
            question
        )

        if percentage_match:

            percentage = convert_to_number(percentage_match.group(1))
            base_value = convert_to_number(percentage_match.group(2))

        else:
            percentage = None
            base_value = None

        return {
            "operation": "percentage_of",
            "percentage": percentage,
            "base_value": base_value
        }

    # Find what percentage one number is of another
    elif "what percentage" in question or "what percent" in question:

        numbers = extract_numbers(question)

        return {
            "operation": "find_percentage",
            "value": numbers[0] if len(numbers) >= 2 else None,
            "base_value": numbers[1] if len(numbers) >= 2 else None
        }

    # Calculate percentage increase
    elif "increase" in question:

        numbers = extract_numbers(question)

        return {
            "operation": "percentage_increase",
            "original_value": numbers[0] if len(numbers) >= 2 else None,
            "new_value": numbers[1] if len(numbers) >= 2 else None
        }

    # Calculate percentage decrease
    elif "decrease" in question:

        numbers = extract_numbers(question)

        return {
            "operation": "percentage_decrease",
            "original_value": numbers[0] if len(numbers) >= 2 else None,
            "new_value": numbers[1] if len(numbers) >= 2 else None
        }

    return {
        "operation": "unknown"
    }



if __name__ == "__main__":

    questions = [
        "Calculate simple interest on 80,000 at 7 percent for 4 years.",
        "Calculate compound interest on Rs. 50000 at 8% for 2 years.",
        "Calculate the EMI for a loan of Rs. 500000.",
        "Calculate EMI for a loan of Rs. 500000 at 10 percent for 5 years.",
        "Find 20 percent of 500."
        "Find 20 percent of 500.",
        "What percentage is 50 of 200?",
        "Calculate the percentage increase from 100 to 150.",
        "Calculate the percentage decrease from 200 to 150.",
        "Calculate 20 percent discount on Rs. 5000.",
        "Find the discount of 15 percent on 2000."
    ]

    for question in questions:

        print("\nQUESTION:", question)

        problem_type = identify_financial_problem(question)

        print("PROBLEM TYPE:", problem_type)

        print("EXTRACTED NUMBERS:", extract_numbers(question))

        if problem_type == "simple_interest":
            print("FINANCIAL INFORMATION:", extract_simple_interest_data(question))

        elif problem_type == "loan_emi":
            print("FINANCIAL INFORMATION:", extract_loan_emi_data(question))

        elif problem_type == "percentage":
            print("FINANCIAL INFORMATION:", extract_percentage_data(question))    