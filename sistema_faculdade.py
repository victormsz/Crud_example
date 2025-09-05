alunos = []
contador_matriculas = {}

def gerar_matricula(curso):
    # Incrementa o contador para o curso
    if curso not in contador_matriculas:
        contador_matriculas[curso] = 1
    else:
        contador_matriculas[curso] += 1
    return f"{curso}{contador_matriculas[curso]}"

def cadastrar_aluno():
    nome = input("Digite o nome do aluno: ")
    email = input("Digite o e-mail do aluno: ")
    curso = input("Digite o curso (ex: GES, GEC, GEA): ").upper()
    matricula = gerar_matricula(curso)

    alunos.append({
        "nome": nome,
        "email": email,
        "curso": curso,
        "matricula": matricula
    })
    print(f"Aluno {nome} cadastrado com sucesso! Matrícula: {matricula}")

def listar_professores():
    if not professores:
        print("Nenhum professor cadastrado.")
    else:
        for professor in professores:
            print(f"Nome: {professor['nome']}, E-mail: {professor['email']}, Sala: {professor['sala_de_atendimento']}")

def atualizar_professor():
    nome = input("Digite o nome do professor a ser atualizado: ")
    for professor in professores:
        if professor["nome"] == nome:
            professor["email"] = input("Digite o novo e-mail: ")
            professor["sala_de_atendimento"] = input("Digite a nova sala de atendimento: ")
            print("Professor atualizado com sucesso!")
            return
    print("Professor não encontrado.")

def remover_professor():
    nome = input("Digite o nome do professor a ser removido: ")
    for professor in professores:
        if professor["nome"] == nome:
            professores.remove(professor)
            print("Professor removido com sucesso!")
            return
    print("Professor não encontrado.")

def main():
    while True:
        print("\nMenu de Opções:")
        print("1. Cadastrar Aluno")
        print("2. Listar Alunos")
        print("3. Atualizar Aluno")
        print("4. Remover Aluno")
        print("5. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            cadastrar_professor()
        elif opcao == '2':
            listar_professores()
        elif opcao == '3':
            atualizar_professor()
        elif opcao == '4':
            remover_professor()
        elif opcao == '5':
            print("Saindo...")
            break
        else:
            print("Opção inválida! Tente novamente.")

if __name__ == "__main__":
    main()