
from extraction.numerical_extractor import identify_financial_problem

from model.predict import predict_category

from calculation.simple_interest import solve_simple_interest_question
from calculation.compound_interest import solve_compound_interest_question
from calculation.loan_emi import solve_loan_emi_question
from calculation.percentage import solve_percentage_question


def solve_financial_question(question):

    # Step 1: Try rule-based problem identification
    problem_type = identify_financial_problem(question)

    classification_source = "rule_based"
    confidence = None

    # Step 2: If rules cannot identify the problem, use the ML classifier
    if problem_type == "unknown":

        predicted_category, confidence, prediction_status = (
            predict_category(question)
        )

        # Do not calculate when ML confidence is too low
        if prediction_status == "uncertain":

            return {
                "status": "uncertain",
                "problem_type": predicted_category,
                "message": "The ML classifier is not confident enough to identify this financial problem.",
                "confidence": round(confidence, 4),
                "classification_source": "ml_model"
            }

        problem_type = predicted_category
        classification_source = "ml_model"

    # Step 3: Route to the appropriate calculation module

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

    else:

        return {
            "status": "unsupported",
            "problem_type": "unknown",
            "message": "This financial problem type is not supported yet."
        }

    # Step 4: Add classification information to the result
    result["classification_source"] = classification_source

    if confidence is not None:
        result["confidence"] = round(confidence, 4)

    return result


if __name__ == "__main__":

    questions = [

        # Rule-based identification
        "Calculate simple interest on Rs. 80000 at 7 percent for 4 years.",

        "Calculate compound interest on Rs. 50000 at 8 percent for 2 years.",

        "Calculate EMI for a loan of Rs. 500000 at 10 percent for 5 years.",

        "Find 20 percent of 500.",

        "Calculate 20 percent discount on Rs. 5000.",

        # ML-based identification
        "How much interest will I earn on 80000 at 7 percent for 4 years?",

        "Find the monthly installment for a loan of 500000 over 5 years at 10 percent interest.",

        "A product costs 2000 and receives a discount of 15 percent. Find its selling price.",

        "Tell me a joke."
    ]

    for question in questions:

        result = solve_financial_question(question)

        print("\n===================================")
        print("Question:", question)
        print("Status:", result["status"])
        print("Problem Type:", result["problem_type"])
        print("Classification Source:", result.get("classification_source", "N/A"))

        if "confidence" in result:
            print(
                "ML Confidence:",
                f"{result['confidence'] * 100:.2f}%"
            )

        print("Message:", result.get("message", "Calculation completed"))

        if result["status"] == "success":

            print("\nCalculation Result:")

            for key, value in result.items():

                if key not in [
                    "status",
                    "problem_type",
                    "classification_source",
                    "confidence"
                ]:
                    print(f"{key}: {value}")

        elif result["status"] == "incomplete":

            print("Missing fields:", result.get("missing_fields", []))
