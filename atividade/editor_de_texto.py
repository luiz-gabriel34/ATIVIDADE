import os

# Nome do arquivo que será gerenciado pelo programa
ARQUIVO = "arquivo.txt"


def criar_arquivo():
    # Verifica se o arquivo já existe antes de tentar criar
    if os.path.exists(ARQUIVO):
        print(f"O arquivo '{ARQUIVO}' ja existe!")
    else:
        # Abre o arquivo no modo escrita ('w'), criando-o vazio
        with open(ARQUIVO, "w", encoding="utf-8") as f:
            pass
        print(f"Arquivo '{ARQUIVO}' criado com sucesso!")


def modificar_arquivo():
    # Impede a edição caso o arquivo ainda não tenha sido criado
    if not os.path.exists(ARQUIVO):
        print(f"Arquivo '{ARQUIVO}' nao existe! Crie-o primeiro (opcao 1).")
        return

    print(f"Digite o texto para adicionar ao '{ARQUIVO}'.")
    print("(Digite 'sair' para encerrar a edicao)\n")

    # Abre o arquivo no modo append ('a') para não apagar o conteúdo anterior
    with open(ARQUIVO, "a", encoding="utf-8") as f:
        while True:
            linha = input(">> ")

            # Verifica se o usuário quer encerrar a edição
            if linha.strip().lower() == "sair":
                print("Edicao concluida e salva!")
                break

            # Escreve a linha digitada e pula para a próxima linha no arquivo
            f.write(linha + "\n")


def ler_arquivo():
    # Verifica se o arquivo existe antes de tentar ler
    if not os.path.exists(ARQUIVO):
        print(f"Arquivo '{ARQUIVO}' nao existe!")
        return

    print(f"\nConteudo de '{ARQUIVO}':")
    print("-" * 40)

    # Abre o arquivo no modo leitura ('r') e exibe o conteúdo
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        conteudo = f.read()

        # Informa se o arquivo estiver vazio
        if conteudo.strip() == "":
            print("(arquivo vazio)")
        else:
            print(conteudo)

    print("-" * 40)


def excluir_arquivo():
    # Verifica se o arquivo existe antes de tentar excluir
    if not os.path.exists(ARQUIVO):
        print(f"Arquivo '{ARQUIVO}' nao existe, nada a excluir.")
        return

    # Pede confirmação do usuário antes de excluir
    confirmacao = input(f"Tem certeza que deseja excluir '{ARQUIVO}'? (s/n): ")

    if confirmacao.strip().lower() == "s":
        os.remove(ARQUIVO)  # Remove o arquivo do sistema
        print(f"Arquivo '{ARQUIVO}' excluido com sucesso!")
    else:
        print("Exclusao cancelada.")


def menu():
    # Loop principal do programa — continua até o usuário escolher sair
    while True:
        print("\n" + "=" * 40)
        print("   GERENCIADOR DE ARQUIVO TXT")
        print("=" * 40)
        print("  1 - Criar arquivo.txt")
        print("  2 - Modificar arquivo.txt")
        print("  3 - Ler arquivo.txt")
        print("  4 - Excluir arquivo.txt")
        print("  0 - Sair")
        print("=" * 40)

        opcao = input("Escolha uma opcao: ").strip()

        # Direciona para a função correspondente à opção escolhida
        if opcao == "1":
            criar_arquivo()
        elif opcao == "2":
            modificar_arquivo()
        elif opcao == "3":
            ler_arquivo()
        elif opcao == "4":
            excluir_arquivo()
        elif opcao == "0":
            print("Saindo... ate mais!")
            break
        else:
            # Opção digitada não corresponde a nenhuma das disponíveis
            print("Opcao invalida! Digite um numero de 0 a 4.")


# Ponto de entrada do programa
if __name__ == "__main__":
    menu()
