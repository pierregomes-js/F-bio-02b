from funcoes import obter_texto


def main():
    print('__Interrogatório sobre o crime__')
    
    a = obter_texto('Telefonou para a vítima?')
    b = obter_texto('Esteve no local do crime?')
    c = obter_texto('Mora perto da vítima?')
    d = obter_texto('Devia para a vítima?')
    e = obter_texto('Já trabalhou para a vítima?')

    eh_cumplice = verificar_cumplice(a, b, c, d, e)
    
    if (a == 'sim') and (b == 'sim') and (c == 'sim') and (d == 'sim') and (e == 'sim'):
        print('Assassino.')
    elif (a == 'não') and (b == 'não') and (c == 'não') and (d == 'não') and (e == 'não'):
        print('Inocente.')
    else:
        print(eh_cumplice)


    # elif (a == 'não') and (b == 'sim') and (c == 'sim') and (d == 'sim') and (e == 'sim'):
    #     print('Cúmplice.')

    # elif (a == 'sim') and (b == 'não') and (c == 'sim') and (d == 'sim') and (e == 'sim'):
    #     print('Cúmplice.')

    # elif (a == 'sim') and (b == 'sim') and (c == 'não') and (d == 'sim') and (e == 'sim'):
    #     print('Cúmplice.')

    # elif (a == 'sim') and (b == 'sim') and (c == 'sim') and (d == 'não') and (e == 'sim'):
    #     print('Cúmplice.')

    # elif (a == 'sim') and (b == 'sim') and (c == 'sim') and (d == 'sim') and (e == 'não'):
    #     print('Cúmplice.')



    # elif (a == 'sim') and (b == 'sim') and (c == 'sim') and (d == 'não') and (e == 'não'):
    #     print('Cúmplice')

    # elif (a == 'sim') and (b == 'sim') and (c == 'não') and (d == 'sim') and (e == 'não'):
    #     print('Cúmplice')

    # elif (a == 'sim') and (b == 'sim') and (c == 'não') and (d == 'sim') and (e == 'não'):
    #     print('Cúmplice')

        
def verificar_cumplice(a, b, c, d, e):
    if (a == 'não') and (b == 'sim') and (c == 'sim') and (d == 'sim') and (e == 'sim'):
        return 'Cúmplice.'

    elif (a == 'sim') and (b == 'não') and (c == 'sim') and (d == 'sim') and (e == 'sim'):
        return 'Cúmplice.'

    elif (a == 'sim') and (b == 'sim') and (c == 'não') and (d == 'sim') and (e == 'sim'):
        return 'Cúmplice.'

    elif (a == 'sim') and (b == 'sim') and (c == 'sim') and (d == 'não') and (e == 'sim'):
        return 'Cúmplice.'

    elif (a == 'sim') and (b == 'sim') and (c == 'sim') and (d == 'sim') and (e == 'não'):
        return 'Cúmplice.'



    elif (a == 'sim') and (b == 'sim') and (c == 'sim') and (d == 'não') and (e == 'não'):
        return 'Cúmplice.'

    elif (a == 'sim') and (b == 'sim') and (c == 'não') and (d == 'sim') and (e == 'não'):
        return 'Cúmplice.'

    elif (a == 'sim') and (b == 'sim') and (c == 'não') and (d == 'não') and (e == 'sim'):
        return 'Cúmplice.'
    
    elif (a == 'sim') and (b == 'não') and (c == 'sim') and (d == 'sim') and (e == 'não'):
        return 'Cúmplice.'
    
    elif (a == 'sim') and (b == 'não') and (c == 'sim') and (d == 'sim') and (e == 'não'):
        return 'Cúmplice.'
    
    elif (a == 'sim') and (b == 'não') and (c == 'sim') and (d == 'não') and (e == 'sim'):
        return 'Cúmplice.'
    
    elif (a == 'sim') and (b == 'não') and (c == 'não') and (d == 'sim') and (e == 'sim'):
        return 'Cúmplice.'
    


    elif (a == 'não') and (b == 'sim') and (c == 'sim') and (d == 'sim') and (e == 'não'):
        return 'Cúmplice.'
    
    elif (a == 'não') and (b == 'sim') and (c == 'sim') and (d == 'não') and (e == 'sim'):
        return 'Cúmplice.'
    
    elif (a == 'não') and (b == 'sim') and (c == 'não') and (d == 'sim') and (e == 'sim'):
        return 'Cúmplice.'
    

    elif (a == 'não') and (b == 'não') and (c == 'sim') and (d == 'sim') and (e == 'sim'):
        return 'Cúmplice.'
    

    else:
        return 'Suspeito.'
    

main()