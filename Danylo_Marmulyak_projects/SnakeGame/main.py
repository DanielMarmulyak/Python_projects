from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Scrbrd
import time

scr = Screen()
scoreboard = Scrbrd()

scr.setup(width=800, height=800)
scr.bgcolor("black")
scr.title("Snake Game")
scr.tracer(0)

snake = Snake()
food = Food()

scr.listen()
scr.onkey(snake.up, "Up")
scr.onkey(snake.dw,"Down")
scr.onkey(snake.rg,"Right")
scr.onkey(snake.lf,"Left")

is_game_on = True
while is_game_on:
    scr.update()
    time.sleep(0.1)
    snake.move_snake()

    if snake.head.distance(food) < 15:
        food.refresh()
        snake.extend()
        scoreboard.increase_score()

    if snake.head.xcor() > 380 or snake.head.xcor() < -380 or snake.head.ycor() > 380 or snake.head.ycor() < -380:
        snake.reset_pos()
        scoreboard.reset()

    for square in snake.all_squares[1:]:
        if snake.head.distance(square) < 10:
            snake.reset_pos()
            scoreboard.reset()


























scr.exitonclick()