import turtle


screen = turtle.Screen()
screen.setup(900, 600)
screen.bgcolor("black")
screen.title("Cyberpunk Neon Grid")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()
turtle.colormode(255)

# NEON SUN
def neon_sun():
    t.penup()
    t.goto(0, -100)
    t.color(255, 70, 70)
    t.begin_fill()
    t.circle(140)
    t.end_fill()

    # horizontal scanlines
    for y in range(-20, 120, 15):
        t.penup()
        t.goto(-160, y)
        t.pendown()
        t.color(0, 0, 0)
        t.width(6)
        t.forward(320)

# NEON GRID
def neon_grid():
    t.width(2)

    # perspective effect by slanting lines
    for i in range(15):
        t.penup()
        t.goto(-500 + i*70, -200)
        t.pendown()
        t.color(150, 0, 255)
        t.goto(0, -350)
        t.goto(500 - i*70, -200)

    # horizontal glowing stripes
    y = -200
    spacing = 20
    for row in range(12):
        t.penup()
        t.goto(-500, y)
        t.pendown()
        t.color(120, 0, 255)
        t.forward(1000)
        y += spacing
        spacing *= 1.15  # perspective widening


# STAR FIELD
def stars():
    import random
    for _ in range(120):
        t.penup()
        x = random.randint(-450, 450)
        y = random.randint(-50, 250)
        size = random.choice([2, 3, 4])
        t.goto(x, y)
        brightness = random.randint(180, 255)
        t.dot(size, (brightness, brightness, brightness))

# DRAW EVERYTHING

stars()
neon_sun()
neon_grid()

turtle.done()
