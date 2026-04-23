import os
os.system("cls | clear")

nota = []

for i in range(5):
    nota_unidade = float(input("Digite a nota da unidade: "))
    nota.append(nota_unidade)

    if nota_unidade < 0 or nota_unidade > 10:
        print("Nota inválida. Digite uma nota entre 0 e 10.")
        nota.pop()

print(f"Medias das notas: {sum(nota) / len(nota):.2f}")
print(f"Notas Acima da média: " + str([n for n in nota if n > sum(nota) / len(nota)]))
print(f"todas as notas: " + str(nota))