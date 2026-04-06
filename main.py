import json

def salvar_tasks(tasks):
    with open("tasks.json", "w") as file:
        json.dump(tasks, file)
def carregar_tasks():
    try:
        with open("tasks.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
tasks = carregar_tasks()

#======================================================================
# Loop principal do programa (menu interativo)
#=======================================================================
while True:                              
    print("\n~~ Lista de Tarefas ~~")
    print("1. Adicionar tarefa")
    print("2. Listar tarefas")              
    print("3. Marcar tarefa como concluída")
    print("4. Sair")

    choice = input("Escolha uma opção: ")

# Opção 1: adiciona uma nova tarefa à lista
    if choice == '1':                    
        nova_task = input("Digite a tarefa: ")
        tasks.append(nova_task)
        salvar_tasks(tasks)

# Opção 2: exibe todas as tarefas atuais
    elif choice == '2':               
        if not tasks:
            print("Ainda não há tarefas.")
        else:
            for i, task in enumerate(tasks, 1):
                print(f"{i}. {task}")

# Opção 3: remove a tarefa (simula conclusão)
    elif choice == '3': 
        entrada = input("Tarefa a ser excluída: ")
        if entrada.isdigit():
            index = int(entrada)

            if 0 < index <= len(tasks):
                tasks.pop(index - 1)
                salvar_tasks(tasks)
                print("Tarefa excluída com sucesso.")
        else:
            print("Índice inválido.")
# Opção 4: confirmar ou cancelar saída do programa
    elif choice == '4':
        confirm = input("Tem certeza que deseja sair? (s/n): ")
        if confirm.lower() in ('s', 'sim', 'yes', 'y'):
            break
        else:
            print("Voltando ao menu...")
    else:
        print("Opção inválida, tente novamente.")

print("Você saiu do programa.")
#~~ Fim do programa ~~