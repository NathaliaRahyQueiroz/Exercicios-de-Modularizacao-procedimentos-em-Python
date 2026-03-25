#Declaração das variáveis 
a: int = 0
b: int = 0 

#Início
def ordem_crescente():
    if a!=b and b<a:
        print ("Os valores em ordem crescente ficam:", b, "e", a)
    elif a!=b and a<b:
        print ("Os valores em ordem crescente ficam:", a, "e", b) 


def main():
    global a
    global b
    a = int(input("Digite o valor de a:"))
    b = int(input("Digite o valor de b:"))
    ordem_crescente() 


if (__name__ == '__main__'):
    main()
#Fim