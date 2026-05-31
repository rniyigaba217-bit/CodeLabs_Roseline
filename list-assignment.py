# Create an empty list
items = []

# Ask user how many items to add
number = int(input("How many items would you like to add? "))

# Collect items
for i in range(number):
    item = input(f"Enter item {i + 1}: ")
    items.append(item)

# Display items
print("\nItems in your list:")

for index, item in enumerate(items, start=1):
    print(f"{index}. {item}")