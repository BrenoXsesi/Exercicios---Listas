numeros = []

for i in range(5):
    num = float(input(f"Digite o {i + 1}º número: "))
    numeros.append(num)

busca = float(input("Digite o número que deseja procurar: "))

if busca in numeros:
    print("O número está na lista.")
else:
    print("O número não está na lista.")