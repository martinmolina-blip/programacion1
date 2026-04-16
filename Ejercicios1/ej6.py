suel1 = float(input("Ingrese sueldo 1: "))
suel2 = float(input("Ingrese sueldo 2: "))
suel3 = float(input("Ingrese sueldo 3: "))

pors1 = float(input("Ingrese porcentaje 1: "))
pors2 = float(input("Ingrese porcentaje 2: "))
pors3 = float(input("Ingrese porcentaje 3: "))

sueldoneto1 = suel1 - (suel1 * pors1 / 100)
sueldoneto2 = suel2 - (suel2 * pors2 / 100)
sueldoneto3 = suel3 - (suel3 * pors3 / 100)

print("El sueldo neto del empleado 1 es: ", sueldoneto1)
print("El sueldo neto del empleado 2 es: ", sueldoneto2)
print("El sueldo neto del empleado 3 es: ", sueldoneto3)
