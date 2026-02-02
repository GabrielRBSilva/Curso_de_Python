#Escreva um programa que converta uma temperatura digitando em graus Celsius e converta para graus Fahrenheit.

celcius = float(input("Digite a temperatura em graus Celsius °C: "))
fahrenheit = celcius * 9/5 + 32

print("A temperatura em Celcius é de: {} \n em Fahrenheint é de: {} ".format(celcius, fahrenheit))
