# Crie um programa que leia um número REAL qualquer pelo teclado e mostre na tela a sua porção inteira.

from math import trunc
num = float(input("Digite um valoe real: "))
print("O número {} tem a parte inteira {}".format(num, trunc(num)))


#De jeito sem importar mostrado no curso

num = float(input("Digite um valor: "))
print("O valor digitado foi {} e sua porção inteira é {}".format(num,int(num)))