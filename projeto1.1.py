from datetime import datetime, timedelta
def calcular_montante(c, i, n):
    return c * (1 + i/100) ** n

try:
    tipo = input('Tipo de investimento: ')
    capital = float(input('Capital inicial: '))
    taxa = float(input('Taxa (% ao mês): '))
    meses = int(input('Meses: '))

    data_aplicacao = datetime.now()
    data_vencimento = data_aplicacao + timedelta(days=meses*30)

    montante = calcular_montante(capital, taxa, meses)

    
    print('\n Resultado')
    print(f'Tipo: {tipo}')
    print(f'Capital: R$ {capital:.2f}')
    print(f'Taxa: {taxa:.2f}%')
    print(f'Prazo: {meses} meses')
    print(f'Montante: R$ {montante:.2f}')
    print(f'Data da aplicação: {data_aplicacao.strftime("%d/%m/%Y")}')
    print(f'Data de vencimento: {data_vencimento.strftime("%d/%m/%Y")}')

except:
    print("Erro: entrada inválida.")