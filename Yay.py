import turtle
import math
import time

# ---------------------------
# SCREEN CONFIGURATION
# ---------------------------
screen = turtle.Screen()
screen.setup(width=800, height=800)
screen.title("Satisfying Rainbow Rings")
screen.bgcolor("black")  # Black makes rainbow colors pop intensely
screen.tracer(0)         # Turns off automatic screen updates for ultra-smooth rendering

# ---------------------------
# TURTLE CONFIGURATION
# ---------------------------
artist = turtle.Turtle()
artist.hideturtle()
artist.speed(0)
artist.pensize(3)

# Enable RGB color scaling from 0 to 255
turtle.colormode(255)

# ---------------------------
# ANIMATION LOOP
# ---------------------------
frame = 0

try:
    while True:
        # Clear the previous frame completely
        artist.clear()
        
        # Draw a cluster of concentric rings
        # Lowering the step size (e.g., 8) adds more rings for higher density
        for radius in range(20, 350, 10):
            
            # Use Sine waves based on frame and radius to smoothly cycle RGB colors
            # Multiplying by 128 shifts the wave, adding 127 keeps values between 0-255
            r = int(math.sin(frame * 0.05 + radius * 0.02) * 127 + 128)
            g = int(math.sin(frame * 0.05 + radius * 0.02 + 2) * 127 + 128)
            b = int(math.sin(frame * 0.05 + radius * 0.02 + 4) * 127 + 128)
            
            # Dynamically adjust ring position to make them breathe/pulsate
            # Comment this out if you prefer perfectly static centers
            offset = math.sin(frame * 0.03 + radius * 0.01) * 15
            
            # Position the turtle to draw the ring safely without leaving trail lines
            artist.penup()
            artist.goto(0, -radius + offset)
            artist.pendown()
            
            # Set the calculated rainbow color and paint the ring
            artist.pencolor((r, g, b))
            artist.circle(radius)
            
        # Push the drawn canvas objects to the screen all at once
        screen.update()
        
        # Advance the animation state and introduce a minor delay for pacing
        frame += 1
        time.sleep(0.01)

except turtle.Terminated:
    print("Animation window closed cleanly.")
