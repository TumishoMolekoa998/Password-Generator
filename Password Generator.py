import random
import string

def generate_password(length):
    """
    Generates a strong, random password of a specified length.

    Args:
        length (int): The desired length of the password.

    Returns:
        str: The generated password.
    """
    # Combine all possible characters: lowercase, uppercase, digits, punctuation
    characters = string.ascii_letters + string.digits + string.punctuation

    # Ensure the length is an integer (for user input cases)
    try:
        length = int(length)
    except ValueError:
        return "Invalid length provided. Please enter a number."

    if length < 1:
        return "Password length must be at least 1."

    # Generate the password by randomly selecting characters from the combine set
    password = ''.join(random.choice(characters) for i in range(length))

    return password

#--- Example Usage---
# Prompt the user for the password length
try:
    password_length = int(input("Enter the desired password length: "))

    new_password = generate_password(password_length)
    print(f"Generated Password: {new_password}")
except ValueError:
    print("Invalid input. Please enter a numerical value for the length.")
