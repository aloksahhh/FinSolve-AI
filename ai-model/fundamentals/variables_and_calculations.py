
# Financial information
principal = 500000
annual_interest_rate = 10
duration_years = 5

# Calculate simple interest
simple_interest = (
    principal * annual_interest_rate * duration_years
) / 100

# Calculate total amount
total_amount = principal + simple_interest

# Display results
print("FinSolve AI - Simple Interest Calculator")

print("Principal:", principal)
print("Interest Rate:", annual_interest_rate, "%")
print("Duration:", duration_years, "years")

print("Simple Interest:", simple_interest)
print("Total Amount:", total_amount)
