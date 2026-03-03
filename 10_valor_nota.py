from funcoes import obter_numero_real


def main():
    print('__Aprovação ou Reprovação__')
    
    nota1 = obter_numero_real('Digite a primeira nota: ')
    nota2 = obter_numero_real('Digite a segunda nota: ')
    
    media = (nota1 + nota2) / 2
    valor_nota = calcular_valor(media)
    
    if valor_nota == 'A' or valor_nota == 'B' or valor_nota == 'C':
        print(f'Aprovado, seu valor de nota foi {valor_nota}.')
    else:
        print(f'Reprovado, seu valor de nota foi {valor_nota}.')
        
        
def calcular_valor(media):
    if 9 < media <= 10:
        return 'A'
    elif 7.5 < media <= 9:
        return 'B'
    elif 6 < media <= 7.5:
        return 'C'
    elif 4 < media <= 6:
        return 'D'
    else:
        return 'E'
        
        
main()