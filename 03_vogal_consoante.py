from funcoes import obter_texto


def main():
    print('__Vogal ou consoante__')

    letra = obter_texto('Digite uma letra: ')

    if letra == ('a' or 'e' or 'i' or 'o' or 'u'):
        print(f'A letra {letra} é uma vogal.') 
    else:
        print(f'A letra {letra} é uma consoante.')


main()