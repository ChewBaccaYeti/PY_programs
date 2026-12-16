import string


def ceasor_cipher():

    alphabet = string.ascii_letters
    user_text = input("Enter the text: \n").strip().lower()
    command = (
        input("Enter operation command: e.g. Encrypt/Decrypt, Encode/Decode, (E/D) \n")
        .strip()
        .upper()
    )
    shift = int(input("Enter shift number: \n"))

    lower_alpha = []
    upper_alpha = []

    for char in alphabet:
        if char == char.lower():
            lower_alpha.append(char)
        else:
            upper_alpha.append(char)

    def encrypt(original_text, shift_amount):

        cipher_text = ""

        if not isinstance(shift_amount, int) or isinstance(shift_amount, bool):
            return "Shift must be an integer value."

        for char in original_text:
            shifted_position = lower_alpha.index(char) + shift_amount

            if shift_amount < 1 or shift_amount > 25:
                return "Shift must be an integer between 1 and 25."

            shifted_position %= len(lower_alpha)  # 0-25
            cipher_text += lower_alpha[shifted_position]

        return cipher_text

    def decrypt(original_text, shift_amount):

        decipher_text = ""
        for char in original_text:
            shifted_position = lower_alpha.index(char) - shift_amount

            shifted_position %= len(lower_alpha)
            decipher_text += lower_alpha[shifted_position]

        print(decipher_text)
        return decipher_text

    while command not in ("E", "D", "ENCODE", "DECODE", "ENCRYPT", "DECRYPT"):
        command = (
            input(
                "Enter operation command: e.g. Encrypt/Decrypt, Encode/Decode, (E/D) \n"
            )
            .strip()
            .upper()
        )
    if command in ("E", "ENCODE", "ENCRYPT"):
        print(encrypt(original_text=user_text, shift_amount=shift))
    elif command == "D" or command == "Decode" or command == "Decrypt":
        decrypt(original_text=user_text, shift_amount=shift)
    else:
        print("Please, provide correct operation command.")


if __name__ == "__main__":
    ceasor_cipher()
