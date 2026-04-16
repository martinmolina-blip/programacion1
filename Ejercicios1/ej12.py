N = int(input("Ingrese un numero par N: "))
if N % 2 == 0:
    print("Los cinco numeros impares siguientes a ", N, " son: ")
    for i in range(1, 11, 2):
        print(N + i)