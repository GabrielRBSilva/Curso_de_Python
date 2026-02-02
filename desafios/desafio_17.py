# Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um triangulo retangulo, calcule e mostre o comprimento da hipotenusa
import math

oposto = float(input("Diga o valor do Cateto Oposto: "))
adj = float(input("Diga o valor do Cateto Adjacente: "))
hipotenusa = math.sqrt(oposto**2 + adj**2) 
print("O valor da Hipotenusa é: {:.2f}".format(hipotenusa))

# Jeito passado no curso

co = float(input("Diga o valor do Cateto Oposto: "))
ca = float(input("Diga o valor do Cateto Adjacente: "))
hi = math.hypot(co, ca)
print("A hipotenusa vai medir {:.2f}".format(hi))
