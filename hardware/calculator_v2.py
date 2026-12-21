def calculator():

    def add(a=0, b=0):
        return a + b

    def substract(a=0, b=0):
        return a - b

    def multiply(a=0, b=0):
        return a * b

    def power(a=0, b=0):
        return a**b

    def divide(a=0, b=0):
        return a / b

    def floor_divide(a=0, b=0):
        return a // b

    def modulo(a=0, b=0):
        return a % b

    operations = {
        "+": add,
        "-": substract,
        "*": multiply,
        "**": power,
        "/": divide,
        "//": floor_divide,
        "%": modulo,
    }

    should_accumulate = True  # marker

    a = float(input("Enter A: \n"))  # must be outside of the loop

    while should_accumulate:
        b = float(input("Enter B: \n"))

        for symbol in operations:
            print(symbol)

        operand = input("Enter operand: \n")
        answer = operations[operand](a, b)
        print(f"{a} {operand} {b} = {answer}")

        choice = input(f"Continue calculations with {answer} ? -> Y/N\n").lower()

        if choice == "y":
            a = answer  # <- keep accumulating
        else:
            should_accumulate = False
            print("\033c", end="")  # clear the console
            calculator()  # recursion

        # print(operations["*"](2, 5)) # test


if __name__ == "__main__":
    calculator()
