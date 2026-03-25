#Declarar 
import math
a: float = 0.0
b: float = 0.0
c: float = 0.0
delta: float = 0.0
raiz1: float = 0.0
raiz2: float = 0.0

#Início
def calculo():
    global delta 
    global raiz1
    global raiz2
    delta = (b*b) - (4*a*c)
    if delta >= 0:
        raiz1 = ((-b) + math.sqrt(delta)) /(2*a)
        raiz2 = ((-b) - math.sqrt(delta)) /(2*a)
        print("Os valor das raizes são", raiz1, "e", raiz2)
    else:
        print ("Não há raiz real")


def main():
    global a
    global b
    global c
    a = float(input("Digite o valor do coeficinte a:"))
    b = float(input("Digite o valor do coeficiente b:"))
    c = float(input("Digite o valor do coeficinte do c:"))
    calculo()

if (__name__ == '__main__'):
    main()
#Fim