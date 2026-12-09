#Vamos a averiguar el número mayor y menor entre 3 opciones que no de el operador

#Pregunto el nombre del jugador
nombre= input(str("Hola, Bienvenid@: ¿Cuál es tu nombre? --> "))
print("Bienvenid@ "+nombre)

#Explico el juego
print("VAmos a jugar a un juego sencillo. Tienes que darme 3 números entre 1 y 100 ")
print("y yo te diré cual es el mayor y el menor de esos números")

#Pido los 3 numeros
num1=int(input("Dime el primer número, por favor --> "))
num2=int(input("Muy Bien. Ahroa dime el segundo, por favor --> "))
num3=int(input("Perfecto, Por último dime el tercer número --> "))

#averiguo el mayor y el menor
mayor=str(max(num1, num2, num3))
menor=str(min(num1, num2, num3))

#muestro los resultados

print("Una vez comnprobados los numeros, el mayor es "+mayor)
print("y el número menor de los tres es "+menor)
print("Gracias por participar")