# Importando toda a biblioteca

import math
num = int(input("Digite um número: "))
raiz = math.sqrt(num)
print("A raiz do número {} é igual a {}".format(num,raiz))


# Importando um módulo específico
from math import sqrt
num = int(input("Digite um número: "))
raiz = sqrt(num)
print("A raiz do número {} é igual a {}".format(num,raiz))


# Importando mais de um módulo 
from math import sqrt, floor
num = int(input("Digite um número: "))
raiz = sqrt(num)
print("A raiz do número {} é igual a {}".format(num, floor(raiz)))
