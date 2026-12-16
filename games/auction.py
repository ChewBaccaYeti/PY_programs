from tabulate import tabulate


def find_highest_bid(bidding_dict):
    highest_bid = 0
    winner = ""

    for bidder in bidding_dict:
        bid_ammount = bidding_dict[bidder]

        if bid_ammount > highest_bid:
            highest_bid = bid_ammount
            winner = bidder

    print(f"Ther winner is {winner} with a bid in ${highest_bid}.")


def auction():

    bid_dict = {}

    continue_bidding = True

    while continue_bidding:
        user_name = input("Please, enter your name: \n").strip()
        user_bid = int(input("Please, enter your bid: \n$"))

        bid_dict[user_name] = user_bid

        should_continue = input("Are there any bidders? Yes/No(Y/N)\n").strip().lower()

        if should_continue in ("n", "no"):
            continue_bidding = False
            find_highest_bid(bid_dict)
        elif should_continue in ("y", "yes"):
            print("\033c", end="")  # clear the console

    print(tabulate(bid_dict.items(), headers=["Bidder", "Bid"], tablefmt="grid"))
    print(bid_dict)


if __name__ == "__main__":
    auction()
