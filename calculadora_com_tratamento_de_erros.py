print('Calculadora')

try:
	valor1 = float(input('Digite um valor: '))
	valor2 = float(input('Digite outro valor: '))
	operacao = input('Qual operação deseja realizar? ( + - / * ): ')
	if operacao == '+':
		soma = valor1 + valor2
		print(f'A soma dos valores é {soma}')
	elif operacao == '-':
		sub = valor1 - valor2
		print(f'A subtração dos valores é {sub}')
	elif operacao == '/':
		div = valor1 / valor2
		print(f'A divisão dos valores é {div}')
	elif operacao == '*':
		mult = valor1 * valor2
		print(f'A multiplicação dos valores é {mult}')
	else:
		print('Opção inválida!')
except ValueError:
	print('Erro: Entrada inválida. Digite apenas números.')
except ZeroDivisionError:
	print('Erro: Divisão por zero não é permitida.')
	