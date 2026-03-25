#Início 
def novo_valor(investimento, quantia):
    valorCorrigido: float = 0.0
    if investimento==1:
        valorCorrigido = quantia * 1.03
        print("O valor corrigido em 30 dias é de:", valorCorrigido)
    elif investimento ==2:
        valorCorrigido = quantia * 1.05
        print("O valor corrigido em 30 dias é de:", valorCorrigido)


def main():
    tipo: float = 0.0
    valor: float = 0.0
    tipo = float(input("Digite o tipo de investimento, 1 para poupança e 2 para renda fixa:"))
    valor = float(input("Digite o valor do inventimento:"))
    novo_valor(tipo, valor)

if (__name__ == '__main__'):
    main()
#Fim