# Faça um programa que leia uma frase pelo teclado e mostre quantas vezes aparece a letra “A”, em que posição ela aparece a primeira vez e em que posição ela aparece a última vez.

frase = str(input("Digite uma frase: ")).strip().upper()
print("A frase digitada foi: {}".format(frase))
print("A letra A apareceu {} vezes na frase.".format(frase.count("A")))
print("A primeira vez que a letra A apareceu foi no indice: {}".format(frase.find("A")))
print("E a ultima vez que a letra A aparece foi no indice: {}".format(frase.rfind("A")))


#Para o indice não começar no 0

frase = str(input("Digite uma frase: ")).strip().upper()
print("A frase digitada foi: {}".format(frase))
print("A letra A apareceu {} vezes na frase.".format(frase.count("A")))
print("A primeira vez que a letra A apareceu foi no indice: {}".format(frase.find("A")+1))
print("E a ultima vez que a letra A aparece foi no indice: {}".format(frase.rfind("A")+1))