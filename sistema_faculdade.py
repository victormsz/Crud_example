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

def listar_alunos():
    if not alunos:
        print("Nenhum aluno cadastrado.")
    else:
        for aluno in alunos:
            print(f"Nome: {aluno['nome']}, Email: {aluno['email']}, "
                  f"Curso: {aluno['curso']}, Matrícula: {aluno['matricula']}")

def atualizar_aluno():
    matricula = input("Digite a matrícula do aluno a ser atualizado: ")
    for aluno in alunos:
        if aluno["matricula"] == matricula:
            aluno["nome"] = input("Digite o novo nome: ")
            aluno["email"] = input("Digite o novo e-mail: ")
            aluno["curso"] = input("Digite o novo curso (ex: GES, GEC, GEA): ").upper()
            print("Aluno atualizado com sucesso!")
            return
    print("Aluno não encontrado.")

def remover_aluno():
    matricula = input("Digite a matrícula do aluno a ser removido: ")
    for aluno in alunos:
        if aluno["matricula"] == matricula:
            alunos.remove(aluno)
            print("Aluno removido com sucesso!")
            return
    print("Aluno não encontrado.")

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
            cadastrar_aluno()
        elif opcao == '2':
            listar_alunos()
        elif opcao == '3':
            atualizar_aluno()
        elif opcao == '4':
            remover_aluno()
        elif opcao == '5':
            print("Saindo...")
            break
        else:
            print("Opção inválida! Tente novamente.")

if __name__ == "__main__":
    main()