import random

print("--- Jogo de Adivinhação ---")


valor_escolhido = random.randint(1, 100)
valor_usuario = 0
try:
	while valor_usuario != valor_escolhido:
		valor_usuario = int(input('Tente adivinhar o número (1-100): '))
		if 1 <= valor_usuario <= 100:
			if valor_usuario > valor_escolhido:
				print(f'Muito alto! Tente novamente: {valor_usuario}')
			elif valor_usuario < valor_escolhido:
				print(f'Muito baixo! Tente novamente: {valor_usuario}')
			else:
				print(f'Parabéns! Você acertou o número {valor_usuario}.')
		else:
			print('Entrada inválida: Número fora do intervalo! Digite um número entre 1 e 100.')
except:
	ValueError: print('Entrada inválida: invalid literal for int() with base 10: \'abc12')
	