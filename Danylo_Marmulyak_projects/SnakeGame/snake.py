from turtle import Turtle


STARTING_POSITIONS = [(-40,0), (-20,0), (0,0)]
MOVE_DIST = 20
UP = 90
DOWN = 270
RIGHT = 0
LEFT = 180
class Snake:
    def __init__(self):
        self.all_squares = []
        self.create_snake()
        self.move_snake()
        self.head = self.all_squares[0]


    def create_snake(self):
        for square in STARTING_POSITIONS:
            self.add_segment(square)

    def add_segment(self, square):
        sq = Turtle(shape="square")
        sq.pu()
        sq.color("white")
        sq.goto(square)
        self.all_squares.append(sq)

    def extend(self):
        self.add_segment(self.all_squares[-1].position())

    def move_snake(self):
        for sq_num in range(len(self.all_squares) - 1, 0, -1):
            new_x = self.all_squares[sq_num - 1].xcor()
            new_y = self.all_squares[sq_num - 1].ycor()
            self.all_squares[sq_num].goto(new_x, new_y)
        self.all_squares[0].fd(MOVE_DIST)

    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def dw(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)
    def rg(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)
    def lf(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def reset_pos(self):
        for sqr in self.all_squares:
            sqr.goto(1000,1000)
        self.all_squares.clear()
        self.create_snake()
        self.head = self.all_squares[0]
