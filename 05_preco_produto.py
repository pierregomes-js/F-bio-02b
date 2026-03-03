from funcoes import obter_numero_real


def main():
    print('__Melhor preço__')

    produto1 = obter_numero_real('Preço do primeiro produto: ')
    produto2 = obter_numero_real('Preço do segundo produto: ')
    produto3 = obter_numero_real('Preço do terceiro produto: ')

    produto = melhor_preco(produto1, produto2, produto3)

    if (produto1 == produto2) and (produto1 == produto3):
        print('Todos os preços são iguais.')
    else:
        print(f'O melhor preço é o do produto {produto}.')


def melhor_preco(a, b, c):
    if a < (b and c):
        return 1
    elif b < (a and c):
        return 2
    else:
        return 3


main()