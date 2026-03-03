from funcoes import obter_numero_real, obter_texto, obter_bool


def main():
    print('__Hipermercado Tabajara__')
    
    tipo = obter_texto('Digite o tipo de carne(File, Alcatra ou Picanha): ')
    kg = obter_numero_real('Digite a quantidade em Kg:')
    pagamento = obter_bool('possui cartão Tabajara?(True or False): ')


    total = calcular_preco(tipo, kg)
    desconto = verificar_pagamento(pagamento, total)
    
    print('Cupom fiscal')
    print(f'Tipo de carne: {tipo}.')
    print(f'Quantidade de carne: {kg}kg.')
    print(f'Valor do desconto: {total - (total - desconto)}.')


    if desconto:
        print(f'tipo de pagamento: cartão Tabajara.')
        print(f'Valor a ser pago: {total - desconto}.')
    else:
        print('Tipo de pagamento: sem cartão Tabajara.')
        print(f'Valor a ser pago: {total}.')


def calcular_preco(t, k):
    if t == 'File':
        if k <= 5:
            return k * 4.9
        else:
            return k * 5.8
        
    elif t == 'Alcatra':
        if k <= 5:
            return k * 5.9
        else:
            return k * 6.8
        
    else:
        if k <= 5:
            return k * 6.9
        else:
            return k * 7.8
        

def verificar_pagamento(p, t):
    if p == True:
        return t * 0.05
    else:
        return t

    
    
main()