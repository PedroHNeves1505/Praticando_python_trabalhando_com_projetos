texto = input('Digite um texto: ')
vogais = 'aeiou'
qnt_vogais = 0

for letra in texto.lower():
	if letra in vogais:
		qnt_vogais += 1

print(f'O texto contém {qnt_vogais} vogais.')
