#Declaração das variáveis 
a: int = 0
b: int = 0
c: int = 0
d: int = 0 

#Início
def ordem_crescente():
    if c<=d:
        print("Os valores em ordem crescente ficam:", a, b, c, d, sep=',')
    elif d<=a:
        print("Os valores em ordem crescente ficam:", d, a, b, c, sep=',')
    elif d<=b:
        print("Os valores em ordem crescente ficam:", a, d, b, c, sep=',')
    elif d<=c:
        print("Os valores em ordem crescente ficam:", a, b, d, c, sep=',')


def main():
    global a
    global b
    global c
    global d
    a = int(input("Digite o valor de a:"))
    b = int(input("Digite o valor de b (maior que a):"))
    c = int(input("Digite o valor de c (maior que a e b):"))
    d = int(input("Digite o valor de d:"))
    ordem_crescente()

if (__name__ == '__main__'):
    main()
    
#Fim