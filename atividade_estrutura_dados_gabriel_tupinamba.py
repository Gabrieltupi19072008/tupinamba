"""
Sistema de Atendimento de Chamados

Utiliza:
- Lista  -> alunos cadastrados (todos que já solicitaram atendimento)
- Fila   -> alunos aguardando atendimento (FIFO)
- Pilha  -> atendimentos concluídos (LIFO)
"""

# Lista de alunos cadastrados
alunos_cadastrados = []

# Fila de espera (o início da lista representa o começo da fila)
fila_espera = []

# Pilha de atendimentos concluídos (o final da lista representa o topo da pilha)
pilha_atendimentos = []


def adicionar_aluno():
    nome = input("Nome do aluno: ").strip()

    if nome == "":
        print("\nNome inválido. Tente novamente.")
        return

    alunos_cadastrados.append(nome)
    fila_espera.append(nome)
    print(f"\n{nome} adicionado à fila.")


def atender_proximo_aluno():
    if len(fila_espera) == 0:
        print("\nNão existem alunos aguardando atendimento.")
    else:
        aluno_atendido = fila_espera.pop(0)
        pilha_atendimentos.append(aluno_atendido)
        print(f"\nAtendendo: {aluno_atendido}")


def mostrar_fila_espera():
    print("\nFila de espera:")
    if len(fila_espera) == 0:
        print("Nenhum aluno aguardando atendimento.")
    else:
        for aluno in fila_espera:
            print(aluno)


def mostrar_alunos_cadastrados():
    print("\nAlunos cadastrados:")
    if len(alunos_cadastrados) == 0:
        print("Nenhum aluno cadastrado.")
    else:
        for aluno in alunos_cadastrados:
            print(aluno)


def mostrar_atendimentos_realizados():
    print("\nAtendimentos realizados:")
    if len(pilha_atendimentos) == 0:
        print("Nenhum atendimento realizado.")
    else:
        for aluno in pilha_atendimentos:
            print(aluno)


def mostrar_ultimo_atendido():
    if len(pilha_atendimentos) == 0:
        print("\nNenhum atendimento foi realizado ainda.")
    else:
        print(f"\nÚltimo aluno atendido: {pilha_atendimentos[-1]}")


def exibir_menu():
    print("\n===== SISTEMA DE ATENDIMENTO =====")
    print("1 - Adicionar aluno")
    print("2 - Atender próximo aluno")
    print("3 - Mostrar fila de espera")
    print("4 - Mostrar todos os alunos cadastrados")
    print("5 - Mostrar atendimentos realizados")
    print("6 - Mostrar último aluno atendido")
    print("0 - Encerrar programa")


def main():
    opcao = -1

    while opcao != 0:
        exibir_menu()
        entrada = input("\nEscolha uma opção: ").strip()

        if not entrada.isdigit():
            print("\nOpção inválida. Digite um número do menu.")
            continue

        opcao = int(entrada)

        if opcao == 1:
            adicionar_aluno()
        elif opcao == 2:
            atender_proximo_aluno()
        elif opcao == 3:
            mostrar_fila_espera()
        elif opcao == 4:
            mostrar_alunos_cadastrados()
        elif opcao == 5:
            mostrar_atendimentos_realizados()
        elif opcao == 6:
            mostrar_ultimo_atendido()
        elif opcao == 0:
            print("\nEncerrando o programa. Até logo!")
        else:
            print("\nOpção inválida. Escolha um número entre 0 e 6.")


if __name__ == "__main__":
    main()
