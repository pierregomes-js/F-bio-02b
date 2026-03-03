from funcoes import obter_numero_inteiro


def main():
    print('Centena, dezena e unidade.')

    numero = obter_numero_inteiro('Digite um número até de 1000: ')

    centena = numero // 100

    def calcular_dezena(c, n):
        if c == 0:
            return n // 10
        else:
            return n % 100
        

    def calcular_unidade(c, d, n):
        if d == 0 and c == 0:
            return n
        elif c == 0 and d != 0:
            return n % 10
        else:
            return ((n % 100) % 10)
        
    
    def verificar_centena(centena):
        if centena != 1:
            return '{centena} centenas'
        elif centena == 1:
            return '1 centena'
        else:
            return False
        
    
    def verificar_dezena(dezena):
        if dezena != 1:
            return '{dezena} dezenas'
        elif dezena == 1:
            return '1 dezena'
        else:
            return False
        
    
    def verificar_unidade(unidade):
        if unidade != 1:
            return '{unidade} unidades.'
        elif unidade == 1:
            return '1 unidade'
        else:
            return False
        
        
    dezena = calcular_dezena(centena, numero)
    unidade = calcular_unidade(centena, dezena, numero) 


    quant_centena = verificar_centena(centena)
    quant_dezena = verificar_dezena(dezena)
    quant_unidade = verificar_unidade(unidade)
            

    if centena != 0 and dezena != 0 and unidade != 0:
        print(f'{numero} = {quant_centena}, {quant_dezena} e {quant_unidade}.')
    elif centena != 0 and dezena == 0 and unidade != 0:
        print(f'{numero} = {quant_centena} e {quant_unidade}.')
    elif centena != 0 and dezena != 0 and unidade == 0:
        print(f'{numero} = {quant_centena} e {quant_dezena}.')
    elif centena != 0 and dezena == 0 and unidade == 0:
        print(f'{numero} = {quant_centena}.')

    elif centena == 0 and dezena != 0 and unidade != 0:
        print(f'{numero} = {quant_dezena} e {quant_unidade}.')
    elif centena == 0 and dezena != 0 and unidade == 0:
        print(f'{numero} = {quant_dezena}.')
    elif centena == 0 and dezena == 0 and unidade != 0:
        print(f'{numero} = {quant_unidade}.')


    # def calcular_dezena(c, n):
    #     if c == 0:
    #         return n // 10
    #     else:
    #         return n % 100
        

    # def calcular_unidade(c, d, n):
    #     if d == 0 and c == 0:
    #         return n
    #     elif c == 0 and d != 0:
    #         return n % 10
    #     else:
    #         return ((n % 100) % 10)
        
    
    # def verificar_centena(centena):
    #     if centena != 1:
    #         return '{centena} centenas'
    #     elif centena == 1:
    #         return '1 centena'
    #     else:
    #         return False
        
    
    # def verificar_dezena(dezena):
    #     if dezena != 1:
    #         return '{dezena} dezenas'
    #     elif dezena == 1:
    #         return '1 dezena'
    #     else:
    #         return False
        
    
    # def verificar_unidade(unidade):
    #     if unidade != 1:
    #         return '{unidade} unidades.'
    #     elif unidade == 1:
    #         return '1 unidade.'
    #     else:
    #         return False
        


main()