nombre = input("Ingrese su nombre:" )
edad = int(input("ingrese su edad:" ))
sueldo = float(input("ingrese su sueldo:" ))
descuento = float(input("ingrese el descuento: "))
if edad < 18:
    print("el cliente tiene menos de 18 años")
else: 
    print("el cliente es mayor de 18 años")

totaldescuento = (sueldo * descuento) / 100
total = sueldo - totaldescuento 
print("el total es:" , total)