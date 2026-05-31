import random
import string

# Ask user for password length
length = int(input("Enter password length: "))

# Ensure minimum length
if length < 4:
    print("Password length should be at least 4.")
else:
    # Required character types
    lowercase = random.choice(string.ascii_lowercase)
    uppercase = random.choice(string.ascii_uppercase)
    digit = random.choice(string.digits)
    symbol = random.choice(string.punctuation)

    # Remaining characters
    remaining = length - 4
    all_characters = string.ascii_letters + string.digits + string.punctuation

    password = lowercase + uppercase + digit + symbol

    for i in range(remaining):
        password += random.choice(all_characters)

    # Shuffle password
    password_list = list(password)
    random.shuffle(password_list)

    final_password = "".join(password_list)

    print("\nGenerated Password:")
    print(final_password)