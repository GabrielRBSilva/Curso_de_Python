#Crie um programa que leia quanto dinheiro uma pessoa em na carteira e mostre quantos Dólares ela pode comprar

real = float(input("Quanto você tem na sua carteira: "))
dolar = real/3.27
print("Você possui: {} e com esse valor consegue comprar {:.2f} Dolares".format(real, dolar))