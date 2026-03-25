valor_conta = float(input('Digite o valor da conta: '))
porcentagem_gorjeta = float(input('Digite a porcentagem de gorjeta: '))

valor_gorjeta = (valor_conta * (porcentagem_gorjeta / 100))
total_a_pagar = valor_conta + valor_gorjeta

print(f'Valor da gorjeta: R$ {valor_gorjeta:.2f}\nTotal a pagar: R$ {total_a_pagar:.2f}')

