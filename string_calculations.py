def greet_with(name, location):
    print(f"\nHi, {name}, you are in {location}")


greet_with(name="Venedykt", location="Kyiv")

print(">->->->->->->->->->->->->->->->->->->->->->->->->")


def calculate_love_score(name1, name2):
    name1 = name1.upper()
    name2 = name2.upper()

    true_w = "TRUE"
    true_counter = 0
    true_total = 0

    love_w = "LOVE"
    love_counter = 0
    love_total = 0

    for c in true_w:
        true_counter = name1.count(c) + name2.count(c)
        print(f"{c} occurs {true_counter} times")
        true_total += true_counter
    print(f"Total for {true_w} is {true_total}\n")

    for c in love_w:
        love_counter = name1.count(c) + name2.count(c)
        print(f"{c} occurs {love_counter} times")
        love_total += love_counter
    print(f"Total for {love_w} is {love_total}\n")

    score = str(str(true_total) + str(love_total))

    print(f"Love Score = {score}")


calculate_love_score(name1="Venedykt", name2="Mihaela")
