#Declarar 
a: int = 0
b: int = 0
diferença: int = 0

#Início
def calculo_diferença():
    global diferença
    if a>b:
        diferença = (a - b)
        print ("A diferença entre a e b é de:", diferença)
    else:
        diferença = (b-a)
        print ("A diferença entre b e a é de:", diferença)

def main():
    global a
    global b
    a = int(input("Digite o valor a:"))
    b = int(input("Digite o valor b:"))
    calculo_diferença()

if (__name__ == '__main__'):
    main()

#Fim