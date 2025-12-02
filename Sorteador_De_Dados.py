import random

def rolar_dados(lados):
    return random.randint(1, lados)

def main():
    print('====Sorteador de dados====')


    while True:
        print('Escolha uma opção de dados')
        print('1 -- D4')
        print('2 -- D6')
        print('3 -- D8')
        print('4 -- D10')
        print('5 -- D12')
        print('6 -- D20')
        print('7 -- D100')
        print('0 -- Sair')

        opçao = input('Opção: ')

        dados = {
            '1': 4,
            '2' : 6,
            '3' : 8,
            '4' : 10,
            '5' : 12,
            '6' : 20,
            '7' : 100,
        }

        if opçao == '0':
            print('Saindo...')
            break
        if opçao in dados:
            lados = dados[opçao]
            resultado = rolar_dados(lados)
            print(f'VocÊ rolou um D{lados} e tirou: {resultado}')
        else:
            print('Opção inválida! Tente novamente')

if __name__ == "__main__":
    main()
    