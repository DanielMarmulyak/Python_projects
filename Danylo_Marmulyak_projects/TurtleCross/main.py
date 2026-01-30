import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

scr = Screen()

car_manager = CarManager()
scr.setup(width=600, height=600)
scr.tracer(0)
scr.listen()
t = Player()
scrb = Scoreboard()
scr.onkeypress(t.move_up, "Up")
scr.onkeypress(t.move_dw, "Down")


game_is_on = True
while game_is_on:
    time.sleep(0.1)
    scr.update()
    car_manager.create_car()
    car_manager.move_car()

    for car in car_manager.all_cars:
        if car.distance(t) < 20:
            t.reset_pos()
            scrb.game_over()
            game_is_on = False
    if t.is_that_fn_line():
        t.reset_pos()
        scrb.point()
        car_manager.speeding()









scr.exitonclick()