# Desenvolva um programa que leia as duas notas de um aluno, calcule e mostre sua média.

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
print("O aluno teve as notas {} e {} \n sua média é de {}".format(nota1, nota2, (nota1 + nota2)/2))