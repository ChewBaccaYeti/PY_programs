import random
import string


def password_generator():
    letters = string.ascii_letters
    numbers = string.digits
    symbols = string.punctuation
    subs = letters + numbers + symbols

    quantity = int(input("\nHow many letters would you like? "))

    password = "".join(random.choice(subs) for i in range(quantity))
    print("\nYour password:", password)
    return password


if __name__ == "__main__":
    password_generator()
