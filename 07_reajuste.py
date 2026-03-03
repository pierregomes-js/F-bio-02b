from funcoes import obter_numero_real


def main():
    print('__Reajuste salarial__')

    salario = obter_numero_real('Digite o salário: ')
    aumento = calcular_percentual(salario)
    reajuste = calcular_reajuste(salario)

    print(f'Salário antes do reajuste: {salario}R$.')
    print(f'Percentual de aumento aplicado: {aumento} .')
    print(f'Aumento: {reajuste - salario}R$.')
    print(f'Novo salário: {reajuste}.')


def calcular_percentual(a):

    if a <= 280:
        return 1.2
    elif a < 700:
        return 1.15
    elif a < 1500:
        return 1.10
    else:
        return 1.05
    

def calcular_reajuste(a):

    if a <= 280:
        return 1.2 * a
    elif a < 700:
        return 1.15 * a
    elif a < 1500:
        return 1.10 * a
    else:
        return 1.05 * a
    

main()