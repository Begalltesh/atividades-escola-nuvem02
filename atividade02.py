# calculadora simples de imc
print("--- Calculadora de IMC ---")

# pede o peso e a aaltura e converte direto para número com decimal (float)
peso = float(input("Digite seu peso (em kg, ex: 70.5): "))
altura = float(input("Digite sua altura (em metros, ex: 1.75): "))

# verificacao dos valores 
if peso <= 0 or altura <= 0:
    print("O peso e a altura devem ser valores positivos.")
else:
    # formula do IMC: peso / (altura * altura)
    imc = peso / (altura * altura)

    # classificacao com base no IMC
    if imc < 18.5:
        classificacao = "abaixo do peso"
    elif imc < 25:
        classificacao = "peso normal"
    elif imc < 30:
        classificacao = "sobrepeso"
    else:
        classificacao = "obeso"

    # mostra o resultado formatado com 2 casas decimais
    print(f"\nSeu IMC é: {imc:.2f}")
    print(f"Classificação: {classificacao}")