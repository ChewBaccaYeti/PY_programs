import math

print("----------------------------------------------")


def fizz_buzz(target):
    for number in range(1, target + 1):
        if number % 3 == 0 and number % 5 == 0:
            print("FizzBuzz")
        elif number % 3 == 0:
            print("Fizz")
        elif number % 5 == 0:
            print("Buzz")
        else:
            print(number)


fizz_buzz(100)
print("----------------------------------------------")


def floyds_triangle():
    n = 1
    for i in range(6):
        for j in range(i + 1):
            print(n, end=" ")
            n += 1
        print("\n")


floyds_triangle()
print("----------------------------------------------")


def pascals_triangle():
    for i in range(6):
        print(" " * (5 - i), end=" ")
        for j in range(i + 1):
            print(math.comb(i, j), end=" ")
        print("\n")


pascals_triangle()
print("----------------------------------------------")


def number_pyramid():
    for i in range(6):
        print(" " * (5 - i), end=" ")
        for j in range(i + 1):
            print(j + 1, end=" ")
        print("\n")


number_pyramid()
print("----------------------------------------------")


def zero_one_triangle():
    for i in range(6):
        for j in range(i + 1):
            bit = (i + j + 1) % 2
            print(bit, end=" ")
        print("\n")


zero_one_triangle()
print("----------------------------------------------")
