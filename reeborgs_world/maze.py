def turn_right():
    turn_left()
    turn_left()
    turn_left()


def on_route():
    if front_is_clear():
        move()
        print(True)
    else:
        print(False)

    if wall_in_front() and wall_on_right():
        turn_left()

    elif wall_in_front() and not wall_on_right():
        turn_right()


while not at_goal():
    on_route()
