import turtle
import time
import random
from calendar import firstweekday

from Tools.scripts.pysource import walk_python_files

#Ekran
drawing_board=turtle.Screen()
drawing_board.bgcolor("light blue")
drawing_board.title("Catch The Turtle")


# Gezen kaplumbağa
kaplumbaga = turtle.Turtle()
kaplumbaga.shape("turtle")
kaplumbaga.color("green")
kaplumbaga.penup()
kaplumbaga.speed(20)


# Puan
score = 0

# Puan yazısı
score_turtle = turtle.Turtle()
score_turtle.hideturtle()
score_turtle.penup()
score_turtle.goto(0, 260)
score_turtle.write("Score: 0", align="center", font=("Arial", 28, "bold"))

# Puan güncelleme
def update_score():
    global score
    score += 1
    score_turtle.clear()
    score_turtle.write(f"Score: {score}", align="center", font=("Arial", 28, "bold"))

# Kaplumbağaya tıklanınca
def turtle_clicked(x, y):
    update_score()
    move_turtle()

# Kaplumbağayı random yere taşı
def move_turtle():
    x = random.randint(-200, 200)
    y = random.randint(-200, 200)
    kaplumbaga.goto(x, y)

# Tıklama bağlama
kaplumbaga.onclick(turtle_clicked)

# İlk konum
move_turtle()


# Yazı turtle'ı
yazi = turtle.Turtle()
yazi.hideturtle()
yazi.penup()
yazi.goto(0, 300)


#Sayaç
i = 31

while i > 0:
    i -= 1

    # Yazıyı güncelle
    yazi.clear()
    yazi.write(f"Kalan süre: {i}",
               align="center",
               font=("Arial", 28, "bold"))

    # Kaplumbağayı rastgele konuma götür
    x = random.randint(-400, 400)
    y = random.randint(-400, 400)
    kaplumbaga.goto(x, y)


    #Kaplumbağanın kaçar saniye arasında başka bir konuma geçeceğini gösterir
    time.sleep(1.2)


#Ekranın kapanmamasını sağlar
turtle.done()
