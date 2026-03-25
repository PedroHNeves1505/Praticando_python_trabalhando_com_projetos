import sys

cpf = input('Digite seu CPF: ')
tamanho = False
numeros = False

if len(cpf) == 11:
	tamanho = True
else:
	print('Erro: O CPF deve ter exatamente 11 dígitos.')
	sys.exit()

try:
	if int(cpf):
		numeros = True
except:
	ValueError: print('Erro: O CPF deve conter apenas números.')
	sys.exit()

if tamanho and numeros:
	print('CPF válido.')
	