import turtle

wn = turtle.Screen()
wn.bgcolor('black')


def drawCircles(t, size, count, shrink):
    for i in range(count):
        t.circle(size)
        size = size - shrink


def drawSpecial(t, size, repeat, count, shrink):
    for i in range(repeat):
        drawCircles(t, size, count, shrink)
        t.right(360 / repeat)


# (colour, number of circles in each petal, how much each circle shrinks)
layers = [
    ('white', 10, 4),
    ('yellow', 4, 10),
    ('blue', 4, 5),
    ('orange', 4, 19),
    ('pink', 4, 20),
]

for colour, count, shrink in layers:
    pen = turtle.Turtle()
    pen.speed(0)
    pen.color(colour)
    drawSpecial(pen, 100, 10, count, shrink)

turtle.done()