# 2. Verificador de Edad y Acceso
# Pide al usuario su año de nacimiento. Calcula su edad y muestra si es mayor de edad (18+).
# Si tiene menos de 18, indica cuántos años le faltan para la mayoría de edad.

año_nacimiento = int(input("Ingresesu año de nacimiento: "))
año_actual = 2026
edad = año_actual - año_nacimiento
año_faltantes = 18 - edad
if edad >= 18:
    print(f"Usted tiene {edad}.Es mayor")
elif edad < 18 and edad > 0:
    print(f"Usted tiene {edad}.Es menor y le faltan {año_faltantes}")
else:
    print("Ingrese un año valido")

