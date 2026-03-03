from funcoes import obter_numero_inteiro

def main():
    print('__Dias da semana__')
    
    numero = obter_numero_inteiro("Digite um número de 1 a 7:")
    dia = dia_semana(numero)
    
    if numero <= 0 or numero >= 8:
        print('Número inválido.')
    else:
        print(f'{numero} corresponde ao dia da semana {dia}.')
        

def dia_semana(n):
    if n == 7:
        return 'sábado'
    elif n == 6:
        return 'sexta'
    elif n == 5:
        return 'quinta'
    elif n == 4:
        return 'quarta'
    elif n == 3:
        return 'terça'
    elif n == 2:
        return 'segunda'
    else:
        return 'domingo'
        
        
main()