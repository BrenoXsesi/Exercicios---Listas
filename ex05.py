notas = []

while True:
    nota = float(input("Digite a nota do aluno (nota negativa para encerrar): "))
    if nota < 0:
        break
    notas.append(nota)

soma_total = sum(notas)
media = soma_total / len(notas) if len(notas) > 0 else 0

print(f"A soma total das notas é: {soma_total}")
print(f"A média das notas é: {media:.2f}")