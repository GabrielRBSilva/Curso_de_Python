# Faça um programa que leia um ano qualquer e mostre se ele é bissexto.

from datetime import date # importação para o codigo da aula

ano = int(input("Digite um ano: "))
if ano % 4 == 0:
    print("O ano {} é bissexto".format(ano))
else:
    print("O ano {} não é bissexto".format(ano))



# Codigo do curso

ano = int(input("Que ano analisar? Coloquei 0 para analizar o ano atual: "))
if ano == 0:
    ano = date.today().year
if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print("O ano {} é bissexto".format(ano))
else:
    print("O ano {} não é bissexto".format(ano))