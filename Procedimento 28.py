#Início
def preço_atualizado(atual, valorMedio):
    novoPreço: float = 0.0
    if atual<30 and valorMedio<500:
        novoPreço = atual * 1.1
        print ("O novo preço é igual a:", round(novoPreço, 2))
    elif atual >= 30 and atual<80 and valorMedio>=500 and valorMedio<1000:
        novoPreço = atual*1.15
        print ("O novo preço é igual a:", round(novoPreço, 2))
    elif atual>=80 and valorMedio>=1000:
        novoPreço = atual * 0.95
        print ("O novo preço é igual a:", round(novoPreço, 2))
    else: 
        novoPreço = atual
        print ("O novo preço não mudou")

def main():
    preçoAtual: int = 0 
    media: int = 0
    preçoAtual = int(input("Digite o preço atual:"))
    media = int(input("Digite a média mensal:"))
    preço_atualizado(preçoAtual, media)

if (__name__ == '__main__'):
    main()
#Fim