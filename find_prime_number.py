def is_prime(num):
    if num < 2:
        return f"Not a prime number. {False}"

    for divisor in range(2, int(num**0.5) + 1):
        if num % divisor == 0:
            return f"Not a prime number. {False}"

    return f"Prime number. {True}"


user_input = int(input("Enter the number ->\n"))

if __name__ == "__main__":
    print(is_prime(user_input))
