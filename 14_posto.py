from funcoes import obter_numero_real, obter_texto


def main():
    print('__Posto de gasolina e álcool__')

    tipo = obter_texto('Tipo de abastecimento(A = álcool, G = gasolina): ')
    litro = obter_numero_real('Digite a quantidade de litros: ')
    
    preco_gasolina = litro * 2.5
    preco_alcool = litro * 1.9
    
    total_g = desconto_gasolina(preco_gasolina)
    total_a = desconto_alcool(preco_alcool)

    if tipo == 'A':
        print(f'Preço total do álcool: {total_a}')
    else:
        print(f'Preço total da gasolina: {total_g}')

    
def desconto_gasolina(g):
    if g <= 20:
        return g * 0.96
    else:
        return g * 0.94
        
        
def desconto_alcool(a):
    if a <= 20:
        return a * 0.97
    else:
        return a * 0.95
        
        
main()