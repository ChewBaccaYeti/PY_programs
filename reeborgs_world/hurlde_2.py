def up():
    turn_left()
    move()


def right():
    turn_left()
    turn_left()
    turn_left()
    move()


def down():
    turn_left()
    turn_left()
    turn_left()
    move()


def route():
    move()
    up()
    right()
    down()
    turn_left()


# while not at_goal:
#     route()
num_of_hurdles = 6
while num_of_hurdles > 0:
    num_of_hurdles -= 1
    route()
    if at_goal():
        break
