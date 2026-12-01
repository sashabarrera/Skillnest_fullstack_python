# hola_mundo.py (Versión SIN respuestas)


# 1. Imprime "Hola, mundo"
#    Reemplaza el comentario con el código necesario para que, al ejecutar,
#    aparezca en pantalla la frase "Hola, mundo".
#    Ejemplo de uso: print("Mensaje")
# ---------------------------------------------------------------
# (tu código aquí)

print("Hola,mundo")


# 2. Imprime "Hola, Valeria" con el nombre en una variable
#    a) Concatenación usando comas
#    b) Concatenación usando +
# ---------------------------------------------------------------
nombre = "Valeria"

print("Hola,", nombre)
# a) Usando comas
# (tu código aquí)


# b) Usando +
# (tu código aquí)

print("Hola," + nombre)


# 3. Imprime "Hola 156!" con el número en una variable
#    a) Usando comas
#    b) Usando + (esto podría dar error si no conviertes el número a str)
# ---------------------------------------------------------------
numero = 156

# a) Usando comas
# (tu código aquí)

print("Hola", numero, "!")

# b) Usando +
# (tu código aquí)
# BONUS: Corrige el error con conversión de tipos si aparece.

print("Hola" + str(numero) + "!")


# 4. Imprime "Me encanta comer X e Y" con dos de tus comidas favoritas
#    a) Usando .format()
#    b) Usando f-strings
# ---------------------------------------------------------------
comida1 = "pizza"
comida2 = "hamburguesa"
comidaFavorita = "Chorrillana"

# a) Con .format()
# (tu código aquí)

print("Me encanta comer {} e {}".format(comida1 , comida2))

# b) Con f-string
# (tu código aquí)

print("Me encanta comer {comida1} e {comida2}")



# Desafío bonus: Usa al menos un método de cadena adicional.
# Ejemplo: .upper(), .lower(), .replace(), etc.
# ---------------------------------------------------------------
# (tu código aquí)

print(f"""¡ME ENCANTA COMER {comida1.upper()} y {comida2.upper()}!
aunque me gusta mas la {comidaFavorita.lower()}.""")

#Desafio extra 
#Crear una lista con las letras separadas de las palabras 
#"Parangaricutirimicuaro"
#Crear 4 variables con palabras utilizando las letras de esta lista. 
# (Utilizando posiciones)
#Uniendolas en una frase final.
#Ejemplo: "Acuario"

letras = [
    'P', 'a', 'r', 'a', 'n', 'g', 'a', 'r', 'i', 'c', 'u', 
    't', 'i', 'r', 'i', 'm', 'i', 'c', 'u', 'a', 'r', 'o'
]

una = letras[10].upper() + letras[4] + letras[1]
rana = letras[2] + letras[1] + letras[4] + letras[6]
toma = letras[11] + letras[21] + letras[15] + letras[3]
agua = letras[1] + letras[5] + letras[10] + letras[1]

fraseFinal = f"{una} {rana} {toma} {agua}."
print(fraseFinal)