# Créé par NSI, le 06/01/2025 en Python 3.7
from turtle import *
from math import *
from random import *

title("Fractale d'une hélice")


couleur = ['#F08080','#E0FFFF','#F5F5DC','#A52A2A','#CD7F32','#4B0082','#808000','#40E0D0','#E6E6FA','#FF7F50','#FA8072',
           '#9370DB','#32CD32','#008080','#D8BFD8','#ADD8E6','#FFFFE0','#90EE90','#A9A9A9','#D3D3D3']
couleurs= ['#000000','#FFFFFF','#FF0000','#008000','#0000FF','#FFFF00','#00FFFF','#FF00FF','#808080','#FFC0CB','#FFA500',
            '#800080','#A52A2A','#C0C0C0','#FFD700','#000080','#87CEEB','#006400','#800000','#ADD8E6','#FFFFE0','#90EE90']


def dessiner_helices(taille):
    if taille <= 10:
        return
    c = choice(couleurs)
    b = choice(couleur)
    speed(10)
    couleurs.remove(c)
    fillcolor(c)
    begin_fill()
    hideturtle()
    for i in range(4):
        pensize(2)
        forward(taille)
        left(90)
        forward(taille)
        left(135)
        forward(taille * 1.4133333333333333)
        left(45)
    end_fill()
    taille = taille / 1.2
    couleur.remove(b)
    fillcolor(b)
    begin_fill()
    for i in range(4):
        forward(taille)
        right(90)
        forward(taille)
        right(135)
        forward(taille * 1.4133333333333333)
        right(45)
    end_fill()
    dessiner_helices(taille / 1.2)




dessiner_helices(1000)
done()
