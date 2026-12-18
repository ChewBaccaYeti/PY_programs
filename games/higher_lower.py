import random


def higher_lower():
    """Higher Lower game, the goal is to guess right answer in comparison between 2 choices."""
    data = [
        {
            "name": "Lionel Messi",
            "follower_count": 200,
            "description": "Footballer",
            "country": "Argentina",
        },
        {
            "name": "Selena Gomez",
            "follower_count": 180,
            "description": "Musician and actress",
            "country": "United States",
        },
        {
            "name": "Kylie Jenner",
            "follower_count": 175,
            "description": "Media personality and businesswoman",
            "country": "United States",
        },
        {
            "name": "Dwayne Johnson",
            "follower_count": 170,
            "description": "Actor and professional wrestler",
            "country": "United States",
        },
        {
            "name": "Kim Kardashian",
            "follower_count": 165,
            "description": "Media personality and businesswoman",
            "country": "United States",
        },
        {
            "name": "Beyoncé",
            "follower_count": 150,
            "description": "Musician and entrepreneur",
            "country": "United States",
        },
        {
            "name": "Khloé Kardashian",
            "follower_count": 145,
            "description": "Media personality",
            "country": "United States",
        },
        {
            "name": "Justin Bieber",
            "follower_count": 140,
            "description": "Musician",
            "country": "Canada",
        },
        {
            "name": "Kendall Jenner",
            "follower_count": 135,
            "description": "Model and media personality",
            "country": "United States",
        },
        {
            "name": "Taylor Swift",
            "follower_count": 130,
            "description": "Musician",
            "country": "United States",
        },
        {
            "name": "Virat Kohli",
            "follower_count": 125,
            "description": "Cricketer",
            "country": "India",
        },
        {
            "name": "Jennifer Lopez",
            "follower_count": 120,
            "description": "Musician and actress",
            "country": "United States",
        },
        {
            "name": "Nicki Minaj",
            "follower_count": 115,
            "description": "Rapper and musician",
            "country": "Trinidad and Tobago",
        },
        {
            "name": "Neymar Jr.",
            "follower_count": 110,
            "description": "Footballer",
            "country": "Brazil",
        },
        {
            "name": "Miley Cyrus",
            "follower_count": 105,
            "description": "Musician and actress",
            "country": "United States",
        },
        {
            "name": "Katy Perry",
            "follower_count": 100,
            "description": "Musician",
            "country": "United States",
        },
        {
            "name": "Zendaya",
            "follower_count": 95,
            "description": "Actress and musician",
            "country": "United States",
        },
    ]

    def assign():
        """Simply assigning random choice from data list"""
        return random.choice(data)

    def compare(a, b, user_input):
        """Main logic of program - it takes two variants and comparing them"""
        sumA = a["follower_count"]
        sumB = b["follower_count"]

        # checks user choice
        if sumA > sumB:
            return guess == "a"
        elif sumA < sumB:
            return guess == "b"

    # marker for repeating game
    want_to_play = True
    # main loop
    while want_to_play:
        # accumulator
        score = 0
        # loop it, until user get wrong answer
        still_playing = True
        while still_playing:
            print("\033\n", end="")

            # assign randoms
            person1 = assign()
            person2 = assign()

            # trick logic:
            # if answer was correct -
            # take correct and compare it with the next random choice.
            # A -> B, and so one
            if score > 0:
                person1 = person2
                person2 = assign()

            if person1 == person2:
                person2 = assign()

            print(
                f"Compare A ->\nName: {person1['name']}, Desc: {person1['description']}"
            )
            print("VS")
            print(
                f"Compare B ->\nName: {person2['name']}, Desc: {person2['description']}"
            )

            print("----------------------------------------------")
            print(f"Your current score is: {score}")
            print("----------------------------------------------")

            guess = input("Who has more Followers? A:B ->\n").lower().strip()

            # analyze answer
            if compare(person1, person2, guess):
                print("You are correct!")
                score += 1
            else:
                print("Sorry, you are wrong.")
                still_playing = False

                # in case if user lose, ask them to continue the game, otherwise - shut down the program
                play_again = input("Want to Play Again? (y/n): ").lower().strip()

                if play_again == "y":
                    continue
                elif play_again == "n":
                    want_to_play = False
                    print("\033c", end="")
                    print("Game Exited Successfully")
                else:
                    want_to_play = False
                    print("Invalid Input.")


# my favourite gatekeeper
if __name__ == "__main__":
    higher_lower()
