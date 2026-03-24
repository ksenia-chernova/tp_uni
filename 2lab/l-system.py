import turtle

def draw_ice_fractal(depth, total_length=1024):
    window = turtle.Screen()
    window.bgcolor("white")
    window.title(f"Ледяной фрактал (глубина: {depth})")

    t = turtle.Turtle()
    t.speed(0)
    t.penup()
    t.goto(-total_length/2, 0)
    t.pendown()

    def generate_l_system(depth):
        if depth == 0:
            return "F"
        
        axiom = "F"
        for _ in range(depth):
            new_axiom = ""
            for char in axiom:
                if char == 'F':
                    new_axiom += 'F-F+F-F+F-F'
                else:
                    new_axiom += char
            axiom = new_axiom
        return axiom
    
    def calculate_segment_lengths(total_length, depth):
        if depth == 0:
            return [total_length]

        stack = []
        lengths = []

        stack.append((depth, total_length))
        
        while stack:
            current_depth, current_length = stack.pop()
            
            if current_depth == 0:
                lengths.append(current_length)
                continue
            
            stack.append((current_depth - 1, current_length / 2))
            stack.append((current_depth - 1, current_length / 4))
            stack.append((current_depth - 1, current_length / 4))
            stack.append((current_depth - 1, current_length / 4))
            stack.append((current_depth - 1, current_length / 4))
            stack.append((current_depth - 1, current_length / 2))
        
        return lengths
    
    l_string = generate_l_system(depth)
    segment_lengths = calculate_segment_lengths(total_length, depth)
    
    length_index = 0
    for command in l_string:
        if command == 'F':
            t.forward(segment_lengths[length_index])
            length_index += 1
        elif command == '+':
            t.right(180)
        elif command == '-':
            t.left(120)
    
    t.hideturtle()
    window.exitonclick()

if __name__ == "__main__":
    draw_ice_fractal(3)