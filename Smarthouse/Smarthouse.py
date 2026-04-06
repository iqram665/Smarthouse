import turtle

#SCREEN SETUP
screen = turtle.Screen()
screen.setup(width=800, height=700)
screen.title("Iqram's 8 Room Dream House Project")
screen.bgcolor("black")

t = turtle.Turtle()
t.speed(0)

# RECTANGLE DRAWING FUNCTION
def draw_rect(x, y, w, h, color):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()
    t.fillcolor(color)
    t.begin_fill()
    for _ in range(2):
        t.forward(w)
        t.left(90)
        t.forward(h)
        t.left(90)
    t.end_fill()

# ১. Bottom part(Base/Ground)
draw_rect(-400, -350, 800, 200, "#81ca3e")

# ২. Main house (Size reduced and moved down)
# x = -250, y = -150 (Previously -100), width = 500, height = 300
draw_rect(-250, -150, 500, 300, "#fbef8c")

# ৩. ROOF (Roof)
t.penup()
t.goto(-280, 150)
t.pendown()
t.fillcolor("#db6060")
t.begin_fill()
t.goto(0, 250)    # Roof peak
t.goto(280, 150)
t.goto(-280, 150)
t.end_fill()

# ৪. WINDOWS (Windows)
window_pos = [
    (-200, 50), ( -80, 50), (40, 50), (160, 50),   # Top row
    (-200, -80), (-80, -80), (40, -80), (160, -80) # Bottom row
]

for x, y in window_pos:
    # The white part of the window
    draw_rect(x, y, 50, 50, "white")
    # The grid/frame of the window
    t.color("black")
    t.penup()
    t.goto(x + 25, y)
    t.pendown()
    t.goto(x + 25, y + 50) # Vertical line
    t.penup()
    t.goto(x, y + 25)
    t.pendown()
    t.goto(x + 50, y + 25) # Horizontal line

# ৫.DOOR
draw_rect(-25, -150, 50, 80, "#b85a3e")

# ৬. PLANT (LEFT SIDE)
def draw_tree(x, y):
    draw_rect(x, y, 15, 40, "#4e342e") # STEAM
    t.penup()
    t.goto(x + 7, y + 40)
    t.pendown()
    t.fillcolor("#2e7d32")
    t.begin_fill()
    t.circle(20) # leaf
    t.end_fill()

# Draw trees on both sides of the house
for i in range(3):
    draw_tree(-350 + (i * 40), -180)
    draw_tree(280 + (i * 40), -180)

t.hideturtle()
turtle.done()