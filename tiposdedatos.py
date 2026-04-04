# TIPOS DE DATOS


# TEXTO:
# - str (cadena de caracteres)
texto = "Cadena de caracteres"


# NUMÉRICOS
# - int (entero)
numero_entero = 10

# - float (flotante)
numero_flotante = 3.14

# - complexo (complejo)
numero_complejo = 2 + 3j


# SECUENCIA 
# - list (colección ordenada y mutable, se puede cambiar)
lista = [1,2,3,4]

# - tuple (es una colección ordenada pero inmutable)
tupla = (1,2,3,4)

# - range (secuencia inmutable de números)
rango = range (0,10)


# MAPPING TYPE (MAPEO)

# - dict (representa una colección no ordenada de pares clave valor)
diccionario = { "nombre": "Sergie", "edad": 34} # las claves suelen ser siempre strings, por eso están entre comillas, y los valores pueden ser alguno de los otros datos vistos arriba
#Se puede utlizar saltos de línea para hacer el código más legible:
diccionario = { 
    "nombre": "Sergie", 
    "dirección": "Av Siempre Viva 742", 
    "edad": 34
    }


# SET TYPES (DE CONJUNTO)
# - set (conjunto) [Colección no ordenada y mutable de elementos únicos (no permite repetir)]
conjunto = {1,2,3,4}

# - frozenset (conjunto inmutable)
conjunto_inmutable = frozenset ({1,2,3,4})


# BOOLEAN TYPE (BOOLEANO)
# - boolean (puede ser verdadero o falso)
booleano = True
booleano2 = False


#BINARY TYPES (BINARIO)
# - bytes (representa una secuencia inmutable de bytes)
bytes_data = b"datos"

# - bytearray (array de bytes) [representa una secuencia mutable de bytes]
bytearray_data = bytearray(b"datos")

# - memoryview (vista de memoria) [permite acceder a la memoria de objetos de bytes sin hacer una copia]
memoria =memoryview (b"datos")


# NULL / NONE (NULO)
# NoneType (representa la ausencia de valor o la no definición)
nulo = None 
