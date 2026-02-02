#  Escreva um programa que faça o computador “pensar” em um número inteiro entre 0 e 5 e peça para o usuário tentar descobrir qual foi o número escolhido pelo computador. 
#  O programa deverá escrever na tela se o usuário venceu ou perdeu.

import random

c = random.randint(1, 5)
user = int(input("Escolha um número de 1 a 5: "))
if c == user:
    print("Usuário venceu")
else:
    print("Tente outra vez")


#Codigo do curso:

computador = random.randint(0, 5) # Faz o computador "PENSAR"
print("Vou pensar em um número entre 0 e 5. Tente adivinhar...")
jogador = int(input("Em que número em pensei? ")) # Jogador tenta adivinhar
if jogador == computador:
    print("Parabéns! Você vendeu!!!")
else:
    print("Ganhei! Eu pensei no número {} e não no {}".format(computador, jogador))