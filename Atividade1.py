import os

idades = []

while True:
    idade = int(input("Digite a idade (ou -1 para encerrar): "))
    idades.append(idade)
    if idade == -1:
        break
                  
        idade = int(idade)

        idades.append(idade)
   

print(f"Idades Digitadas: {idades}")
print(f"Quantidade de idades digitadas: {len(idades)}") 
print(f"Média das idades: {sum(idades) / len(idades) if idades else 0:.2f}")