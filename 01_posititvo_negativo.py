from funcoes import obter_numero_real


def main():
    
    print('__Positivo ou Negativo__')

    numero = obter_numero_real('Digite um número: ')

    if numero == 0:
        print('O número é nulo.')
    elif numero > 0:
        print('O número é positivo.')
    else:
        print('O número é negativo.')


main()