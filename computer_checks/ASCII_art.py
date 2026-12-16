from art import text2art


def ASCII_art():
    text = input("What's on your mind? ")

    result = text2art(text)
    print(result)

    with open("ACSII_art.txt", "a") as f:
        print(result, file=f)


if __name__ == "__main__":
    ASCII_art()
