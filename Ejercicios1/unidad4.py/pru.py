gastoComida = float(input("Ingrese el gasto en comida: "))
gastoAlcohol = float(input("Ingrese el gasto en bebidas con alcohol: "))
gastoSinalcohol = float(input("Ingrese el gasto en bebidas sin alcohol: "))
cantidadInvitados = int(input("Ingrese la cantidad de invitados: "))
invitadosAlcohol = int(input("Ingrese la cantidad de invitados que consumieron alcohol: "))

totalcomida = gastoComida * cantidadInvitados
totalAlcohol = gastoAlcohol * invitadosAlcohol
totalSinalcohol = gastoSinalcohol * (cantidadInvitados - invitadosAlcohol)
totalGasto = totalcomida + totalAlcohol + totalSinalcohol
print("El gasto total de la fiesta es: ", totalGasto)
