def classificar_idade(idade):
    if idade <= 12:
        return "Criança"
    elif idade <= 17:
        return "Adolescente"
    elif idade <= 59:
        return "Adulto"
    else:
        return "Idoso"

idades = []

while True:
    idade = int(input("Digite a idade (ou 0 para finalizar): "))
    if idade == 0:
        break
    idades.append(idade)

for idade in idades:
    categoria = classificar_idade(idade)
    print(f"Idade {idade}: {categoria}")