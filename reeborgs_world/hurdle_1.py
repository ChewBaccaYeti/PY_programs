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


for step in range(6):
    route()
