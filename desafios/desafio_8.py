# Escreva um programa que leia um valor em metros e o exiba em centimetros e milimetros

metros = float(input("Digite um valor em metros: "))
print("O valor digitado é {} \n em centímetros é: {} \n e em milimetros é {}".format(metros, metros *100, metros*1000))

# Caso queira todas as medidas km hm dam (/1000, /100, /10) 
# Ou dm cm mm (*10, *100, *1000)#