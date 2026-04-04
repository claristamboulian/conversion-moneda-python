txt = "CUANDO ESCRIBO EN MAYUSCULA TODOS PIENSAN QUE ESTOY GRITANDO"
minusculas = txt.lower() #pasar todo a minuscula
print (txt.lower())

txt2 = "este texto es tan importante que si lo pongo en minuscula nadie le presta atención"
mayusculas = txt2.upper() #pasar todo a mayuscula
print (txt2.upper())

txt3 = "     Uy! me dejé algunos espacios antes y despues de este texto.       "
textoimportante = "clave "

txtcorregido = txt3.strip()
txtcorregido2 = textoimportante.strip() #elimina espacios antes y despues

print (txtcorregido2) #El strip es muchas veces obligatorio, en el momento que alguna clave o algo importante puede que el programa falle