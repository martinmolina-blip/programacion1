valorentrada = 3500
cantidadentradas = int(input("cantidad de entradas"))
if cantidadentradas >= 2: 
   descuentoxentrada = valorentrada * 0.20
   totalapagar = (valorentrada - descuentoxentrada) * cantidadentradas
   print("El total a pagar con descuento es:", totalapagar)
else: 
   print("El total a pagar sin descuento es:", valorentrada)