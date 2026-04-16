inversion1 = float(input("Ingrese el monto de la inversión 1: "))
inversion2 = float(input("Ingrese el monto de la inversión 2: "))
inversion3 = float(input("Ingrese el monto de la inversión 3: "))

sumadeinversiones = inversion1 + inversion2 + inversion3

porcentaje1 = (inversion1 / sumadeinversiones) * 100
porcentaje2 = (inversion2 / sumadeinversiones) * 100
porcentaje3 = (inversion3 / sumadeinversiones) * 100

print("El porcentaje de la inversión 1 es: ", porcentaje1, "%")
print("El porcentaje de la inversión 2 es: ", porcentaje2, "%")
print("El porcentaje de la inversión 3 es: ", porcentaje3, "%")