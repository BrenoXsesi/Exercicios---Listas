numeros = []

for i in range(5):
    num = float(input(f"Digite o {i + 1}º número: "))
    numeros.append(num)

maior = numeros[0]

for num in numeros:
    if num > maior:
        maior = num

print(f"O maior número da lista é: {maior}")