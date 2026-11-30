numeros = []

while True:
    num = float(input("Digite um número (0 para sair): "))
    if num == 0:
        break
    numeros.append(num)

soma_total = sum(numeros)
print(f"A soma total dos números é: {soma_total}")