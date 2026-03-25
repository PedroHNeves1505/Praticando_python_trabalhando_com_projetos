import random

jokenpo = ['pedra', 'papel', 'tesoura']

print('Pedra, Papel ou Tesoura? ')
jogada_usuario = input()
print('=~=~=~=~=~=~=~=~=~=~=~=~=~=~=~=~')
jogada_adversario = random.choice(jokenpo)

print(f'Sua joagada: {jogada_usuario}')
print(f'Jagada do oponente: {jogada_adversario}')
print('=~=~=~=~=~=~=~=~=~=~=~=~=~=~=~=~')
if jogada_usuario.lower() == 'pedra':
	if jogada_adversario.lower() == 'pedra':
		print('Empate!')
	elif jogada_adversario.lower() == 'Papel':
		print('Você perdeu!')
	else:
		print('Você venceu!')
elif jogada_usuario.lower() == 'papel':
	if jogada_adversario.lower() == 'pedra':
		print('Você venceu!')
	elif jogada_adversario.lower() == 'papel':
		print('Empate!')
	else:
		print('Você perdeu!')
elif jogada_usuario.lower() == 'tesoura':
	if jogada_adversario.lower() == 'pedra':
		print('Você perdeu!')
	elif jogada_adversario.lower() == 'papel':
		print('Você venceu!')
	else:
		print('Empate!')
else:
	print('Jogada não válida')
