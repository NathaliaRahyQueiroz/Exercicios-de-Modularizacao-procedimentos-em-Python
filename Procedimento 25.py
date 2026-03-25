#Declarar 
hI: int = 0
mI: int = 0
hF: int = 0
mF: int = 0
duraçaoH: int =0 
duraçaoM: int = 0

#Início
def resultado():
    global duraçaoH
    global duraçaoM
    duraçaoH = hF - hI
    duraçaoM = mF - mI
    print ("A duração do jogo foi de", duraçaoH, "horas e", duraçaoM, "minutos")    



def main():
    global hI
    global mI
    global hF
    global mF
    hI = int(input("Digite as horas do início do jogo:"))
    mI = int(input("Digite os minutos do início do jogo:"))
    hF = int(input("Digite as horas do final do jogo:"))
    mF = int(input("Digite os minutos do final do jogo:"))
    if hF<hI:
        hF = hF + 24
    if mF<mI:
        mF = mF + 60
        hF= hF - 1
    resultado()

if (__name__ == '__main__'):
    main()
#Fim
