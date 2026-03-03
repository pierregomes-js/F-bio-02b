from funcoes import obter_numero_real


def main():
    print('__Aprovação__')

    nota1 = obter_numero_real('Digite a primeira nota: ')
    nota2 = obter_numero_real('Digite a segunda nota: ')

    media = (nota1 + nota2) / 2

    if 7 <= media < 10:
        print('Aprovado.')
    elif media == 10:
        print('Aprovado com Distinção.')
    else:
        print('Reprovado.')


main()