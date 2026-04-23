import os
os.system("cls")
numeros = []


for i in range(7):
    num = int(input(f"Digite o {i+1}º número: "))
    numeros.append(num)


print("\nLista:", numeros)


busca = int(input("\nDigite o número que deseja buscar: "))


if busca in numeros:
    print("Número encontrado!")
    print(f"Posição do número: {numeros.index(busca)}")

else:
    print("Número não encontrado!")
