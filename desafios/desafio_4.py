#Faça um programa que leia algo pelo teclado e mostre na tela o seu tipo primeitivo e todas as suas informações possiveis

algo = input("Digite algo: ")
print("O tipo primitivo é: ", type(algo))
print("É Alfabético: ", algo.isalpha())
print("É Numérico:", algo.isnumeric())
print("É Alfanumérico:", algo.isalnum())
print("Está todo em maiusculo:", algo.isupper())
print("Está todo em minusculo:", algo.islower())
print("Está capitalizada: ", algo.istitle()) #Primeira letra maiuscula e o resto minuscula
