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

# . Calculadora de Descuentos
# Solicita el precio de un producto y la cantidad comprada. Si el total supera los $100, aplica un 15% de descuento. 
# Muestra el subtotal, el descuento aplicado y el total final


# . Calculadora de Descuentos
# Solicita el precio de un producto y la cantidad comprada. Si el total supera los $100, aplica un 15% de descuento. 
# Muestra el subtotal, el descuento aplicado y el total final

precio = float(input("Ingrese el precio del producto: "))
cantidad = int(input("Ingrese la cantidad comprada: "))
subtotal = precio * cantidad
descuento = subtotal * 0.15
total_descuento = subtotal - descuento

if subtotal > 100:
    print(f"Subtotal: ${subtotal}. Descuento aplicado: ${descuento}. Total final: ${total_descuento}")
elif subtotal <= 100 and subtotal > 0:
    print(f"Subtotal: ${subtotal}. Descuento aplicado: $0. Total final: ${subtotal}")
else:
    print("Ingrese valores validos")

# 8. Validación de Contraseña
# Define una contraseña en una variable. Pide al usuario que la intente adivinar. 
# Tienes un máximo de 3 intentos; si falla los 3, bloquea el acceso.

clave_correcta = "1234"
intentos = 0

while intentos < 3:
    clave = input("Ingrese la contraseña: ")
    intentos = intentos + 1
    if clave == clave_correcta:
        print("Acceso concedido")
        break
    elif intentos < 3:
        print(f"Clave incorrecta. Le quedan {3 - intentos} intentos")
    else:
        print("Acceso bloqueado")