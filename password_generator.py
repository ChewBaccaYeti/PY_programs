import random
import string


def password_generator():
    # easy way
    letters = string.ascii_letters
    numbers = string.digits
    symbols = string.punctuation
    subs = letters + numbers + symbols

    quantity = int(input("\nHow many letters would you like? "))

    password = "".join(random.choice(subs) for i in range(quantity))
    print("\nYour password:", password)
    return password


def pass_gen():
    # hard way, much confident
    num_of_chars = int(input("\nHow many characters would you like? "))
    num_of_nums = int(input("\nHow many numbers would you like? "))
    num_of_symbols = int(input("\nHow many symbols would you like? "))
    letters = string.ascii_letters
    numbers = string.digits
    symbols = string.punctuation

    password_list = []
    for char in range(0, num_of_chars):
        password_list += random.choice(letters)
    for num in range(0, num_of_nums):
        password_list += random.choice(numbers)
    for symbol in range(0, num_of_symbols):
        password_list += random.choice(symbols)

    print("\nYour password list:", password_list)
    random.shuffle(password_list)
    print("\nYour shuffled password list:", password_list)

    password = ""
    for char in password_list:
        password += char

    print("\nYour shuffled password:", password)


if __name__ == "__main__":
    password_generator()
    pass_gen()
