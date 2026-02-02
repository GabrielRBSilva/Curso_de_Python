#Crie um algoritmo que leia o número e mostre o seu dobro, triplo e raiz quadrada

n = int(input("Digite um número: "))
print("Você digitou {} \n O dobro é: {} \n O triplo é: {} \n E sua raiz é: {:.2f}".format(n, n*2, n*3, n**(1/2)))