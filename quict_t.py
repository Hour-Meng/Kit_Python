import turtle as t

draw_star = t.Turtle()
draw_star.begin_fill()
draw_star.fillcolor("yellow")

for _ in range(5):
    draw_star.forward(100)
    draw_star.left(144)

draw_star.end_fill()

t.done()