#Crie um script que leia dois numero e tente mostrar a soma entre eles
n1 = int(input("Digite um valor: "))
n2 = int(input("Digite outro valor: "))
print("A soma é" , n1 + n2)

# Na forma abaixo as {} é substituida pelo método que está entre ()
print("A soma entre", n1, "e", n2, "vale" , (n1+n2)) #é um jeito antigo de codigo
print("A soma entre {} e {} vale {}".format(n1, n2, n1+n2))