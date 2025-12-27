from turtle import *

state = {'turn': 0}


def spinner() -> None:
    clear()
    angle = state['turn'] / 10
    right(angle)
    forward(100)
    dot(120, 'black')
    back(100)
    right(120)
    forward(100)
    dot(120, 'green')
    back(100)
    right(120)
    forward(100)
    dot(120, 'gray')
    back(100)
    right(120)
    update()


def animate() -> None:
    if state['turn'] > 0:
        state['turn'] -= 1

    spinner()
    ontimer(animate, 20)


def flick() -> None:
    state['turn'] += 10


setup(420, 420, 370, 0)
hideturtle()
tracer(False)
width(20)
onkey(flick, 'space')
listen()
animate()
done()
