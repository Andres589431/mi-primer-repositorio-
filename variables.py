#esto es un comentario de una sola linea
"""esto es un comentario de
varias lineas"""

#inicializando variables
nombre="Andres"
edad=13
estado=True
nota=5.0

#mostrar el contenido de las variables print()
print(nombre)
print(edad)    
print(estado)
print(nota)

#que tipo de dato contiene cada variable.
print(type(nombre))
print(type(edad))
print(type(estado))
print(type(nota))

#vamos a utilizar la funcion input paranrecoger datos por medio del teclado.
nombre=input("¿Como te llamas? ")
edad=input("¿Que edad tienes? ")
estado=input("¿En que estado te encuentras? ")
nota=input("Cual es tu nota? ")

#para visualizar que guardamos en las variables anteriores
print("Hola,",nombre,"un gusto conocerte")
print("Tu edad es:",edad)    
print("Tu estado es:",estado)
print("Tu nota es:",nota)
