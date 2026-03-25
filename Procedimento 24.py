#Declaração das variáveis 
a: int = 0

#Início
def divisibilidade():
    if a%2 == 0 and a%3 == 0:
        print("O valor é divisível por 2 e por 3")

def main():
    global a 
    a = int(input("Digite o valor de a:"))
    divisibilidade()

if (__name__ == '__main__'):
    main()
#Fim

