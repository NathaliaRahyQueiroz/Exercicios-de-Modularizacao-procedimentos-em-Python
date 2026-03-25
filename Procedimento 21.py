#Declarar 
nota1: float = 0.0
nota2: float = 0.0
nota3: float = 0.0
nota4: float = 0.0
media: float = 0.0

#Início
def valor_media():
    global media
    media = (nota1 + nota2 + nota3 + nota4)/4
    if media >= 6.0:
        print ("Aprovado. A média foi de:", media)
    elif media >= 3.0:
        print ("Exame. A média foi de:", media)
    else:
        print("Retido. A média foi de:", media)

def main():
    global nota1
    global nota2
    global nota3
    global nota4
    nota1 = float(input("Digite o valor da primeira nota:"))
    nota2 = float(input("Digite o valor da segunda nota:"))
    nota3 = float(input("Digite o valor da terceira nota:"))
    nota4 = float(input("Digite o valor da quarta nota:"))
    valor_media()

if (__name__ == '__main__'):
    main()
#Fim