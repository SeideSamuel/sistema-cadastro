funcionarios = []

def cadastrar():
    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))
    salario = float(input("Digite o salário: "))
    funcionarios.append({"nome": nome, "idade": idade, "salario": salario})
    print("Funcionário cadastrado com sucesso!")

def listar():
    if len(funcionarios) == 0:
        print("Nenhum funcionário cadastrado!")
    else:
        print("\n=== LISTA DE FUNCIONÁRIOS ===")
        for f in funcionarios:
            print(f"Nome: {f['nome']} | Idade: {f['idade']} | Salário: R$ {f['salario']:.2f}")

def media_salarial():
    if len(funcionarios) == 0:
        print("Nenhum funcionário cadastrado!")
        return
    total = sum(f['salario'] for f in funcionarios)
    media = total / len(funcionarios)
    print(f"\nMédia salarial: R$ {media:.2f}")
    print("\nFuncionários acima da média:")
    for f in funcionarios:
        if f['salario'] > media:
            print(f"  {f['nome']} - R$ {f['salario']:.2f}")

def buscar():
    nome = input("Digite o nome para buscar: ")
    for f in funcionarios:
        if f['nome'].lower() == nome.lower():
            print(f"\nNome: {f['nome']} | Idade: {f['idade']} | Salário: R$ {f['salario']:.2f}")
            return
    print("Funcionário não encontrado!")

while True:
    print("\n=== SISTEMA DE CADASTRO ===")
    print("[1] Cadastrar funcionário")
    print("[2] Listar funcionários")
    print("[3] Média salarial")
    print("[4] Buscar funcionário")
    print("[5] Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar()
    elif opcao == "2":
        listar()
    elif opcao == "3":
        media_salarial()
    elif opcao == "4":
        buscar()
    elif opcao == "5":
        print("Encerrando...")
        break
