preciocamiseta = 8000
cantidadcamisetas = int(input("¿Cuántas camisetas desea comprar? "))
if cantidadcamisetas >= 5:
    descuentocamiseta = preciocamiseta * 0.25
    totalapagar = (preciocamiseta - descuentocamiseta) * cantidadcamisetas
    print("El monto final a pagar con descuento es:", totalapagar)
else:
    totalapagar = preciocamiseta * cantidadcamisetas
    print("El monto final a pagar sin descuento es:", totalapagar)