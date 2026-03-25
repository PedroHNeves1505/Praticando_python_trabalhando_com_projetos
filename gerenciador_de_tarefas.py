import sys

tarefas = []

def mostrar_menu(tarefas):
	print('Gerenciador de Tarefas')
	print('1. Adicionar tarefa ')
	print('2. Visualizar tarefas ')
	print('3. Remover tarefa')
	print('4. Sair')
	return tarefas
	
def escolher_opicao(tarefas):
	opicao = int(input('Escolha uma opção: '))
	match opicao:
		case 1:
			adicionar_tarefa(tarefas)
		case 2:
			visualizar_tarefas(tarefas)
		case 3:
			remover_tarefa(tarefas)
		case 4:
			print('Saindo do gerenciador de tarefas. Até mais!')
			sys.exit()
		case _:
			print('Erro: Opção inválida! Escolha uma opção entre 1 e 4.')
			mostrar_menu(tarefas)
			

def adicionar_tarefa(tarefas):
	tarefa = input('Digite a tarefa: ')
	tarefas.append(tarefa)
	print('Tarefa adicionada!')
	mostrar_menu(tarefas)


def visualizar_tarefas(tarefas):
	for tarefa in tarefas:
		print(tarefas(tarefa))
	mostrar_menu(tarefas)


def remover_tarefa(tarefas):
	posicao = int(input('Digite o número da tarefa a ser removida: '))
	if posicao in len(tarefas):
		print(f'Tarefa {tarefas[posicao]} removida!')
		tarefas.pop(posicao)
		mostrar_menu(tarefas)
	else:
		print('Erro: Nenhuma tarefa para remover.')
		mostrar_menu(tarefas)
		