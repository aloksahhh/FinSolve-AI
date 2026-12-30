
from extraction.numerical_extractor import (
    identify_financial_problem,
    extract_simple_interest_data
)


def calculate_simple_interest(principal, rate, time):

    # Calculate simple interest
    simple_interest = (principal * rate * time) / 100

    # Calculate total amount
    total_amount = principal + simple_interest

    return {
        "principal": principal,
        "rate": rate,
        "time": time,
        "simple_interest": round(simple_interest, 2),
        "total_amount": round(total_amount, 2)
    }


def solve_simple_interest_question(question, problem_type=None):

    # Step 1: Identify the financial problem
    # Use the supplied category if available; otherwise use rule-based identification.
    if problem_type is None:
        problem_type = identify_financial_problem(question)

    # Step 2: Reject unsupported problem categories
    if problem_type != "simple_interest":
        return {
            "status": "unsupported",
            "problem_type": problem_type,
            "message": "This question is not identified as a simple interest problem."
        }

    # Step 3: Extract financial information
    financial_data = extract_simple_interest_data(question)

    # Step 4: Validate required information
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

    # Step 5: Calculate simple interest
    result = calculate_simple_interest(
        financial_data["principal"],
        financial_data["rate"],
        financial_data["time"]
    )

    result["status"] = "success"
    result["problem_type"] = problem_type

    return result


if __name__ == "__main__":

    questions = [
        "Calculate simple interest on 80000 at 7 percent for 4 years.",
        "Calculate compound interest on Rs. 50000 at 8% for 2 years.",
        "Calculate the EMI for a loan of Rs. 500000.",
        "Find 20 percent of 500.",
        "Calculate simple interest on Rs. 50000 for 2 years."
    ]

    for question in questions:

        result = solve_simple_interest_question(question)

        print("\n===================================")
        print("Question:", question)
        print("Status:", result["status"])
        print("Problem Type:", result["problem_type"])
        print("Message:", result.get("message", "Calculation completed"))

        if result["status"] == "success":
            print("Principal:", result["principal"])
            print("Interest Rate:", result["rate"], "%")
            print("Duration:", result["time"], "years")
            print("Simple Interest:", result["simple_interest"])
            print("Total Amount:", result["total_amount"])

        elif result["status"] == "incomplete":
            print("Missing fields:", result["missing_fields"])
