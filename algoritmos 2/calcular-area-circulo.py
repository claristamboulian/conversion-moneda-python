 # Paso 1: Solicitar al usuario que ingrese el radio del círculo.

radio = float(input("Por favor, ingrese el radio del círculo: ")) #casteamos el string a un float

# Paso 2: Calcular el área del círculo utilizando la formula area = pi * radio^2.

import math
area = math.pi * (radio**2)

# Paso 3: Mostrar al usuario el área calculada

print ("El área del círculo con radio", radio, "es:", area)
