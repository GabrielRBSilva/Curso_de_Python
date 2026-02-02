# Faça um programa que leia três números e mostre qual é o maior e qual é o menor.

num1 = int(input("Digite um número: "))
num2 = int(input("Digite o segundo número: "))
num3 = int(input("Digite o terceiro número: "))

if num1 < num2 and num1 < num3:
    menor = num1
if num2 < num3 and num2 < num1:
    menor = num2
if num3 < num1 and num3 < num2:
    menor = num3

if num1 > num2 and num1 > num3:
    maior = num1
if num2 > num3 and num2 > num1:
    maior = num2
if num3 > num1 and num3 > num2:
    maior = num3

print("O menor número é o {} e o maior é {}".format(menor,maior))


# Codigo do curso

a = int(input("Primeiro valor: "))
b = int(input("Segundo valor: "))
c = int(input("Terceiro valor: "))

menor = a
if b<a and b < c:
    menor = b
if c<a and c < b:
    menor = c

maior = a
if b > a and b > c:
    maior = b
if c>a and c>b:
    maior = c

print("O menor valo digitado foi {}".format(menor))
print("O maior valor digitado foi {}".format(maior))