# Desenvolva um programa que pergunte a distância de uma viagem em Km. 
# Calcule o preço da passagem, cobrando R$0,50 por Km para viagens de até 200Km e R$0,45 para viagens mais longas.

distancia = float(input("Diga a distância da viagem em km: "))
if distancia <= 200:
    calculo = distancia * 0.50
    print("Preço da passagem = {:.2f}".format(calculo))
else:
    calculo = distancia * 0.45
    print("Preço da passagem = {:.2f}".format(calculo))