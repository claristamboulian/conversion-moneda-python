#Cadena de caracteres, emtonces, ¿podemos trabajar con sus caracteres?

txt = "Hola Mundo"
print (txt)

#Tres veces comillas dobles - comillas triples

txt2 = """
Hola Mundo
"""
print (txt2) # Me permiten hacer saltos de líneas

# El índice justamente indica el lugar o posición donde está un elemento en una estructura o grupo

txt3 = "Hola Mundo"

print (txt[0]) 
print (txt[1]) 
print (txt[2]) 
print (txt[3]) 
print (txt[4]) 

# Esto se puede hacer con un bucle, que nos permite hacer en una sola línea

txt4 = "Hola Mundo"
int = len(txt)
print (int) # vemos que Hola Mundo tiene 10 caracteres en total

txt5 = """Hola 
Mundo
"""
int = len(txt5)
print (int) # los saltos de línea cuentan como caracteres

txt6 = "En este texto les explicaré acerca de las cadenas de caracteres, en inglés llamadas STRING"
print ("inglés" in txt6) # estamos viendo si la palabra inglés está en el texto, tenemos que saber que las busquedas (y la mayorías de los métodos) son case sensitive

txt7 = "En este texto les explicaré acerca de las cadenas de caracteres, en inglés llamadas STRING"
print ("inglés" not in txt7) # estamos viendo si la palabra inglés no está en el texto. Me va a decir que es falso porque está. 


