#nombre = input("Ingrese su nombre:" )
edad = int(input("ingrese su edad:" ))
#sueldo = float(input("ingrese su sueldo:" ))
#descuento = float(input("ingrese el descuento: "))

if edad < 18:
    print("Menor de edad")  
elif edad <23: 
    print("Es estudiante")
elif edad <60:
    print("Es profesor")    
else:
    print("Es jubilado")