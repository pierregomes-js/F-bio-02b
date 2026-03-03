from funcoes import obter_numero_real


def main():
    print('__Folha de pagamento__')

    horas = obter_numero_real('Digite a quantidade de horas trabalhadas: ')
    valor_por_hora = obter_numero_real('Digite o valor por horas: ')

    salario_bruto = horas * valor_por_hora

    imposto_renda = calcular_desconto(salario_bruto)
    inss = calculo_inss(salario_bruto)
    fgts = calculo_fgts(salario_bruto)

    print(f'Salário bruto: {salario_bruto}')
    print(f'Imposto de renda: {imposto_renda}')
    print(f'INSS: {inss}')
    print(f'FGTS: {fgts}')
    print(f'Total dos descontos: {imposto_renda + inss}')
    print(f'Salário líquido: {salario_bruto - imposto_renda - inss}')


def calcular_desconto(a):
    if a <= 900:
        return a
    elif a <= 1500:
        return a * 0.05
    elif a <= 2500:
        return a * 0.10
    else:
        return a * 0.20
    

def calculo_inss(a):
    return a * 0.1

def calculo_fgts(a):
    return a * 0.11
    


main()