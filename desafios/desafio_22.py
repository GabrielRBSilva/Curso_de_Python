# Crie um programa que leia o nome completo de uma pessoa e mostre: 
# O nome com todas as letras maiusculas
# O nome com todas as letras minusculas
# Quantas letras ao todo (sem considerar os espaços)
# Quantas letras tem o primeiro nome

#nome_completo = str(input("Digite seu nome completo: "))
#print("O nome com todas as letras maiusculas fica assim: {}".format(nome_completo.upper()))
#print("O nome com todas as letras minusculas fica assim: {}".format(nome_completo.lower()))
#print("Quantas letras tem ao todo: {}".format(len(nome_completo.replace(" ",""))))
#print("O primeiro nome possui: {} letras".format(len(nome_completo.split()[0])))


#Código da aula
nome = str(input("Digite seu nome completo: ")).strip()  #(caso o usuario coloque espaços no inicio ou no final)
print("Analisando seu nome...")
print("Seu nome em maiúsculas é {}".format(nome.upper()))
print("Seu nome em minusculas é {}".format(nome.lower()))
print("Seu nome tem ao todo {} letras".format(len(nome) - nome.count(" ")))
#print("Seu primeiro nome tem {} letras".format(nome.find(" "))) #ou
separa = nome.split()
print("Seu primeiro nome é {} e ele tem {} letras".format(separa[0], len(separa[0])))

