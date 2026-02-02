#Nessa aula, vamos aprender operações com String no Python. As principais operações que vamos aprender são o Fatiamento de String, Análise com len(), count(), find(), transformações com replace(), upper(), lower(), capitalize(), title(), strip(), junção com join().



# Tratamento de caracteres
#Fatiamento de uma string = pegar pedaços dela

frase = "Estou estudando Python"
print(frase[9]) #Aqui estipulei qual indice quero que apareceça no print

print(frase[6:14]) # Aqui estipulei o inicio até onde quero que apareça, mas uma observação no python exclui-se o ultimo valor, por isso aparece só "estudand" não apareceu o "o" junto.
print(frase[6:15]) # Aqui aparece a palavra toda para deixar como exemplo

print(frase[6:15:2]) # Aqui o 6 é o inicio, 15 o final, 2 vai pular de duas em duas casas

print(frase[:15]) # Quando não especifico um valor inicial, automaticamento começa do indice 0
print(frase[15:]) # Aqui é o oposto, especifiquei o inicio mas não o final, então começará no indice 15 e irá até o final

print(frase[6::2]) # Aqui foi passado o indice inicial mas não o final, que significa que passara o indicice 6 até o final e pulará de 2 em 2


# Análise - Nos será passado uma análise da string, qual o tamanho dela, qual letra inicia, qual termina, qual a primeira palavra inteira
# primeiro método é o len() -  que vem de length (comprimento)
print(len(frase))

# Método count() - serve para contar quantas vezes uma letra se repete
print(frase.count("o"))
# Exemplo de uma contagem com fatiamento
print(frase.count("o",0,22))

# Método find() (encontrar) = mostrará quantas vezes encontrou determinado termo passado iniciou
print(frase.find("Python"))
# Se passar uma string inexistente é retornado o valor -1, que significa que o termo não existe
print(frase.find("Futebol"))


#Trabsformação - Replace() -  basicamente trocará o elemento
# Upper() -  deixará todas as letras maiusculas
# lower() - deixará todas as letras minusculas
# capitalize() - deixará a primeira letra maiuscula e o restante minuscula
# title() - analizará cada palavra e deixará a primeira letra de cada palavra maiuscula
# strip() -  remove todos os espaços inuteis - existe variações do strip. Ex: rtrip() remove os espaços a direita... o mesmo vale para a esquerda lstrip()...

# Divisão - split()  = vai dividir uma string em listas
# Junção - join() =  junta as listas em uma unica string