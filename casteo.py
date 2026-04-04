
# Texto (str)
variable1 = "Texto"
variable2 = "123456"
variable3 = "Texto123"

# Numéricas (int, float, complex)
variable4 = 10
variable4 = 2.5
variable5 = 1j


# Casteo de str a int
variableCasteada = int (variable2)

#Casteo de int a str
variableCasteada2 = str (variable4)

print(type(variableCasteada))#<class 'int'>
print(type(variableCasteada2))#<class 'str'>

lista = ["manzana", "pera", "naranja"]
x = list(("manzana", "pera", "naranja"))

print (type(x))

# ¿Cómo se castea? (cambiar de tipo de dato) tipodedato ("el dato original")
# con type podemos saber que tipo de dato es el que estamos manejando

tupla = ("manzana", "pera", "naranja")
list = list (tupla)

print (type(list))

