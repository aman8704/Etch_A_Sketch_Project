import turtle

# STEP 1: Create turtle & screen
tim = turtle.Turtle()
screen = turtle.Screen()

# Stopping the circle
drawing_circle = False

screen.title("Etch-A-App")
tim.speed(0)
tim.shape("turtle")
tim.pensize(3)

# STEP 2: Movement functions
def move_forward():
    tim.forward(20)

def move_backward():
    tim.backward(20)

# STEP 3: Rotation functions
def rotate_clockwise():
    tim.right(15)

def rotate_anticlockwise():
    tim.left(15)

def start_circle():
    global drawing_circle
    tim.speed("fastest")
    drawing_circle = True
    while drawing_circle:
        tim.forward(1)
        tim.left(1)

def stop_circle():
    tim.speed("normal")
    global drawing_circle
    drawing_circle = False


# STEP 4: Color change functions
def red_color():
    tim.color("red")

def green_color():
    tim.color("green")

def blue_color():
    tim.color("blue")

def yellow_color():
    tim.color("yellow")


# STEP 5: Pen control
def pen_up():
    tim.penup()

def pen_down():
    tim.pendown()

# STEP 6: Clear screen
def clear_screen():
    tim.clear()
    tim.penup()
    tim.home()
    tim.pendown()

# STEP 7: Keyboard listening
screen.listen()

# STEP 8: Movement Keys
screen.onkey(move_forward, "Up")
screen.onkey(move_backward, "Down")
screen.onkey(rotate_anticlockwise, "Left")   # Anti-clockwise
screen.onkey(rotate_clockwise, "Right")       # Clockwise
screen.onkey(start_circle, "p")   # Start circle
screen.onkey(stop_circle, "s")    # Stop circle


# STEP 9: Color keys
screen.onkey(red_color, "r")
screen.onkey(green_color, "g")
screen.onkey(blue_color, "b")
screen.onkey(yellow_color, "y")


# STEP 10: Pen control keys
screen.onkey(pen_up, "u")
screen.onkey(pen_down, "d")


# Step 11: Clear key
screen.onkey(clear_screen, "c")

# STEP 12: Exit on click
screen.exitonclick()
