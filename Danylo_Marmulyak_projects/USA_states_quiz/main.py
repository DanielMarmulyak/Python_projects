import turtle
import pandas

screen = turtle.Screen()
screen.title("USA statements game")

image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

data = pandas.read_csv("50_states.csv")
all_states = data.state.to_list()
guessed_states = []

while len(guessed_states) < 50:

    answer_state = screen.textinput("Guess the states",
                                    f"Guess another state: {len(guessed_states)}/50").title()


    if answer_state in all_states:

        guessed_states.append(answer_state)
        t = turtle.Turtle()
        t.hideturtle()
        t.pu()
        data_state = data[data.state == answer_state]
        t.goto(data_state.x.item(), data_state.y.item())
        t.write(answer_state)
    else:
        answer_state = screen.textinput("Guess the states", f"Guess another state: {len(guessed_states)}/50")

    if answer_state == "exit":
        missing_states = [state for state in all_states if state not in guessed_states]
        new_data = pandas.DataFrame(missing_states)
        new_data.to_csv("states_to_learn.csv")

        break






screen.exitonclick()














