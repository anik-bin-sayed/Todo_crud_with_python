import string
import random


def generate_password(length):
    if length < 6:
        return "Password must be at least 6 characters long"

    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation

    all_chars = lower + upper + digits + symbols

    password = [
        random.choice(lower),
        random.choice(upper),
        random.choice(digits),
        random.choice(symbols),
    ]

    for i in range(length - 4):
        password.append(random.choice(all_chars))

    return "".join(password)


try:
    len_password = int(input("Enter the length of the password: "))

    password = generate_password(len_password)
    print(password)
except ValueError:
    print("Please enter a number.")
