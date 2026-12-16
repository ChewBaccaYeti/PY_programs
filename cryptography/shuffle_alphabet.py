import random
import string


def shuffle_aplha():
    bucket = []
    upper_chars = []
    lower_chars = []

    alphabet = string.ascii_letters

    for char in alphabet:
        bucket.append(char)

    random.shuffle(bucket)

    for char in bucket:
        if char == char.upper():
            upper_chars.append(char)
            random.shuffle(upper_chars)
        else:
            lower_chars.append(char)
            random.shuffle(lower_chars)

    print(bucket)
    print(upper_chars)
    print(lower_chars)


if __name__ == "__main__":
    shuffle_aplha()
