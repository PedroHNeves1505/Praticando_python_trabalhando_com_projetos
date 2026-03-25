import random

letras_maiusculas = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
letras_minusculas = 'abcdefghijklmnopqrstuvwxyz'
caracteres = '!@#$%&*'
numeros = '1234567890'
todos_caracteres = letras_minusculas + letras_maiusculas + caracteres + numeros

senha = [
        random.choice(letras_maiusculas),
        random.choice(letras_minusculas),
        random.choice(caracteres),
        random.choice(numeros)
    ]
senha.extend(random.choices(todos_caracteres, k=8))
random.shuffle(senha)


print(''.join(senha))

