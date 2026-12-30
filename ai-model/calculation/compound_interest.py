
from extraction.numerical_extractor import (
    identify_financial_problem,
    extract_simple_interest_data
)


def calculate_compound_interest(principal, rate, time):

    # Calculate final amount using compound interest formula
    amount = principal * (1 + rate / 100) ** time

    # Calculate compound interest
    compound_interest = amount - principal

    return {
        "principal": principal,
        "rate": rate,
        "time": time,
        "compound_interest": round(compound_interest, 2),
        "total_amount": round(amount, 2)
    }


def solve_compound_interest_question(question, problem_type=None):

    # Step 1: Identify the financial problem
    # Use the supplied category if available; otherwise use rule-based identification.
    if problem_type is None:
        problem_type = identify_financial_problem(question)

    # Reject unsupported problem categories
    if problem_type != "compound_interest":
        return {
            "status": "unsupported",
            "problem_type": problem_type,
            "message": "This question is not identified as a compound interest problem."
        }

    # Step 2: Extract financial information
    financial_data = extract_simple_interest_data(question)

    # Step 3: Validate required information
    required_fields = ["principal", "rate", "time"]

    missing_fields = []

    for field in required_fields:
        if financial_data[field] is None:
            missing_fields.append(field)

    if missing_fields:
        return {
            "status": "incomplete",
            "problem_type": problem_type,
            "message": "Missing required information: " + ", ".join(missing_fields),
            "missing_fields": missing_fields
        }

    # Step 4: Calculate compound interest
    result = calculate_compound_interest(
        financial_data["principal"],
        financial_data["rate"],
        financial_data["time"]
    )

    result["status"] = "success"
    result["problem_type"] = problem_type

    return result


if __name__ == "__main__":

    questions = [
        "Calculate compound interest on Rs. 50000 at 8% for 2 years.",
        "Calculate compound interest on Rs. 50000 for 2 years.",
        "Calculate compound interest on Rs. 50000 at 8%.",
        "Calculate compound interest at 8% for 2 years."
    ]

    for question in questions:

        result = solve_compound_interest_question(question)

        print("\n===================================")
        print("Question:", question)
        print("Status:", result["status"])
        print("Problem Type:", result["problem_type"])
        print("Message:", result.get("message", "Calculation completed"))

        if result["status"] == "success":
            print("Principal:", result["principal"])
            print("Interest Rate:", result["rate"], "%")
            print("Duration:", result["time"], "years")
            print("Compound Interest:", result["compound_interest"])
            print("Total Amount:", result["total_amount"])

        elif result["status"] == "incomplete":
            print("Missing fields:", result["missing_fields"])
