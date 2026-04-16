N1 = int(input("Ingrese el término N1: "))
N2 = int(input("Ingrese el término N2: "))
print("Los 5 términos siguientes a ", N1, " y ", N2, " son: ")
for i in range(5):
    N3 = N1 + N2
    print(N3)
    N1 = N2
    N2 = N3