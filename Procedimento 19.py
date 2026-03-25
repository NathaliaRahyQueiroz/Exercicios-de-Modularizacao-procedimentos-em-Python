#Declarar
a: float = 0.0
b: float = 0.0

#Início
def maior_valor():
    if a>b:
        print ("O maior valor é:", a)
    if b>a:
        print ("O maior valor é:", b)

def main():
    global a 
    global b
    a = float(input("Digite o valor de a:"))
    b = float(input("Digite o valor de b:"))
    maior_valor()

if (__name__ == '__main__'):
    main()



#Fim