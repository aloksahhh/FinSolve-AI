
from extraction.numerical_extractor import (
    identify_financial_problem,
    extract_percentage_data
)


def calculate_percentage_of(percentage, base_value):

    result = (percentage / 100) * base_value

    return round(result, 2)


def calculate_find_percentage(value, base_value):

    result = (value / base_value) * 100

    return round(result, 2)


def calculate_percentage_increase(original_value, new_value):

    result = (
        (new_value - original_value) / original_value
    ) * 100

    return round(result, 2)


def calculate_percentage_decrease(original_value, new_value):

    result = (
        (original_value - new_value) / original_value
    ) * 100

    return round(result, 2)


def calculate_discount(original_price, discount_percentage):

    # Calculate discount amount
    discount_amount = (
        original_price * discount_percentage
    ) / 100

    # Calculate final selling price
    selling_price = original_price - discount_amount

    return {
        "original_price": round(original_price, 2),
        "discount_percentage": discount_percentage,
        "discount_amount": round(discount_amount, 2),
        "selling_price": round(selling_price, 2)
    }


def solve_discount_question(question):

    financial_data = extract_percentage_data(question)

    discount_percentage = financial_data.get("discount_percentage")
    original_price = financial_data.get("original_price")

    if discount_percentage is None or original_price is None:
        return {
            "status": "incomplete",
            "problem_type": "percentage",
            "message": "Missing discount percentage or original price."
        }

    if original_price <= 0:
        return {
            "status": "invalid",
            "problem_type": "percentage",
            "message": "Original price must be greater than zero."
        }

    if discount_percentage < 0 or discount_percentage > 100:
        return {
            "status": "invalid",
            "problem_type": "percentage",
            "message": "Discount percentage must be between 0 and 100."
        }

    result = calculate_discount(
        original_price,
        discount_percentage
    )

    result["status"] = "success"
    result["problem_type"] = "percentage"
    result["operation"] = "discount"

    return result


def solve_percentage_question(question, problem_type=None):

    # Step 1: Identify the financial problem
    # Use the supplied category if available; otherwise use rule-based identification.
    if problem_type is None:
        problem_type = identify_financial_problem(question)

    # Step 2: Reject unsupported problem categories
    if problem_type != "percentage":
        return {
            "status": "unsupported",
            "problem_type": problem_type,
            "message": "This question is not identified as a percentage problem."
        }

    # Step 3: Extract percentage information
    financial_data = extract_percentage_data(question)

    operation = financial_data.get("operation")

    # Handle discount operation
    if operation == "discount":
        return solve_discount_question(question)

    # Find X percent of a number
    if operation == "percentage_of":

        percentage = financial_data.get("percentage")
        base_value = financial_data.get("base_value")

        if percentage is None or base_value is None:
            return {
                "status": "incomplete",
                "problem_type": problem_type,
                "message": "Missing percentage or base value."
            }

        result = calculate_percentage_of(
            percentage,
            base_value
        )

        return {
            "status": "success",
            "problem_type": problem_type,
            "operation": operation,
            "percentage": percentage,
            "base_value": base_value,
            "result": result
        }

    # Find what percentage one number is of another
    elif operation == "find_percentage":

        value = financial_data.get("value")
        base_value = financial_data.get("base_value")

        if value is None or base_value is None:
            return {
                "status": "incomplete",
                "problem_type": problem_type,
                "message": "Missing value or base value."
            }

        if base_value == 0:
            return {
                "status": "invalid",
                "problem_type": problem_type,
                "message": "Base value cannot be zero."
            }

        result = calculate_find_percentage(
            value,
            base_value
        )

        return {
            "status": "success",
            "problem_type": problem_type,
            "operation": operation,
            "value": value,
            "base_value": base_value,
            "result": result
        }

    # Calculate percentage increase
    elif operation == "percentage_increase":

        original_value = financial_data.get("original_value")
        new_value = financial_data.get("new_value")

        if original_value is None or new_value is None:
            return {
                "status": "incomplete",
                "problem_type": problem_type,
                "message": "Missing original value or new value."
            }

        if original_value <= 0:
            return {
                "status": "invalid",
                "problem_type": problem_type,
                "message": "Original value must be greater than zero."
            }

        if new_value < original_value:
            return {
                "status": "invalid",
                "problem_type": problem_type,
                "message": "New value must be greater than or equal to original value for an increase."
            }

        result = calculate_percentage_increase(
            original_value,
            new_value
        )

        return {
            "status": "success",
            "problem_type": problem_type,
            "operation": operation,
            "original_value": original_value,
            "new_value": new_value,
            "result": result
        }

    # Calculate percentage decrease
    elif operation == "percentage_decrease":

        original_value = financial_data.get("original_value")
        new_value = financial_data.get("new_value")

        if original_value is None or new_value is None:
            return {
                "status": "incomplete",
                "problem_type": problem_type,
                "message": "Missing original value or new value."
            }

        if original_value <= 0:
            return {
                "status": "invalid",
                "problem_type": problem_type,
                "message": "Original value must be greater than zero."
            }

        if new_value > original_value:
            return {
                "status": "invalid",
                "problem_type": problem_type,
                "message": "New value must be less than or equal to original value for a decrease."
            }

        result = calculate_percentage_decrease(
            original_value,
            new_value
        )

        return {
            "status": "success",
            "problem_type": problem_type,
            "operation": operation,
            "original_value": original_value,
            "new_value": new_value,
            "result": result
        }

    return {
        "status": "unsupported",
        "problem_type": problem_type,
        "message": "Percentage operation is not supported."
    }


if __name__ == "__main__":

    questions = [
        "Find 20 percent of 500.",
        "What percentage is 50 of 200?",
        "Calculate the percentage increase from 100 to 150.",
        "Calculate the percentage decrease from 200 to 150.",
        "Calculate simple interest on Rs. 50000 at 8 percent for 2 years.",
        "What percentage is 50 of 0?",
        "Calculate the percentage increase from 0 to 150.",
        "Calculate the percentage decrease from 200 to 250.",
        "Calculate 20 percent discount on Rs. 5000.",
        "Find the discount of 15 percent on 2000.",
        "Calculate 120 percent discount on 5000.",
        "Calculate 20 percent discount on Rs. -5000."
    ]

    for question in questions:

        result = solve_percentage_question(question)

        print("\n===================================")
        print("Question:", question)
        print("Status:", result["status"])
        print("Problem Type:", result["problem_type"])
        print("Message:", result.get("message", "Calculation completed"))

        if result["status"] == "success":

            if result.get("operation") == "discount":

                print("Original Price:", result["original_price"])
                print("Discount Percentage:", result["discount_percentage"], "%")
                print("Discount Amount:", result["discount_amount"])
                print("Final Selling Price:", result["selling_price"])

            else:

                print("Operation:", result["operation"])

                if "percentage" in result:
                    print("Percentage:", result["percentage"], "%")

                if "value" in result:
                    print("Value:", result["value"])

                if "base_value" in result:
                    print("Base Value:", result["base_value"])

                if "original_value" in result:
                    print("Original Value:", result["original_value"])

                if "new_value" in result:
                    print("New Value:", result["new_value"])

                print("Result:", result["result"])
