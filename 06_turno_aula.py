from funcoes import obter_texto


def main():
    print('__Turnos de aula__')

    turno = obter_texto('digite seu turno(M, V ou N): ')

    if turno == 'M':
        print('Bom dia!')
    elif turno == 'V':
        print('Boa tarde!')
    elif turno == 'N':
        print('Boa noite!')
    else:
        print('Valor inválido!')


main()