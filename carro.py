
import turtle
import time

# Criando a janela
screen = turtle.Screen()
screen.title("My first car")
screen.bgcolor("gray")
screen.setup(width=800, height=400)
screen.tracer(0)

# Criando a estrada
road = turtle.Turtle()
road.hideturtle()
road.penup()
road.goto(-400, -130)
road.pendown()
road.color("black")
road.pensize(5)
road.forward(800)

# Criando o carro
car = turtle.Turtle()
car.shape("square")
car.color("purple")
car.shapesize(stretch_wid=1.3, stretch_len=3)
car.penup()
car.goto(-300, -80)

# Criando as rodas
wheel1 = turtle.Turtle()
wheel2 = turtle.Turtle()

for wheel in [wheel1, wheel2]:
    wheel.shape("circle")
    wheel.color("black")
    wheel.shapesize(1.8, 1.8)
    wheel.penup()

# Criando os raios
spoke1 = turtle.Turtle()
spoke2 = turtle.Turtle()

for spoke in [spoke1, spoke2]:
    spoke.hideturtle()
    spoke.speed(0)
    spoke.color("white")
    spoke.pensize(3)
    spoke.penup()

# Variáveis
x = -300
angle = 0

# Função para desenhar os raios
def draw_spokes(spoke, x, y, angle):
    spoke.clear()

    for i in range(4):
        spoke.penup()
        spoke.goto(x, y)
        spoke.setheading(angle + i * 90)
        spoke.pendown()
        spoke.forward(13)
        spoke.penup()

# Animação
while True:
    x += 5
    angle -= 30

    car.goto(x, -80)

    wheel1.goto(x - 40, -110)
    wheel2.goto(x + 40, -110)

    draw_spokes(spoke1, x - 40, -110, angle)
    draw_spokes(spoke2, x + 40, -110, angle)

    if x > 350:
        x = -350

    screen.update()
    time.sleep(0.02)
