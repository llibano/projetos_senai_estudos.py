#entradas(s)
tempo = float(input("digite o valor do tempo (horas):"))
velocidade = float(input("digite a velocidade (km/h):") )
km = float(input("digite o consumo por litros:"))
preco = float(input("digite o preco do litro (R$): "))
#processamento
distancia = tempo * velocidade 
litros = distancia /km 
valor = litros * preco 
#saida(s)
print(f"tempo gasto: {tempo:.1f}")
print(f"velocidade:{velocidade:.1f}")
print(f"distancia: {distancia:.1f}")
print(f"litros {litros:.1f}")
print(f"valor: {valor:.2f}")
