
from extraction.numerical_extractor import (
    identify_financial_problem,
    extract_loan_emi_data
)


def calculate_loan_emi(principal, annual_rate, time_in_months):

    # Convert annual interest rate into monthly interest rate
    monthly_rate = annual_rate / (12 * 100)

    # Calculate EMI
    if monthly_rate == 0:
        emi = principal / time_in_months

    else:
        emi = (
            principal
            * monthly_rate
            * (1 + monthly_rate) ** time_in_months
        ) / (
            (1 + monthly_rate) ** time_in_months - 1
        )

    # Calculate total repayment
    total_payment = emi * time_in_months

    # Calculate total interest
    total_interest = total_payment - principal

    return {
        "principal": principal,
        "annual_rate": annual_rate,
        "monthly_rate": monthly_rate,
        "time_in_months": time_in_months,
        "emi": round(emi, 2),
        "total_payment": round(total_payment, 2),
        "total_interest": round(total_interest, 2)
    }


def solve_loan_emi_question(question, problem_type=None):

    # Step 1: Identify financial problem
    # Use the supplied category if available; otherwise use rule-based identification.
    if problem_type is None:
        problem_type = identify_financial_problem(question)

    if problem_type != "loan_emi":
        return {
            "status": "unsupported",
            "problem_type": problem_type,
            "message": "This question is not identified as a loan EMI problem."
        }

    # Step 2: Extract loan information
    financial_data = extract_loan_emi_data(question)

    # Step 3: Validate required information
    required_fields = [
        "principal",
        "annual_rate",
        "time_in_months"
    ]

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

    # Step 4: Validate numerical values
    if financial_data["principal"] <= 0:
        return {
            "status": "invalid",
            "problem_type": problem_type,
            "message": "Loan principal must be greater than zero."
        }

    if financial_data["annual_rate"] < 0:
        return {
            "status": "invalid",
            "problem_type": problem_type,
            "message": "Annual interest rate cannot be negative."
        }

    if financial_data["time_in_months"] <= 0:
        return {
            "status": "invalid",
            "problem_type": problem_type,
            "message": "Loan duration must be greater than zero."
        }

    # Step 5: Calculate EMI
    result = calculate_loan_emi(
        financial_data["principal"],
        financial_data["annual_rate"],
        financial_data["time_in_months"]
    )

    result["status"] = "success"
    result["problem_type"] = problem_type

    return result


if __name__ == "__main__":

    questions = [
        "Calculate EMI for a loan of Rs. 500000 at 10 percent for 5 years.",
        "Calculate EMI for a loan of Rs. 1000000 at 8 percent for 10 years.",
        "Calculate EMI for a loan of Rs. 500000 for 5 years.",
        "Calculate simple interest on Rs. 50000 at 8 percent for 2 years.",
        "Calculate EMI for a loan of Rs. 120000 at 0 percent for 2 years.",
        "Calculate EMI for a loan of Rs. 120000 at -5 percent for 2 years."
    ]

    for question in questions:

        result = solve_loan_emi_question(question)

        print("\n===================================")
        print("Question:", question)
        print("Status:", result["status"])
        print("Problem Type:", result["problem_type"])
        print("Message:", result.get("message", "Calculation completed"))

        if result["status"] == "success":
            print("Loan Principal:", result["principal"])
            print("Annual Interest Rate:", result["annual_rate"], "%")
            print("Duration:", result["time_in_months"], "months")
            print("Monthly EMI:", result["emi"])
            print("Total Repayment:", result["total_payment"])
            print("Total Interest:", result["total_interest"])

        elif result["status"] == "incomplete":
            print("Missing fields:", result["missing_fields"])
