#Faça um programa que leia a largura e a altura de uma parede em metros, calcule a sua área e a quantidade
# de tinta necessária para pinta-la, sabendo que cada litro de tinta, pinta uma área de 2m²

altura = float(input("Digite a altura: "))
largura = float(input("Digite a largura: "))
print("A Altura da area é {} e a largura é {} \nÁrea é igual a {}m² \nE quantidade de tinta necessária é: {}l de tinta".format(altura,largura, altura*largura,(altura*largura)/2))