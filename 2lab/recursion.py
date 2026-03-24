import turtle

def draw_ice_fractal(depth, total_length=1024):
    window = turtle.Screen()
    window.bgcolor("white")
    window.title(f"Ледяной фрактал (глубина: {depth})")

    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    t.penup()
    t.goto(-total_length/2, 0)
    t.pendown()

    def draw_recursive(current_depth, length):
        if current_depth == 0:
            t.forward(length)
            return

        draw_recursive(current_depth - 1, length / 2)
        t.left(120)
        
        draw_recursive(current_depth - 1, length / 4)
        t.right(180)
        
        draw_recursive(current_depth - 1, length / 4)
        t.left(120)
        
        draw_recursive(current_depth - 1, length / 4)
        t.right(180)
        
        draw_recursive(current_depth - 1, length / 4)
        t.left(120)
        
        draw_recursive(current_depth - 1, length / 2)

    draw_recursive(depth, total_length)
    
    t.hideturtle()
    window.exitonclick()

if __name__ == "__main__":
    draw_ice_fractal(2)