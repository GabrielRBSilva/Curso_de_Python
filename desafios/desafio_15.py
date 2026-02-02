#Escreva um programa que pergunte a quantidade de Km percorridos por um carro alugado e 
#a quantidade de dias pelos quais ele foi alugado. Calcule o preço a pagar, sabendo que o carro custa R$60 por dia e R$0,15 por Km rodado.

km_percorrido = float(input("Quantos Km vc percorreu: "))
km = km_percorrido * 0.15
dias = int(input("Quantos dias ficou com o vehículo: "))
carro = dias * 60.00

print("O vehículo foi alugado por {} dias e percorreu {}Km \n o Total a ser pago ficou em R$ {}".format(dias,km_percorrido, carro + km))



#Versão da Aula 
dias = int(input("Quantos dias alugados: "))
km = float(input("Quantos Km rodados? "))
pago = (dias * 60) + (km * 0.15)

print("O total a pagar é de R$: {:.2f}".format(pago))