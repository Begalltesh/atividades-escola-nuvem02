#verificador de Ano Bissexto 
print("--- Verificador de Ano Bissexto ---")

ano = int(input("Digite um ano (ex: 1990, 2024): "))

#logica if e else

if ano <= 0:
    print("Por favor, digite um ano válido (maior que 0).")
else:

    positivo_bissexto = False # Começamos assumindo que não é

    if ano % 4 == 0:
        
        if ano % 100 == 0:
            
           
            if ano % 400 == 0:
                positivo_bissexto = True
            else:
                positivo_bissexto = False # Ex: 1900 não foi bissexto
        
        else:
            positivo_bissexto = True # Ex: 2024 é bissexto
    
    else:
        positivo_bissexto = False # Ex: 2023 não é bissexto

    if positivo_bissexto == True:
        print(f"O ano {ano} É bissexto.")
    else:
        print(f"O ano {ano} NÃO é bissexto.")