# import colorgram
# colors = colorgram.extract('hirst.jpg', 30)
# rgb_colors = []
# for color in colors:
#     r = color.rgb.r
#     g = color.rgb.g
#     b = color.rgb.b
#     new_color= (r,g,b)
#     rgb_colors.append(new_color)
#
# print(rgb_colors)

color_list = [(198, 13, 32), (248, 236, 25), (40, 76, 188), (39, 216, 69), (238, 227, 5), (227, 159, 49), (29, 40, 154), (212, 76, 15), (17, 153, 17), (241, 36, 161), (195, 16, 12), (223, 21, 120), (68, 10, 31), (61, 15, 8), (223, 141, 206), (11, 97, 62), (219, 159, 11), (54, 209, 229), (19, 21, 49), (238, 157, 216), (79, 74, 212), (10, 228, 238), (73, 212, 168), (93, 233, 198), (65, 231, 239), (217, 88, 51)]
import random
from turtle import Turtle, Screen, colormode
t = Turtle()
screen = Screen()
colormode(255)
t.penup()
t.hideturtle()
t.goto(-200,-200)
t.pendown()
number_of_dots = 101
t.speed("fastest")
for dot_count in range(1, number_of_dots):
    t.dot(20, random.choice(color_list))
    t.penup()
    t.fd(50)
    t.pd()
    if dot_count % 10 == 0:
        t.pu()
        t.left(90)
        t.fd(50)
        t.left(90)
        t.fd(500)
        t.left(180)








screen.exitonclick()





