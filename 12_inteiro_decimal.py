from funcoes import obter_numero_real


def main():
    print('__Decimal ou inteiro__')
    
    numero = obter_numero_real('Digite um número: ')
    
    if numero % 1 == 0:
        print(f'O número {numero} é inteiro.')
    else:
        print(f'O número {numero} é decimal.')
        
        
main()