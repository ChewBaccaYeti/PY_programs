import random


def play_game():
    def deal_card():
        """Returns random card from the deck"""
        cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
        card = random.choice(cards)
        return card

    def calclulate_score(cards):
        """_summary_ -> Take the list of cardsa and return calculated from the cards

        Args:
            cards (_type_): _list_

        Returns:
            _type_: _list_
        """ ""
        if 11 in cards and 10 in cards or sum(cards) == 21 and len(cards) == 2:
            return 0

        if 11 in cards and sum(cards) >= 21:
            cards.remove(11)
            cards.append(1)

        return sum(cards)

    def compare(usr_score, comp_score):
        if usr_score == comp_score:
            return "Draw"
        elif comp_score == 0:
            return "Lose, opponent has Blackjack"
        elif usr_score == 0:
            return "Win, with Blackjack"
        elif usr_score > 21:
            return "Bust, you went over, Lose"
        elif comp_score > 21:
            return "Opponent went over, Win"
        elif usr_score > comp_score:
            return "Win"
        else:
            return "You lose"

    user_cards = []
    computer_cards = []

    computer_score = -1
    user_score = -1

    is_game_over = False

    for _ in range(2):
        new_card = deal_card()
        user_cards.append(new_card)
        computer_cards.append(new_card)

    while not is_game_over:
        user_score = calclulate_score(user_cards)
        computer_score = calclulate_score(computer_cards)
        print(f"Your cards: {user_cards}, current score: {user_score}")
        print(f"Computer's first card: {computer_cards[0]}")

        if user_score == 0 or computer_score == 0 or user_score > 21:
            is_game_over = True
        else:
            user_should_deal = input("Want deal? Y/N ->\n").lower()
            if user_should_deal == "y":
                user_cards.append(deal_card())
            else:
                is_game_over = True

    while computer_score != 0 and computer_score < 17:
        computer_cards.append(deal_card())
        computer_score = calclulate_score(computer_cards)

    print(f"Your final hand: {user_cards}, final score: {user_score}")
    print(f"Computer's final hand: {computer_cards}, final score: {computer_score}")
    print(compare(user_score, computer_score))


while input("Do you want to start over? Y/N ->\n").lower() == "y":
    print("\033c", end="")
    play_game()
