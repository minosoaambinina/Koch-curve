import turtle

# Configuration de la fenêtre
screen = turtle.Screen()
screen.setup(width=600, height=600)

# Création du "stylo"
mon_dessin = turtle.Turtle()
mon_dessin.color("black")
mon_dessin.begin_fill()

mon_dessin.speed(0)

mon_dessin.penup()
mon_dessin.goto(-150, 0)
mon_dessin.pendown()

def dessiner(n,l):
	if n==0 :
		mon_dessin.forward(l)
	else :
		l = l/3
				
		dessiner(n-1, l)
		mon_dessin.left(60)
		
		dessiner(n-1, l)
		mon_dessin.right(120)
		
		dessiner(n-1, l)
		mon_dessin.left(60)
		
		dessiner(n-1, l)


dessiner(5, 300)

mon_dessin.hideturtle()

# Garde la fenêtre ouverte
turtle.done()
