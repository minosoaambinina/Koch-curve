import turtle

# Configuration de la fenêtre
screen = turtle.Screen()
screen.setup(width=600, height=600)

# Création du "stylo"
mon_dessin = turtle.Turtle()
mon_dessin.color("black")
mon_dessin.begin_fill()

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

# Garde la fenêtre ouverte
turtle.done()
