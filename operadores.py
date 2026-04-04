
# OPERADORES DE COMPARACIÓN

# No es lo mismo usar el = para asignar que dos =
# == nos va a servir para comparar igualdad
# ! es la negación (ampliaremos)
# != nos sirve para comparar diferencias
# > mayor
# < menor
# >= mayor o igual
# <= menor o igual


#OPERADORES LÓGICOS

# and nos va a devolver true si y solo si ambas afirmaciones son verdaderas
# or nos va a devolver verdadero si alguna de las dos afirmaciones es verdadera
# not nos devolvera lo opuesto al valor que sigue


# OPERADORES DE IDENTIDAD
# is - igualdad
# is not - es la negación de la igualdad


# OPERADORES DE PERTENENCIA
# in
# not in -

texto = "En este texto pondremos algunas tecnologías: Python, R, Django y Tensorflow"

print ("Django" in texto) #nos va a devolver true
print ("JavaScript" not in texto) #nos va a devolver true dado que no está en el texto

# como resolvemos el tema del case sensitive:

textominusculas = texto.lower()
aBuscar = "    TENSORFLOw    ".strip().lower()

print (aBuscar in textominusculas)
