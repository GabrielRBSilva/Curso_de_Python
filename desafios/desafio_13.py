#Faça um programa que leia o salário de um funcionário e mostre seu novo salário com 15% de aumento

salario = float(input("Digite seu salário: "))
aumento = 0.15

print("O salário do funcionério que é de {} \n com o aumento de 15% {} \n passa a ser de: {:.2f}".format(salario, aumento, salario + (salario * aumento)))