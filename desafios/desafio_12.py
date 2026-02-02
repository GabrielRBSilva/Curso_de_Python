#Faça um programa que leia o preço de um prodiuto e mostre seu novo preço com desconto de 5%

preco = float(input("Digite o valor do produto: "))
desconto = 0.05
print("O valor do produto é {} \nO desconto é de 5% {}\nO produto com o desconto fica no valor de: {:.2f}".format(preco, desconto, preco - (preco * desconto) ))