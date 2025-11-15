#onversor de temperatura (Versão mais simples)
print("--- Conversor de Temperatura ---")

#pede os valores
temp = float(input("Digite o valor da temperatura: "))
origem = input("Unidade de origem ( digite (C) para Celsius, (f) para fahrenheit e (k) para Kelvin): ").upper()
destino = input("Unidade de origem ( digite (C) para Celsius, (f) para fahrenheit e (k) para Kelvin): ").upper()

#verifica cada combinação possível uma por uma. maluquice? claro, podia ser feito de outro jeito, claro, mas pra fins educacionais eu segui usando o que foi aprendido nessa aula

if origem == 'C' and destino == 'F':
    resultado = (temp * 1.8) + 32
    print(f"Resultado: {temp:.2f} C é igual a {resultado:.2f} fahrenheit")

elif origem == 'C' and destino == 'K':
    resultado = temp + 273.15
    print(f"Resultado: {temp:.2f} C é igual a {resultado:.2f} Kelvin")

elif origem == 'F' and destino == 'C':
    resultado = (temp - 32) / 1.8
    print(f"Resultado: {temp:.2f} F é igual a {resultado:.2f} Celsius")

elif origem == 'F' and destino == 'K':
    resultado = (temp - 32) / 1.8 + 273.15
    print(f"Resultado: {temp:.2f} F é igual a {resultado:.2f} Kelvin")

elif origem == 'K' and destino == 'C':
    resultado = temp - 273.15
    print(f"Resultado: {temp:.2f} K é igual a {resultado:.2f} Celsius")

elif origem == 'K' and destino == 'F':
    resultado = (temp - 273.15) * 1.8 + 32
    print(f"Resultado: {temp:.2f} K é igual a {resultado:.2f} fahrenheit")

elif origem == destino:
    # Se for C e C, F e F, ou K e K
    print(f"Resultado: {temp:.2f} {origem} é igual a {temp:.2f} {destino}")

else:
    # Se nenhuma combinação bater
    print("Não sei como fazer essa conversão.")

    #se crashar a culpa é do python, eu não cometo erros