# Escreva um programa que pergunte o salário de um funcionário e calcule o valor do seu aumento. 
# Para salários superiores a R$1250,00, calcule um aumento de 10%. Para os inferiores ou iguais, o aumento é de 15%.

salario = float(input("Digite o valor do salário: "))
if salario <= 1250:
    print("Seu novo salário passa a ser de {:.2f}".format((salario * 0.15) + salario ))
else:
    print("Seu salario é de {:.2f}".format((salario * 0.10) + salario))


#Código do curso

salário = float(input("Qual é o salário do funcionário: R$: "))
if salário <= 1250:
    novo = salário + (salário * 15 / 100)
else:
    novo = salário + (salário *10 /100)
print("Quem ganhava R$: {} passa a ganhar R$: {:.2f} agora".format(salário, novo))