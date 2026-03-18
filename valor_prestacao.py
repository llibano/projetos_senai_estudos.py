#entrada(s)
valor = float(input("Digite o valor(r$): "))
taxa = float(input("Digite o vaalor da taxa (%):"))
tempo = float(input("digite o temp : "))
#processamento 
prestacao = valor + (valor * (taxa / 100)* (tempo) )
#saidas(s)
print("prestacao =" , prestacao)