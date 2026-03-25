saque = int(input('Digite o valor do saque: '))
qnt_100 = 0
qnt_50 = 0
qnt_20 = 0
qnt_10 = 0
qnt_5 = 0
qnt_2 = 0


if saque % 2 != 0 and saque % 5 != 0:
    print('Erro: Valor indisponível para as cédulas atuais.')
else:
    qnt_100 = saque // 100
    saque %= 100

    qnt_50 = saque // 50
    saque %= 50

    qnt_20 = saque // 20
    saque %= 20

    qnt_10 = saque // 10
    saque %= 10

    qnt_5 = saque // 5
    saque %= 5

    qnt_2 = saque // 2
    saque %= 2

print(f'Cédulas entregues:\n{qnt_100} de 100\n{qnt_50} de 50\n{qnt_20} de 20\n{qnt_10} de 10\n{qnt_5} de 5\n{qnt_2} de 2')

