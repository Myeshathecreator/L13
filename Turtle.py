import turtle
turtle.Screen().bgcolor("#B9E821")
turtle.Screen().setup(500,500)         

poly=turtle.Turtle()

num_sides=int(input("Enter a number of sides: "))
s_l=int(input("Enter length of sides: "))
ang=360.0/num_sides

for i in range(num_sides):
    poly.forward(s_l)
    poly.right(ang)

turtle.done()    