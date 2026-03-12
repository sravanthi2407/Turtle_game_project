import random
from turtle import Turtle, Screen
WIDTH, HEIGHT = 500, 500
color_list = ["red","green","pink","yellow","black","brown","blue","orange","cyan","lightyellow"]
def no_of_turtle():
    while True:
        count = input("How many Turtles you want to participate in the Race (2-10): ")
        if count.isdigit():
            count = int(count)
        else:
            print("Please enter a numeric value between 2 to 10.")
            continue
        if 2 <= count <= 10:
            return count
        else:
            print("Input is not in given range... try again!!")
turtles = no_of_turtle()
available_colors = color_list[:turtles]
print("Available turtle colors:", ", ".join(available_colors))
while True:
    user_bet = input("Which turtle will win? Enter a color: ").lower()
    if user_bet in available_colors:
        break
    else:
        print("Please choose a color from the available list.")
s1 = Screen()
s1.setup(WIDTH, HEIGHT)
s1.title("Turtle Racing Game")
s1.tracer(0)
finish = Turtle()
finish.hideturtle()
finish.penup()
finish.goto(-WIDTH//2, HEIGHT//2 - 40)
finish.pendown()
finish.forward(WIDTH)
track = Turtle()
track.hideturtle()
track.penup()
for x in range(-WIDTH//2, WIDTH//2, 50):
    track.goto(x, HEIGHT//2 - 40)
    track.pendown()
    track.forward(25)
    track.penup()
x_spacing = WIDTH // (turtles + 1)
turtle_list = []
for i in range(1, turtles + 1):
    new_turtle = Turtle()
    new_turtle.shape("turtle")
    new_turtle.left(90)
    new_turtle.color(color_list[i - 1])
    new_turtle.penup()
    new_turtle.goto(-WIDTH//2 + (i * x_spacing), -HEIGHT//2 + 20)
    turtle_list.append(new_turtle)
winner_writer = Turtle()
winner_writer.hideturtle()
winner_writer.penup()
def race():
    is_race_on = True
    while is_race_on:
        for t in turtle_list:
            distance = random.randrange(5, 20)
            t.forward(distance)
            x, y = t.pos()
            if y >= HEIGHT//2 - 40:
                winner = t.pencolor()
                winner_writer.goto(0,0)
                winner_writer.write(f"{winner.upper()} TURTLE WINS!", align="center", font=("Arial",20,"bold"))
                print(f"The winner is {winner} turtle")
                if winner == user_bet:
                    print("You won the bet!")
                else:
                    print("You lost the bet!")
                is_race_on = False
                break
        s1.update()
race()
s1.exitonclick()