from tkinter import *
import math
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#DC143C"
GREEN = "#9bdeac"
YELLOW = "#FFD93D"
BLACK = "#000000"
BLUE = "#1055C9"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
timer = None

# ---------------------------- TIMER RESET ------------------------------- # 
def reset_timer():
    global reps
    window.after_cancel(timer)
    label.config(text="TIMER", fg=YELLOW)
    canvas.itemconfig(text_timer, text= "00:00")
    text_checkmark.config(text="")
    reps = 0
# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    global reps
    reps += 1
    work_sec = WORK_MIN * 60
    short_break_sec = SHORT_BREAK_MIN * 60
    long_break_sec = LONG_BREAK_MIN * 60

    if reps % 8 == 0:
        count_down(long_break_sec)
        label.config(text="LONG BREAK", fg=RED)
    elif reps % 2 == 0:
        count_down(short_break_sec)
        label.config(text="SHORT BREAK", fg=BLUE)
    else:
        count_down(work_sec)
        label.config(text="WORK", fg=YELLOW)

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def count_down(count):
    count_min = math.floor(count / 60)
    count_sec = count % 60
    if count_sec < 10:
        count_sec = f"0{count_sec}"

    canvas.itemconfig(text_timer, text=f"{count_min}:{count_sec}")
    if count > 0:
        global timer
        timer = window.after(1000, count_down, count - 1)
    else:
        start_timer()
        marks = ""
        work_session = math.floor(reps/2)
        for _ in range(work_session):
            marks += "✔"
        text_checkmark.config(text=marks)

# ---------------------------- UI SETUP ------------------------------- #
# Creating window
window = Tk()
window.title("Pomodoro")
window.config(padx= 100, pady=50, bg=BLACK)
# Creating canvas
canvas = Canvas(width=202, height=224, bg=BLACK, highlightthickness= 0)
tomato_img = PhotoImage(file="tomato.png")
canvas.create_image(102, 112, image= tomato_img)
text_timer = canvas.create_text(102, 130, text="00:00", fill= "white", font=(FONT_NAME, 35, "bold") )
canvas.grid(column=1, row=1)
# Creating all staff to use

label = Label(text="TIMER", font=(FONT_NAME, 45, "bold"), fg=YELLOW, bg=BLACK, highlightthickness=0)
label.grid(column=1, row= 0)

button1 = Button(text="start", highlightthickness=0, command=start_timer)
button1.grid(column=0, row=2)

button2 = Button(text="reset", highlightthickness=0, command=reset_timer)
button2.grid(column=2, row=2)

text_checkmark = Label(font=(FONT_NAME, 12, "bold"), fg=YELLOW, bg=BLACK, highlightthickness=0)
text_checkmark.grid(column=1,row= 3)

window.mainloop()