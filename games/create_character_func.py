def create_character(name, stength, intelligence, charisma):
    full_dot = "●"
    empty_dot = "○"

    if not isinstance(name, str):
        return "The character name should be a string"

    if name == "":
        return "The character should have a name"
    elif len(name) > 10:
        return "The character name is too long"
    elif " " in name:
        return "The character name should not contain spaces"

    if (
        not isinstance(stength, int)
        or not isinstance(intelligence, int)
        or not isinstance(charisma, int)
    ):
        return "All stats should be integers"

    if stength < 1 or intelligence < 1 or charisma < 1:
        return "All stats should be no less than 1"
    elif stength > 4 or intelligence > 4 or charisma > 4:
        return "All stats should be no more than 4"

    if (stength + intelligence + charisma) != 7:
        return "The character should start with 7 points"

    STR = full_dot * stength
    INT = full_dot * intelligence
    CHA = full_dot * charisma
    no_STR = empty_dot * (10 - stength)
    no_INT = empty_dot * (10 - intelligence)
    no_CHA = empty_dot * (10 - charisma)

    return f"{name}\nSTR {STR}{no_STR}\nINT {INT}{no_INT}\nCHA {CHA}{no_CHA}"


create_character("Labubu", 1, 4, 2)
