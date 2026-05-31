# Initialize total
total = 0

# Ask user for number of expenses
number_of_expenses = int(input("How many expenses would you like to enter? "))

# Collect expenses
for i in range(number_of_expenses):
    expense = float(input(f"Enter expense {i + 1}: "))
    total += expense

# Display total with 2 decimal places
print(f"\nTotal Spent: ${total:.2f}")