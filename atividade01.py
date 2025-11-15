# classificador de idade basicão
print("--- Classificador de Idade ---")

# pede pro usuario digitar a idade e converte para numero inteiro, o tipo int
idade = int(input("Digite a sua idade: "))

# logica condicional usando if, o else e o elif tbm
if idade < 0:
    print("Idade inválida.")
elif idade <= 12:
    classificacao = "Criança"
    print(f"Com {idade} anos, você é classificado como: {classificacao}")
elif idade <= 17:
    classificacao = "Adolescente"
    print(f"Com {idade} anos, você é classificado como: {classificacao}")
elif idade <= 59:
    classificacao = "Adulto"
    print(f"Com {idade} anos, você é classificado como: {classificacao}")
else:
    # nao sendo nenhum dos anteriores é mais de 60 anos
    classificacao = "Idoso"
    print(f"Com {idade} anos, você é classificado como: {classificacao}")