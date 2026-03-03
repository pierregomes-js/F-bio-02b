from funcoes import obter_texto


def main():
    
    print('__Feminino ou Masculino__')

    letra = obter_texto('Digite o sexo (apenas F ou M): ')

    if letra == 'F':
        print('Feminino.')
    elif letra == 'M':
        print('Masculino.')
    else:
        print('Sexo inválido.')



main()