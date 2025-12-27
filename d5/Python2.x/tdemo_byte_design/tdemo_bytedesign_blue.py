#!/usr/bin/python
"""
turtle-example-suite:

        tdemo_bytedesign_blue.py

tdemo_bytedesign_fast is an accelerated version
of the example: tdemo_bytedesign_slow.py

The statement

Screen().tracer(False, 0)

in line 147 turns animation off.

In this verson screen-updates are accomplished
by calling the Screen-object's update() method
in lines 61, 78 and 102.
"""

from time import clock
from turtle import Screen, Turtle


# wrapper for any additional drawing routines
# that need to know about each other
class Designer(Turtle):
    def design(self, homePos, scale) -> None:
        self.up()
        for _i in range(5):
            self.forward(64.65 * scale)
            self.down()
            self.wheel(self.position(), scale)
            self.up()
            self.backward(64.65 * scale)
            self.right(72)
        self.up()
        self.goto(homePos)
        self.right(36)
        self.forward(24.5 * scale)
        self.right(198)
        self.down()
        self.centerpiece(46 * scale, 143.4, scale)

    def wheel(self, initpos, scale) -> None:
        self.right(54)
        for _i in range(4):
            self.pentpiece(initpos, scale)
        self.down()
        self.left(36)
        for _i in range(5):
            self.tripiece(initpos, scale)
        self.left(36)
        for _i in range(5):
            self.down()
            self.right(72)
            self.forward(28 * scale)
            self.up()
            self.backward(28 * scale)
        self.left(54)
        Screen().update()

    def tripiece(self, initpos, scale) -> None:
        oldh = self.heading()
        self.down()
        self.backward(2.5 * scale)
        self.tripolyr(31.5 * scale, scale)
        self.up()
        self.goto(initpos)
        self.setheading(oldh)
        self.down()
        self.backward(2.5 * scale)
        self.tripolyl(31.5 * scale, scale)
        self.up()
        self.goto(initpos)
        self.setheading(oldh)
        self.left(72)
        Screen().update()

    def pentpiece(self, initpos, scale) -> None:
        oldh = self.heading()
        self.up()
        self.forward(29 * scale)
        self.down()
        for _i in range(5):
            self.forward(18 * scale)
            self.right(72)
        self.pentr(18 * scale, 75, scale)
        self.up()
        self.goto(initpos)
        self.setheading(oldh)
        self.forward(29 * scale)
        self.down()
        for _i in range(5):
            self.forward(18 * scale)
            self.right(72)
        self.pentl(18 * scale, 75, scale)
        self.up()
        self.goto(initpos)
        self.setheading(oldh)
        self.left(72)
        Screen().update()

    def pentl(self, side, ang, scale) -> None:
        if side < (2 * scale):
            return
        self.forward(side)
        self.left(ang)
        self.pentl(side - (0.38 * scale), ang, scale)

    def pentr(self, side, ang, scale) -> None:
        if side < (2 * scale):
            return
        self.forward(side)
        self.right(ang)
        self.pentr(side - (0.38 * scale), ang, scale)

    def tripolyr(self, side, scale) -> None:
        if side < (4 * scale):
            return
        self.forward(side)
        self.right(111)
        self.forward(side / 1.78)
        self.right(111)
        self.forward(side / 1.3)
        self.right(146)
        self.tripolyr(side * 0.75, scale)

    def tripolyl(self, side, scale) -> None:
        if side < (4 * scale):
            return
        self.forward(side)
        self.left(111)
        self.forward(side / 1.78)
        self.left(111)
        self.forward(side / 1.3)
        self.left(146)
        self.tripolyl(side * 0.75, scale)

    def centerpiece(self, s, a, scale) -> None:
        self.forward(s)
        self.left(a)
        if s < (7.5 * scale):
            return
        self.centerpiece(s - (1.2 * scale), a, scale)


def main() -> str:
    t = Designer()
    t.speed(0)
    t.pencolor('blue')
    t.hideturtle()
    at = clock()
    Screen().tracer(False, 0)
    t.design(t.position(), 2)
    Screen().tracer(True)
    et = clock()
    return 'runtime: %.2f sec.' % (et - at)


if __name__ == '__main__':
    msg = main()
    print(msg)
    Screen().mainloop()
