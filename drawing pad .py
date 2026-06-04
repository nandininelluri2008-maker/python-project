from tkinter import *

# Create window
root = Tk()
root.title("Drawing Pad")
root.geometry("600x400")

# Create canvas
canvas = Canvas(root, bg="white", width=600, height=400)
canvas.pack()

# Variables to store previous mouse position
last_x, last_y = None, None

# Function to draw on canvas
def draw(event):
    global last_x, last_y

    if last_x is not None and last_y is not None:
        canvas.create_line(last_x, last_y,
                           event.x, event.y,
                           fill="black", width=2)

    last_x = event.x
    last_y = event.y

# Function when mouse button is released
def reset(event):
    global last_x, last_y
    last_x, last_y = None, None

# Bind mouse events
canvas.bind("<B1-Motion>", draw)   # Draw while moving mouse with left button pressed
canvas.bind("<ButtonRelease-1>", reset)

root.mainloop()