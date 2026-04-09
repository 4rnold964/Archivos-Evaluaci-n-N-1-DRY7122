#!/usr/bin/env python3
def clasificar_acl(numero):
    numero = int(numero)
    if (1 <= numero <= 99) or (1300 <= numero <= 1999):
        return "Estándar"
    elif (100 <= numero <= 199) or (2000 <= numero <= 2699):
        return "Extendida"
    else:
        return "no corresponde a una lista de acceso"

entrada = input("Introduzca el número de ACL IPv4: ")
try:
    resultado = clasificar_acl(entrada)
    print(f"La ACL {entrada} es: {resultado}")
except ValueError:
    print("Error: Debe ingresar un número válido.")
