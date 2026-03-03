from funcoes import obter_numero_real


def main():
    print('__Fruteira__')
    
    kg_morango = obter_numero_real('Digite a quantidade em Kg de morango: ')
    kg_maca = obter_numero_real('Digite a quantifade em Kg de maçã: ')
    
    preco_maca = calcular_maca(kg_maca)
    preco_morango = calcular_morango(kg_morango)
    
    if (kg_morango + kg_maca) > 8 or (preco_maca + preco_morango) > 25:
        print(f'Preco total: {(preco_morango + preco_maca) * 0.9}.')
    else:
        print(f'Preco total: {preco_maca + preco_morango}.')
        
def calcular_maca(a):
    if a <= 5:
        return a * 1.8
    else:
        return a * 1.5
        
def calcular_morango(o):
    if o <= 5:
        return o * 2.5
    else:
        return o * 2.2
    
    
main()