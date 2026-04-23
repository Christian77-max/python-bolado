import os
os.system("cls")

numeros = []

for i in range(6):
    numero = float(input("Digite um número: "))
    numeros.append(numero)

print("Números Pares:" + str([num for num in numeros if num % 2 == 0]))
print("Números Ímpares:" + str([num for num in numeros if num % 2 != 0]))
print("Numeros digitados: " + str(numeros))
    