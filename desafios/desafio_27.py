# Faça um programa que leia o nome completo de uma pessoa, mostrando em seguida o primeiro e o último nome separadamente.

n = str(input("Digite seu nome completo: ")).strip()
nome = n.split()
print("O nome do usuário é: {}".format(nome))
print("O primeiro nome é: {}".format(nome[0]))
print("O ultimo nome é: {}".format(nome[len(nome)-1]))