
#Estructuras de control condicionales 
# if, elif, else

# Quisieramos viajar internacionalmente


# Estructura de control: Bucles
# While (mientras... se cumpla una condición)


# Estructura de control: For

# Estructura de control: Manejo de errores
# Try except, finally

# Palabras clave edntro de las estructuras de control

# BREAK:

# CONTINUE
contador = 0

for i in range (10):
    if i % 2 == 0:
        continue 
    print (i) # comienza en 1, como 2 es divisible por 2 y el resto es cero, salta. Nos sirve para ver los numeros impares

for i in range (10):
    if i % 2 == 1:
        continue 
    print (i) # para ver los numeros pares

# Continue permite saltar lo que queda del bucle for

# PASS:

edad = 18

if edad > 18:
    print ("Puedes ingresar a esta institución")
elif edad ==18:
    pass # nos permite que este bloque de codigo no haga nada y no se rompa
else: 
    print ("No tienes edad suficiente para entrar aquī")