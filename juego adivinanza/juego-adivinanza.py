import random

numero_secreto = random.randint(0,100)
cant_intentos = 0
cant_max_intentos = 5
adivinado = False 

print ("¡Bienvenido al juego de adivinar el número secreto!")

while not adivinado:
    if not cant_intentos < cant_max_intentos:
        print ('Game Over. No has podeido adivinar dentro de los 5 intentos')
        break

    entrada = input("Introduce un número del 1 al 99: ") # TODO: convertir a número
    numero = int(entrada)

    if numero == numero_secreto:
        print("¡Felicitaciones, has adivinado el numero secreto!")
        adivinado = True
    elif numero < numero_secreto:
        print ("El numero es mayor al ingresado")
    else:
        print ("El numero es menor al ingresado")

