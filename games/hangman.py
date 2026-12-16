import random

words_list = [
    "apple",
    "river",
    "lantern",
    "velvet",
    "compass",
    "meadow",
    "thunder",
    "window",
    "silver",
    "journey",
]
random.shuffle(words_list)
random_word = random.choice(words_list)
print(random_word)

user_lives = 6
placeholder = ""
symb = "_"

for u in range(len(random_word)):
    placeholder += symb
print(placeholder)

game_over = False
correct_chars = []

print(f"******YOU HAVE {user_lives} LIVES******\nGOOD LUCK")
while not game_over:
    user_guess = input("Enter your char guess: \n").strip().lower()
    display = ""

    if user_guess in correct_chars:
        print(f"*You already guessed this char {user_guess}.")

    for char in random_word:
        if char == user_guess:
            display += char
            correct_chars.append(char)
        elif char in correct_chars:
            display += char
        else:
            display += symb

    print(display)

    if user_guess not in random_word:
        user_lives -= 1
        print(f">Wrong guess. You have [{user_lives}] live's left->")

        if user_lives == 0:
            game_over = True
            print(f"You lose. ******IT WAS CORRECT WORD - {random_word}")

    if symb not in display:
        game_over = True
        print(f"You win! YOUR ANSWER IS CORRECT - {random_word}")
