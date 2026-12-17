import random


def guess_number():

    print(
        f"\nWelcome to number guessing/answer program.\nI thinking about number between 1 and 100"
    )
    usr_guess = 0
    act_answer = random.randint(1, 100)

    def set_difficulty():
        level = input("Choose difficulty level: Easy/Hard or E/H ->\n").lower().strip()
        if level == "easy" or level == "e":
            return 10
        elif level in ("hard", "h"):
            return 5
        else:
            print("Please enter Easy/E or Hard/H.")
            return set_difficulty()

    def check_answer(user_guess, actual_answer, turns):
        if user_guess > actual_answer:
            print("Too high!")
            return turns - 1
        elif user_guess < actual_answer:
            print("Too low!")
            return turns - 1
        else:
            print(f"You got it! Answer {actual_answer} ")
            return 0

    turns = set_difficulty()

    while usr_guess != act_answer and turns > 0:
        print(f"You have {turns} attempts remaining.")
        usr_guess = int(input("Put your guess: ->\n"))
        turns = check_answer(usr_guess, act_answer, turns)
        if turns == 0:
            print("You are out of lives. You lose.")
            return 
        elif usr_guess != act_answer:
            print("Guess again.")


if __name__ == "__main__":
    guess_number()
