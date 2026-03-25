#Início 
def velocidade(qt_voltas, tamanho, minutos):
    velocidade: float = 0.0
    if (qt_voltas>0 and tamanho>0 and minutos>0):
        velocidade = (qt_voltas*tamanho/(minutos*60)) * 3.6
        print ("A velocidade é de:", round(velocidade,2), "km/h")

def main():
    voltas: float = 0.0
    extensão: float = 0.0
    tempo: float = 0.0
    voltas = float(input("Digite o número de voltas:"))
    extensão = float(input("Digite a extensão (em metros):"))
    tempo = float(input("Digite o tempo (em minutos):"))
    velocidade(voltas, extensão, tempo)

    
if (__name__ == '__main__'):
    main()
#Fim