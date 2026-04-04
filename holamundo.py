# SINTAXIS DE PYTHON
# Se refiere a las reglas que se deben seguir al escribir el código para que sea válido y pueda ser interpretado correctamente.

#INDENTACIÓN
# Es el "espacio en blanco" llamada tabulación o sangría al comienzo de una línea de código.
# El scope / alcance de una esrtuctura no se delimitará por llaves como otros lenguajes, si no que a través de la indentación. 


# VARIABLES
# Contenedores que almacenan datos que pueden cambiar durante la ejecución de un programa. 
# Cada variable tiene un nombre único y un valor asociado.
# Para poder asignarle ese valor se utiliza el operador =

x = 5 # variable numerica
nombre = "Juan" # variable de texto
y = str (x) # string es cadena de texto. Es un casteo (cambiar el tipo de formato)

print (x)
print (nombre)
print (y)

#Nombres que están permitidos y nombres que no:
# VALIDO: si comienza con una letra y sin caracteres especiales
mivariable = "Texto"

# VALIDO: si comienza con letra y utilizamos guión bajo intermedio
mi_variables = "Texto"

# VALIDO: podemos comenzar con guión bajo _
_mi_variable= "Texto"

# VALIDO: camelCase (utilizar mayúscula al comenzar cada palabra salvo la primera)
miVariable= "Texto"

# VALIDO: puede comenzar y ser todo mayúscula
MIVARIABLE = "Texto"

# VALIDO: podemos utilizar números, pero no al comienzo
mivariable2 = "Texto"

# NO VALIDO: comenzar con números
2mivariable = "Texto"

# NO VALIDO: usar guión medio - 
mi-variable = "Texto"

# NO VALIDO: usar espacios
mi variable = "Texto"

# NO VALIDO: usar símbolo $
$mivariable = "Texto"
