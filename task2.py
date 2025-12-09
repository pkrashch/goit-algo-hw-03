import turtle
import sys

# Set a higher recursion limit for Python to prevent a RecursionError when drawing high-order fractals.
sys.setrecursionlimit(3000) 

def koch_curve(t: turtle.Turtle, order: int, size: float):
    """
    Recursive function to draw a single Koch Curve.
    """
    # Base Case: Stop the recursion when the order reaches 0.
    # The Koch curve is just a straight line at this point.
    if order == 0:
        t.forward(size)
    else:
        # Recursive Step: Divide the current line segment into 4 smaller segments (L/3).
        # Calculate size and order for the next recursive step
        new_size = size / 3.0
        new_order = order - 1

        # The basic structure for the Koch Curve replacement rule:
        # Segment (L/3) -> Left 60 -> Segment (L/3) -> Right 120 -> Segment (L/3) -> Left 60 -> Segment (L/3)

        # 1. Draw the first third of the segment
        koch_curve(t, new_order, new_size)
        
        # 2. Turn left 60 degrees (start of the peak)
        t.left(60)
        koch_curve(t, new_order, new_size)
        
        # 3. Turn right 120 degrees (center of the peak)
        t.right(120)
        koch_curve(t, new_order, new_size)
        
        # 4. Turn left 60 degrees (end of the peak)
        t.left(60)
        koch_curve(t, new_order, new_size)

def koch_snowflake(t: turtle.Turtle, order: int, size: float):
    """
    Draws the complete Koch Snowflake fractal, which consists of three Koch Curves.
    """
    # Draw the three sides of the equilateral triangle
    for _ in range(3):
        # Draw one side (which is a full Koch Curve)
        koch_curve(t, order, size)
        
        # Turn 120 degrees right to start the next side
        t.right(120)

def main():
    # --- Screen Setup ---
    screen = turtle.Screen()
    screen.setup(width=800, height=800)
    screen.title("Koch Snowflake Fractal")
    
    # --- Turtle Setup ---
    t = turtle.Turtle()
    t.speed(0) # Max drawing speed
    t.hideturtle() # Hide the turtle icon
    t.color("blue")
    
    initial_size = 300
    
    # Move to the starting position to center the snowflake
    t.penup()
    # Move to a calculated starting point (using sqrt(3)/2 for triangle height)
    t.goto(-initial_size / 2, initial_size / 2 / 1.732) 
    t.pendown()

    # --- User Input Handling ---
    while True:
        try:
            # Prompt the user for the recursion level
            user_input = screen.textinput("Recursion Level", "Enter the level of recursion (e.g., 1-6):")
            
            if user_input is None: # User pressed Cancel
                sys.exit(0)
                
            order = int(user_input)
            # Limit the recursion level to prevent very long execution times
            if 0 <= order <= 6: 
                break
            else:
                print("Please enter an integer between 0 and 6.")
        except ValueError:
            print("Invalid input. Please enter an integer.")
            
    print(f"Drawing Koch Snowflake, recursion level: {order}")

    # --- Fractal Generation ---
    koch_snowflake(t, order, initial_size)

    # Keep the window open until clicked
    screen.exitonclick()

if __name__ == "__main__":
    main()